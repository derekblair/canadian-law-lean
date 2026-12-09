#!/usr/bin/env python3
"""Reproduce nine expressly labelled DERIVED Canadian constitutional texts.

Sources are historical UK originals, the official Canadian RSC1985 reprint,
the 1927 repeal and the authoritative bilingual 1982 amendment instructions.
UK revised XML is diagnostic only: its jurisdiction is not Canada's.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import copy
import json
import re
import subprocess
import xml.etree.ElementTree as ET

from m2_repealed import check_file, schedule_rows, SCHEDULES, RSC

ROOT = Path(__file__).resolve().parents[1]
NS = {"l": "http://www.legislation.gov.uk/namespaces/legislation"}
OWN = ROOT / "data/m2/uk-simple-curated.json"
OUT = ROOT / "data/m2/uk-simple.json"
DOCS = [
    (5, "CA1871", 1871, 1, 11, [247, 248]),
    (7, "ParliamentCanadaAct1875", 1875, None, 13, [259, 260]),
    (9, "CA1886", 1886, 3, 15, [263, 264]),
    (14, "CA1907", 1907, 2, 22, list(range(319, 324))),
    (15, "CA1915", 1915, 3, 23, [325, 326, 327]),
    (17, "StatuteWestminster1931", 1931, None, 27, [373, 374, 375, 376, 377]),
    (18, "CA1940", 1940, 2, 28, [379, 380]),
    (25, "CA1960", 1960, 2, 37, [427, 428]),
    (26, "CA1964", 1964, 2, 38, [429, 430]),
]


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def local(e):
    return e.tag.rsplit("}", 1)[-1]


def text(e):
    return norm("".join(e.itertext())) if e is not None else ""


def xml_body(item):
    """Numbered source paragraphs outside BlockAmendment are host provisions.

    A quoted section inserted into another Act stays inside the host amending
    section. The target's current section is represented separately in M1.
    Unnumbered clauses remain together in their containing numbered paragraph.
    """
    source = f"sources/m2/uk-simple-uk-{item}-enacted.xml"
    check_file(source)
    root = ET.parse(ROOT / source).getroot()
    prelim = root.find("l:Primary/l:PrimaryPrelims", NS)
    result = [{"path": ["act"], "kind": "act", "text": text(prelim.find("l:Title", NS)) + " " + text(prelim.find("l:LongTitle", NS)), "marginal": ""}]
    preamble = prelim.find("l:PrimaryPreamble", NS)
    if preamble is not None:
        result.append({"path": ["preamble"], "kind": "preamble", "text": text(preamble), "marginal": ""})
    def walk(e, path=(), marginal=""):
        tag = local(e)
        if tag == "BlockAmendment":
            return
        if tag == "P1group":
            marginal = text(e.find("l:Title", NS))
        if tag in {"P1", "P2", "P3", "P4", "P5"}:
            number = text(e.find("l:Pnumber", NS))
            this_path = (*path, number)
            c = copy.deepcopy(e)
            def prune(parent):
                for child in list(parent):
                    ct = local(child)
                    if ct == "BlockAmendment":
                        # Preserve all text within the quoted insertion.
                        continue
                    if ct in {"Pnumber", "P1", "P2", "P3", "P4", "P5", "CommentaryRef", "MarginNoteRef"}:
                        # ElementTree stores the following prose in .tail;
                        # removing an inline footnote must not discard it.
                        tail = child.tail or ""
                        at = list(parent).index(child)
                        if at:
                            prior = list(parent)[at - 1]
                            prior.tail = (prior.tail or "") + tail
                        else:
                            parent.text = (parent.text or "") + tail
                        parent.remove(child)
                    else:
                        prune(child)
            prune(c)
            result.append({"path": list(this_path), "kind": "section" if tag == "P1" else "subsection" if tag == "P2" else "paragraph", "text": text(c), "marginal": marginal if tag == "P1" else ""})
            for child in e:
                walk(child, this_path, "")
        else:
            for child in e:
                walk(child, path, marginal)
    walk(root.find("l:Primary/l:Body", NS))
    return source, result


def reference_segments(node):
    """Keep each quoted target provision's local reference context explicit."""
    key, value = node["key"], node["text"]
    boundaries = {
        "ParliamentCanadaAct1875/1": [("The privileges, immunities, and powers", ["18"])],
        "CA1915/2": [("51A Notwithstanding", ["51A"])],
        "CA1940/1": [('"2A. Unemployment', ["91", "2A"])],
        "CA1960/1": [("Subject to subsection (2)", ["99", "1"]), ("A judge of a superior court", ["99", "2"])],
        "CA1964/1": [("The Parliament of Canada may", ["94A"])],
    }.get(key)
    if not boundaries or node["language"] != "en":
        return
    offsets = [(value.index(start), target) for start, target in boundaries]
    segments = [{"text": value[:offsets[0][0]], "reference_scope": node["act"], "reference_path": node["path"], "role": "amending directive"}]
    for i, (start, target) in enumerate(offsets):
        end = offsets[i + 1][0] if i + 1 < len(offsets) else len(value)
        segments.append({"text": value[start:end], "reference_scope": "CA1867", "reference_path": target, "role": "quoted insertion in target Act"})
    node["reference_segments"] = segments
    node["reference_scope_ambiguous"] = True
    node["reference_instruction"] = "Extract references per segment using reference_scope and reference_path. Do not infer that the complete amending section is located in CA1867."


