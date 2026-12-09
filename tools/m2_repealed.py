#!/usr/bin/env python3
"""Reproduce six whole-Act repeal derivations from pinned official sources.

This closes current repeal status, not a sequence of every historical version.
The source census is the original top-level sections, plus printed preambles
and Act containers. Quoted amendments inside repealed sections are provenance,
not independent current provisions. No historical wording becomes current text.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import subprocess

from html_tree import Element, Tree, norm

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data/m2/repealed.json"
RSC = "sources/m2/rsc-appendices-1985.pdf"
SCHEDULES = {
    "en": "sources/semantics/61997ed1.html",
    "fr": "sources/justice/fra-fulltext.html",
}

# Curated coordinates were checked against complete original printings and the
# complete RSC1985 reprints, including visual inspection of the relevant pages.
DOCUMENTS = [
    (11, "CanadianSpeakerAct1895", "repealed-uk-1895.pdf", 18, [271, 272],
     [1], True, "1895-09-05", "Canadian Speaker (Appointment of Deputy) Act, 1895, Session 2",
     ["Confirmation of Canadian Act with respect to Speaker of Senate.", "Short title."]),
    (19, "BNA1943", "repealed-uk-1943.pdf", 29, [381, 382],
     [1], True, "1943-07-22", "British North America Act, 1943",
     ["Postponement of redistribution of seats in Commons.", "Short title and citation."]),
    (20, "BNA1946", "repealed-uk-1946.pdf", 30, [383, 384, 385],
     [1, 2], True, "1946-07-26", "British North America Act, 1946",
     ["New provision as to readjustment of representation in Commons.", "Short title and citation."]),
    (22, "BNA1949No2", "repealed-uk-1949-no2.pdf", 33, [417, 418],
     [1], True, "1949-12-16", "British North America (No. 2) Act, 1949",
     ["Amendment as to legislative authority of Parliament of Canada.", "Short title and citation."]),
    (23, "BNA1951", "repealed-uk-1951.pdf", 35, [421, 422],
     [1, 2], True, "1951-05-31", "British North America Act, 1951",
     ["Amendment as to legislation respecting old age pensions.", "Short title and citation."]),
    (24, "BNA1952", None, 36, [423, 424, 425],
     [], False, "1952", "British North America Act, 1952",
     ["30 & 31 Vict. c. 3 (U.K.) amended", "Short title and citation"]),
]


def check_file(relative):
    path = ROOT / relative
    meta = json.loads(path.with_name(path.name + ".metadata.json").read_text())
    data = path.read_bytes()
    assert sha256(data).hexdigest() == meta["sha256"], relative
    if "bytes" in meta:
        assert len(data) == meta["bytes"], relative
    return meta


def schedule_rows(language):
    tree = Tree((ROOT / SCHEDULES[language]).read_text()).root
    rows = {}
    for element in tree.walk():
        if element.tag != "tr":
            continue
        cells = [c for c in element.children if isinstance(c, Element) and c.tag == "td"]
        if len(cells) != 4:
            continue
        label = norm(cells[0].text()).rstrip(".")
        if label.isdigit() and int(label) in range(1, 31):
            rows[int(label)] = [norm(c.text()) for c in cells]
    assert len(rows) == 30, (language, len(rows))
    return rows


def pdf_text(relative):
    return subprocess.run(
        ["pdftotext", "-layout", str(ROOT / relative), "-"],
        check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
    ).stdout.split("\f")


def main():
    check_file(RSC)
    for source in SCHEDULES.values():
        check_file(source)
    schedules = {language: schedule_rows(language) for language in SCHEDULES}
    rsc_pages = pdf_text(RSC)
    documents = []
    for item, act, original, appendix, pages, original_pages, preamble, date, title, notes in DOCUMENTS:
        en, fr = schedules["en"][item], schedules["fr"][item]
        assert en[2] == "The Act is repealed.", (item, en)
        assert fr[2] == "La loi est abrogée.", (item, fr)
        source_files = [RSC, *SCHEDULES.values()]
        if original:
            base = "sources/m2/" + original
            check_file(base)
            original_text = pdf_text(base)
            assert all(n <= len(original_text) for n in original_pages)
            source_files.insert(0, base)
        else:
            base = RSC
        reprint = "\n".join(rsc_pages[n - 1] for n in pages)
        assert "1." in reprint and "2." in reprint, (item, "section census")
        assert "repealed by the constitution act," in norm(reprint).lower() and "1982" in reprint, (item, "RSC repeal note")
        if item == 24:
            assert "ACTE DE L'AMÉRIQUE DU NORD" in reprint
            assert "La présente loi peut être citée" in reprint

        languages = ["en", "fr"] if item == 24 else ["en"]
        nodes = []
        for language in languages:
            specs = [(["act"], "act", "")]
            if preamble:
                specs.append((["preamble"], "preamble", ""))
            marginal_notes = notes if language == "en" else [
                "30 et 31 Vict., c. 3, R.-U. Modification", "Titre abrégé et citation"]
            specs.extend(([str(n)], "section", marginal_notes[n - 1]) for n in [1, 2])
            for path, kind, marginal in specs:
                key = act + "/" + "/".join(path)
                # The source's actual whole-Act repeal sentence is propagated
                # to each retained coordinate; it is not an invented quotation.
                text = schedules[language][item][2]
                node = {
                    "key": key, "act": act, "language": language, "path": path,
                    "kind": kind, "part": "", "marginal": marginal,
                    "status": "repealed", "territorialQualification": "Canada",
                    "text": text, "source": SCHEDULES[language], "anchor": "",
                    "parent": None if kind == "act" else act + "/act",
                    "citations": [], "endnotes": [],
                    "sha256": sha256(text.encode()).hexdigest(),
                    "statusBasis": f"DERIVED: Constitution Act, 1982 s.53(1), Schedule item {item}, Column II repeals the entire Act; English and French repeal instructions checked. RSC1985 Appendix II No.{appendix} independently marks the whole Act repealed.",
                    "derivation": "Propagate authoritative whole-Act repeal sentence to retained original top-level coordinates; historical content remains exclusively in the pinned base.",
                    "baseSource": base,
                    "baseLocator": (f"original PDF pages {original_pages}; " if original else "")
                        + f"RSC1985 Appendix II No.{appendix}, PDF pages {pages}, "
                        + ("Act heading" if kind == "act" else "preamble and enacting clause" if kind == "preamble" else f"section {path[0]}"),
                    "sourceLocator": f"CA1982 Schedule item {item}, Column II",
                }
                nodes.append(node)
        documents.append({
            "schedule_item": item, "act": act, "closure_state": "closed", "missing_links": [],
            "schedule_name_en": en[1], "schedule_name_fr": fr[1],
            "historical_title": title, "base_date": date,
            "source_files": source_files,
            "base_census": {"sections": ["1", "2"], "preamble_printed": preamble,
                "rsc_appendix_ii_number": appendix, "rsc_pdf_pages": pages,
                "original_pdf_pages": original_pages,
                "scope": "Entire original top-level section census, Act container and printed preamble. Nested text quoted for insertion into CA1867 is not a separate current provision; it remains preserved in base-source pages."},
            "amendment_chain": [{
                "source": base,
                "provision": f"Complete Act ss.1–2; {'original UK printing' if original else 'RSC1985 Appendix II No.36 authentic Canadian bilingual reprint'}",
                "effect": "Base identity and exact original top-level numbering only; historical wording is not current law.",
            }, {
                "source": SCHEDULES["en"],
                "parallel_source": SCHEDULES["fr"],
                "provision": f"CA1982 s.53(1) and Schedule item {item}, Column II",
                "effect": "Repeal entire enactment, verified in both authoritative languages.",
            }],
            "chain_closure_basis": "Terminal whole-Act repeal absorbs any prior textual amendments for the current-status derivation. No historical version chain or continued repeal of effects previously incorporated into another Act is asserted. The present state of CA1867 is separately modeled in M1.",
            "official_cross_check": {
                "source": RSC, "locator": f"Appendix II No.{appendix}, PDF pages {pages}",
                "result": "Same two top-level section coordinates and an explicit whole-Act 1982 repeal note; no full historical-text identity claim.",
            },
            "language_position": {
                "included": languages,
                "basis": "Canadian Act enacted in English and French; authentic historical French retained in official RSC1985 Appendix II No.36, not the Committee redraft. Current repeal supplied by authoritative CA1982 English/French schedule." if item == 24 else "UK enactment in English only. RSC's French translation is source context and excluded from the corpus; current repeal is independently verified in both authoritative languages of CA1982.",
            },
            "derived_provisions": nodes,
            "counts": {"nodes": len(nodes), "section_instances": 2 * len(languages),
                "status": dict(Counter(node["status"] for node in nodes))},
        })
    assert len(documents) == 6
    all_nodes = [n for d in documents for n in d["derived_provisions"]]
    assert len(all_nodes) == 26
    assert len({(n["key"], n["language"]) for n in all_nodes}) == 26
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({
        "status": "DERIVED whole-Act repeal current-status corpus",
        "representation": "Section-level repeal markers at original top-level coordinates; not reconstructed historical versions or a census of nested amendment quotations.",
        "documents": documents,
    }, ensure_ascii=False, indent=2) + "\n")
    print("Closed 6 wholly repealed documents; 26 nodes, 14 section instances; all repealed.")


if __name__ == "__main__":
    main()
