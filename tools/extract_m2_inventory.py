#!/usr/bin/env python3
"""Freeze schedule names, without inventing missing current-text counts."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
from html_tree import Tree, Element, norm

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "sources/m2/schedule-en.html"


def schedule_rows(path):
    result = []
    tree = Tree(path.read_text()).root
    # Paginated pages use endNotes.html#endN, while FullText uses #endN.
    # Exclude only those editorial callouts, consistently with M1.
    for element in tree.walk():
        if element.tag == "a" and "#end" in element.attrs.get("href", ""):
            element.children = []
    for element in tree.walk():
        if element.tag != "tr":
            continue
        cells = [c for c in element.children if isinstance(c, Element) and c.tag == "td"]
        if len(cells) == 4:
            columns = [norm(c.text()) for c in cells]
            if columns[0].rstrip(".").isdigit():
                result.append((int(columns[0].rstrip(".")), *columns[1:]))
    return result


def main():
    rows = schedule_rows(ROOT / SOURCE)
    assert [r[0] for r in rows] == list(range(1, 31))
    assert rows == schedule_rows(ROOT / "sources/semantics/61997ed1.html"), "Fresh schedule differs from M1"
    m1 = json.loads((ROOT / "data/corpus.json").read_text())
    records = []
    for number, affected, amendment, new_name in rows:
        records.append({
            "schedule_item": number,
            "column_i_act_affected": affected,
            "column_ii_amendment": amendment,
            "column_iii_new_name": new_name,
            "inventory_source": SOURCE,
            "m1_act": "CA1867" if number == 1 else None,
            "requires_m2_document": number != 1,
            "whole_act_repeal_in_schedule": amendment == "The Act is repealed.",
            "original_enactment_languages": ["en", "fr"] if "(Can.)" in affected else ["en"],
            "language_qualification": "Committee French redrafts are not enacted text; separately enacted bilingual amendments require their own authority review",
            "historical_english_candidate_url": f"https://www.justice.gc.ca/eng/rp-pr/csj-sjc/constitution/lawreg-loireg/p1t{number}1.html",
            "current_text_verified": number == 1,
            "current_document_sources": ["sources/semantics/61997ed1.html"] if number == 1 else [],
            "provision_counts": dict(sorted(Counter(p["status"] for p in m1 if p["act"] == "CA1867").items())) if number == 1 else None,
            "count_status": "M1 verified" if number == 1 else "Pending: current source and authentic French coverage not verified",
        })
    result = {
        "status": "Inventory frozen; source milestone blocked, not complete",
        "inventory_source": SOURCE,
        "inventory_sha256": sha256((ROOT / SOURCE).read_bytes()).hexdigest(),
        "schedule_documents": 30, "m1_schedule_documents": 1,
        "additional_documents_required": 29,
        "fresh_schedule_matches_m1": True,
        "language_basis_url": "https://justice.gc.ca/eng/rp-pr/csj-sjc/constitution/lawreg-loireg/intro.html?wbdisable=true",
        "documents": records,
    }
    (ROOT / "data/m2-inventory.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    lines = ["# M2 inventory pin — source milestone incomplete", "",
        "The 30 entries are frozen from the freshly retrieved Justice Laws schedule.",
        "All three normalized text columns match the M1 source exactly. Raw bytes and metadata",
        "are in `sources/m2/`; whitespace normalization does not alter the names.", "",
        "**The first milestone is not complete.** Current document snapshots and exact M2",
        "provision/status counts have not been verified. See `BLOCKED.md`.", "",
        "There are **29 additional documents**, one M1 schedule document (CA1867), and",
        "two other M1 Acts, for 32 intended distinct document identities. Six schedule entries",
        "expressly repeal the entire Act; those documents remain in scope.", "",
        "## Language position", "",
        "Eight Canadian enactments have original official English and French versions. The",
        "committee's proposed French redrafts are not substitutes for those authentic versions.",
        "The other 22 entries are original UK enactments/orders. Separately enacted bilingual",
        "amendments require their own authority review. These are original-language classifications,",
        "not assertions that every current provision is monolingual. See the DOJ committee",
        "introduction linked in `data/m2-inventory.json` and CA1982 ss. 55–57 in M1.", "",
        "## Exact schedule inventory", "",
        "Pending means current text/authentic French coverage has not been verified, not zero provisions.", "",
        "| Row | Column I: Act affected | Column III: New name | Original languages | Counts by status |",
        "|---:|---|---|---|---|"]
    for item in records:
        counts = "; ".join(f"{k}: {v}" for k, v in item["provision_counts"].items()) if item["provision_counts"] else "Pending"
        lines.append(f'| {item["schedule_item"]} | {item["column_i_act_affected"]} | {item["column_iii_new_name"] or "(blank; Act repealed)"} | {" + ".join(item["original_enactment_languages"])} | {counts} |')
    lines += ["", "All amendment-column text is retained in `data/m2-inventory.json`.",
        "Reproduce with `python3 tools/extract_m2_inventory.py`. This script generates no Lean corpus.", ""]
    (ROOT / "PIN-MANIFEST-M2.md").write_text("\n".join(lines))
    print("Frozen 30 schedule rows, including 29 M2 additions; fresh inventory matches M1.")


if __name__ == "__main__":
    main()