def main():
    check_file(RSC)
    schedules = {lang: schedule_rows(lang) for lang in ["en", "fr"]}
    for source in SCHEDULES.values():
        check_file(source)
    curated = json.loads(OWN.read_text())
    rsc_pages = subprocess.run(["pdftotext", "-layout", str(ROOT / RSC), "-"], check=True, capture_output=True, text=True).stdout.split("\f")
    documents = []
    for item, act, year, replacement, appendix, pages in DOCS:
        if str(item) in curated:
            c = curated[str(item)]
            base = c["source"]
            check_file(base)
            specs = copy.deepcopy(c["provisions"])
        else:
            base, specs = xml_body(item)
        original_nodes = len(specs)
        reprint = "\n".join(rsc_pages[p - 1] for p in pages)
        assert str(year) in reprint and "1." in reprint, item
        en, fr = schedules["en"][item], schedules["fr"][item]
        chain = [{"source": base, "provision": "Complete original enactment, including preamble and schedule if any", "effect": "Historical base; not itself asserted to be Canadian current consolidation."}]
        if item == 15:
            assert "Section one, subsection (2)" in rsc_pages[331]
            chain.append({"source": RSC, "provision": "Appendix II No.25, Statute Law Revision Act, 1927 s.1 and Schedule; PDF pages331–332", "effect": "Repeal CA1915 s.1(2); verified independently by UK revised XML commentary c580222."})
        if item == 17:
            assert "shall apply to the Province of Newfoundland" in rsc_pages[412]
            chain.append({"source": RSC, "provision": "Appendix II No.32, Newfoundland Act, Terms of Union term48; PDF413", "effect": "From and after Union, Statute of Westminster applies to the Province of Newfoundland as it applies to other Canadian provinces. Application effect, no wording replacement."})
            chain.append({"source": SCHEDULES["en"], "provision": "Canada Act1982 s.2", "effect": "Later UK Acts do not extend to Canada as part of its law. Thus UK Merchant Shipping Act1995 repeal of Westminster s.5 is not imported. RSC1985 also preserves Canadian s.11 and SouthAfrica references despite earlier UK-only revisions shown by UK revised XML."})
        chain.append({"source": SCHEDULES["en"], "parallel_source": SCHEDULES["fr"], "provision": f"CA1982 s.53(1)–(2), Schedule item{item}", "effect": "Enact listed replacement short title or Canada-only repeal; substitute statutory names in enactment references under s.53(2)."})
        nodes = []
        for s in specs:
            p = s["path"]
            raw = s["text"]
            current = raw
            status = "inForce"
            source = base
            basis = "DERIVED unrepealed text after the enumerated Canadian amendment chain. This status is textual survival, not a claim that a historical amendment instruction or recital is a presently exercisable power."
            qualifier = "Canada; historical operation and quoted amendments retain their original temporal setting."
            # These are references to singular scheduled enactments, not ranges
            # of Acts. Their new names follow s.53(2), not stylistic rewriting.
            current = re.sub(r"British North America Act,? (1867|1871|1886|1907|1915|1940|1960|1964)(?!\d)", r"Constitution Act, \1", current)
            if item == 15 and p == ["act"]:
                # UK XML has an anomalous full stop after British in its
                # long title; RSC1985 and the original printed title do not.
                current = current.replace("British. North America Act, 1867", "Constitution Act, 1867")
            if item == 5 and p == ["5"]:
                current = curated["normalizations"]["CA1871/5"]
            if p == ["act"]:
                current = re.sub(r"^British North America Act ?(, )?" + str(year), en[3], current)
                if item == 17:
                    current = current.replace("Statute of Westminster 1931", "Statute of Westminster, 1931", 1)
            if replacement and p == [str(replacement)]:
                current = f"This Act may be cited as the Constitution Act, {year}."
                assert current in en[2], (item, en[2])
                source = SCHEDULES["en"]
                basis = f"DERIVED exact English replacement enacted by CA1982 s.53(1), Schedule item{item}, Column II."
                s["marginal"] = "Short title"
            if item == 15 and p == ["1", "2"]:
                current = "Repealed."
                source = RSC
                status = "repealed"
                basis = "DERIVED repeal by Statute Law Revision Act, 1927 s.1 and Schedule (5&6Geo.5 c.45 s.1(2)); official RSC1985 AppendixII No.25 PDF331–332 and No.23 PDF326."
            if item == 17 and p in [["4"], ["7", "1"]]:
                current = "Repealed in so far as it applies to Canada."
                source = SCHEDULES["en"]
                status = "repealed"
                qualifier = "Repealed only in so far as applying to Canada; this node asserts no repeal for another Dominion."
                basis = "DERIVED Canada-only repeal, CA1982 s.53(1), Schedule item17 ColumnII(a)–(b), independently confirmed RSC1985 AppendixII No.27."
            if item == 17 and p[0] in ["8", "9", "10"]:
                qualifier = "Provisions concerning Australia, New Zealand or Newfoundland in their original Dominion setting. No present foreign-law status is asserted."
            if item == 14 and p == ["1", "2"]:
                status = "spent"
                basis = "DERIVED temporal exhaustion of the express ten-year additional grant starting1July1907 (original s.2); no formal repeal asserted."
            if item == 25 and p == ["3"]:
                status = "spent"
                basis = "DERIVED fixed commencement event on1March1961 has occurred; source text retained, no formal repeal asserted."
            key = act + "/" + "/".join(p)
            parent = None if p == ["act"] else act + "/" + ("/".join(p[:-1]) if len(p) > 1 else "act")
            nodes.append({"key": key, "act": act, "language": "en", "path": p, "kind": s["kind"], "part": "Schedule" if p[0] == "schedule" else "", "marginal": s.get("marginal", ""), "status": status, "territorialQualification": qualifier, "text": norm(current), "source": source, "anchor": "", "parent": parent, "citations": [], "endnotes": [], "sha256": sha256(norm(current).encode()).hexdigest(), "statusBasis": basis, "baseSource": base, "baseLocator": "original " + "/".join(p), "historicalText": raw, "derivation": "Whitespace normalized; named-act substitutions under CA1982s.53(2); explicit replacements and repeal markers are separately attributed. Embedded amendment quotations stay in their host provision."})
        if replacement:
            # The authoritative 1982 French amendment is a limited parallel
            # text slice, not legal authority for the translated entire UK Act.
            french = f"Titre abrégé : Loi constitutionnelle de {year}."
            assert french in fr[2], (item, fr[2])
            for p, kind, value, parent in [(["act"], "act", fr[3], None), ([str(replacement)], "section", french, act + "/act")]:
                nodes.append({"key": act + "/" + "/".join(p), "act": act, "language": "fr", "path": p, "kind": kind, "part": "", "marginal": "Titre abrégé" if kind == "section" else "", "status": "inForce", "territorialQualification": "Canada; authoritative1982 amendment slice only.", "text": value, "source": SCHEDULES["fr"], "anchor": "", "parent": parent, "citations": [], "endnotes": [], "sha256": sha256(value.encode()).hexdigest(), "statusBasis": f"Authoritative French replacement enacted by CA1982s.53(1), Schedule item{item}; CA1982s.57 gives both versions equal authority.", "sourceLocator": f"CA1982 Schedule item{item} ColumnsII–III"})
        sources = [base, RSC, *SCHEDULES.values()]
        diagnostic = f"sources/m2/uk-simple-uk-{item}.xml"
        if (ROOT / diagnostic).exists():
            check_file(diagnostic)
            sources.append(diagnostic)
        original_pdf = f"sources/m2/uk-simple-uk-{item}.pdf"
        if (ROOT / original_pdf).exists():
            check_file(original_pdf)
            sources.append(original_pdf)
        for node in nodes:
            reference_segments(node)
        documents.append({"schedule_item": item, "act": act, "closure_state": "closed", "missing_links": [], "schedule_name_en": en[1], "schedule_name_fr": fr[1], "source_files": list(dict.fromkeys(sources)), "amendment_chain": chain, "chain_closure_basis": "Canadian historical text checked against official RSC1985 reprint; current authoritative CA1982 schedule supplies the Canadian amendments. Later UK-only revisions are not imported. The derivation covers the scheduled enactment's surviving text, with embedded amendments retaining their enactment-time setting; it does not treat those embedded quotations as the present text of CA1867. No additional direct Canadian textual amendment was identified in the official sources reviewed.", "official_cross_check": {"source": RSC, "locator": f"AppendixII No.{appendix}; PDF pages{pages}", "result": "English section census, printed text, renamed references and repeal notes reviewed against original UK source. RSC French translation not treated as an enacted complete French version."}, "language_position": {"included": ["en", "fr"] if replacement else ["en"], "scope": "English original plus authoritative French1982 replacement short-title slice" if replacement else "English original; bilingual1982 repeal independently verified where applicable", "basis": "UK enactment originally in English only. The RSC and Committee whole-text French translations are not enacted counterparts. CA1982s.53 replacement text and s.57 support only the French amendments expressly enacted in1982."}, "base_census": {"nodes": original_nodes, "top_level_sections": [s["path"][0] for s in specs if s["kind"] == "section"], "quoted_amendments": "Preserved in host section text, not enumerated as independent provisions of the host Act."}, "derived_provisions": nodes, "counts": {"nodes": len(nodes), "status": dict(Counter(n["status"] for n in nodes))}})
    all_nodes = [n for d in documents for n in d["derived_provisions"]]
    assert [d["counts"]["nodes"] for d in documents] == [10, 5, 7, 28, 16, 25, 6, 7, 6]
    expected_sections = [6, 3, 3, 2, 3, 12, 2, 3, 2]
    assert [len(d["base_census"]["top_level_sections"]) for d in documents] == expected_sections
    assert len({(n["key"], n["language"]) for n in all_nodes}) == len(all_nodes)
    for d in documents:
        keys = {(n["key"], n["language"]) for n in d["derived_provisions"]}
        assert all(n["parent"] is None or (n["parent"], n["language"]) in keys for n in d["derived_provisions"]), d["act"]
    OUT.write_text(json.dumps({"status": "DERIVED Canadian text; historical official bases plus audited amendment instructions", "documents": documents, "findings": curated["findings"]}, ensure_ascii=False, indent=2) + "\n")
    print(f"Closed {len(documents)} documents; {len(all_nodes)} nodes; {dict(Counter(n['status'] for n in all_nodes))}")


if __name__ == "__main__":
    main()
