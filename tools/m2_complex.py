#!/usr/bin/env python3
"""Reproduce the complex-document closure ledger from pinned sources.

Pending rows deliberately emit no asserted current provisions. Source bases,
known transformations and the exact remaining integration work stay inspectable.
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
RSC = "sources/m2/rsc-appendices-1985.pdf"
SCHEDULE = "sources/semantics/61997ed1.html"

SPECS = {
    2: (8, 203, 212, ["en", "fr"], [
        "Integrate Manitoba Act ss.1–36 from RSC1985 Appendix II No.8, PDF pp.203–212, including its section-specific repeal/replacement notes; reconcile the Manitoba Act entry in the Justice Table of Public Statutes with the cited 1886/1906 consolidations before emitting a current section census.",
        "Resolve the effect and scope of the Manitoba natural-resources agreement, Constitution Act, 1930 Schedule (1), on retained ss.30–32; separate overriding agreement terms from textual amendments to the 1870 Act.",
    ]),
    3: (9, 213, 235, ["en"], [
        "Integrate the complete Rupert's Land and North-Western Territory Order, its 15 conditions and Schedules A–C (including Schedule C land/post table), RSC1985 Appendix II No.9, PDF pp.213–235; verify the statutory-history entry and distinguish later territorial/boundary legislation from amendments to this Order.",
    ]),
    4: (10, 237, 246, ["en"], [
        "Integrate British Columbia Terms of Union, RSC1985 Appendix II No.10, PDF pp.237–246, including the Order and Schedule address; reconcile the financial substitution in Constitution Act, 1907 s.1 and the 1930 British Columbia natural-resources agreement against original Terms 3–4 and 11 without silently replacing unamended historical wording.",
    ]),
    6: (12, 249, 257, ["en"], [
        "Acquire and integrate the complete authoritative bilingual Constitution Amendment, 1993 (Prince Edward Island), SI/94-50, which the Justice Table P records as amending the Schedule; apply its ferry/fixed-crossing changes to the original Schedule at RSC1985 Appendix II No.12, PDF pp.249–257.",
        "Reconcile Constitution Act, 1907 s.1 financial grants with the original financial terms; separate independently substituted grants from textual amendments to the 1873 instrument.",
    ]),
    10: (16, 265, 267, ["en"], [
        "Complete current-text chain check against Ontario Boundaries Extension Act 1912 c.40, its 1950 c.16 amendment, and Ontario-Manitoba Boundary Act 1953-54 c.9 (Justice Table P, Provincial Boundaries). Verify that these alter boundaries through independent instruments without textual substitution of the 1889 Act ss.1–2 or Schedule. The complete 1889 original (two UK PDF pages, Chapter 28 only) and RSC1985 Appendix II No.16, PDF pp.265–267, are pinned; original ss.1–2 plus one unnumbered Schedule and preamble were visually verified, but no current provisions are asserted until this check closes.",
    ]),
    12: (20, 281, 299, ["en", "fr"], [
        "Integrate the authentic bilingual Alberta Act ss.1–27 and complete electoral Schedule, RSC1985 Appendix II No.20, PDF pp.281–299. Table A lists no textual amendments; resolve the 1930 Alberta natural-resources agreement's override of retained s.21 as a separate constitutional instrument, rather than silently deleting or rewriting that section.",
    ]),
    13: (21, 301, 317, ["en", "fr"], [
        "Integrate authentic bilingual Saskatchewan Act ss.1–27 and complete electoral Schedule, RSC1985 Appendix II No.21, PDF pp.301–317; apply SI/2022-25 s.1's repeal of s.24 and s.2's retroactive date of 1966-08-29 using both authoritative languages.",
        "Resolve the 1930 Saskatchewan natural-resources agreement's override of retained s.21 as a separate constitutional instrument, rather than silently deleting or rewriting that section.",
    ]),
    16: (26, 333, 372, ["en"], [
        "Integrate Constitution Act, 1930 ss.1–3 plus the four complete scheduled agreements (Manitoba, Alberta, Saskatchewan, British Columbia) and their sub-schedules from RSC1985 Appendix II No.26, PDF pp.333–372; verify authentic Canadian enacted French separately for the scheduled Canadian agreements rather than treating the UK Act's translated French as enacted.",
        "Resolve post-1930 alterations under s.1's agreement mechanism, including Alberta Natural Resources Acts 1931 c.15, 1938 c.36, 1940-41 c.22, 1945 c.10, 1951 c.37, and Saskatchewan Natural Resources Acts 1930 c.51, 1931 c.51, 1938 c.36, 1947 c.45, 1948 c.69, 1951 c.60; reconcile the complete Natural Resources Transfer table and Manitoba/British Columbia entries before claiming a closed amendment chain.",
    ]),
    21: (32, 393, 415, ["en"], [
        "Integrate Newfoundland Act ss.1–3 and Terms 1–50 with electoral Schedule, RSC1985 Appendix II No.32, PDF pp.393–415; preserve the source's Statute Law Revision Act, 1950 repeal of s.2 and CA1982 substitution of s.3.",
        "Acquire and apply the complete authoritative bilingual Term 17 amendment chain: Constitution Amendment, 1987 (Newfoundland Act), SI/88-11; Constitution Amendment, 1997 (Newfoundland Act), SI/97-55; Constitution Amendment, 1998 (Newfoundland Act), SI/98-25; and Constitution Amendment, 2001 (Newfoundland and Labrador), SI/2001-117. These references are verified in the pinned current CA1867 endnote 50. Reconcile the Newfoundland Act Table N entries for Terms 33, 38, 42 and 46 before declaring all retained Terms current.",
    ]),
}


def main():
    tags = json.loads((ROOT / "data/m2-act-tags.json").read_text())
    inventory = {r["schedule_item"]: r for r in json.loads((ROOT / "data/m2-inventory.json").read_text())["documents"]}
    documents = []
    for item, (appendix, start, end, languages, missing) in SPECS.items():
        row = inventory[item]
        sources = [RSC, SCHEDULE, "sources/justice/fra-fulltext.html"]
        tables = {2: ["m"], 3: ["r"], 4: ["c"], 6: ["p"], 10: ["c", "p"], 12: ["a"], 13: ["s"], 16: ["a", "n", "s"], 21: ["n"]}[item]
        for letter in tables:
            path = f"sources/m2/public-statutes-{letter}.html"
            if (ROOT / path).exists():
                sources.append(path)
        chain = [{"source": RSC, "provision": f"RSC1985 Appendix II No.{appendix}, PDF pp.{start}–{end}", "effect": "Official historical base located; complete current derivation remains pending at the stated integration links."}]
        if row["column_ii_amendment"] or row["column_iii_new_name"]:
            chain.append({"source": SCHEDULE, "parallel_source": "sources/justice/fra-fulltext.html", "provision": f"CA1982 s.53(1)–(2), Schedule item {item}", "effect": row["column_ii_amendment"] or "Renamed by Column III: " + row["column_iii_new_name"]})
        if item == 13:
            sources.append("sources/m2/saskatchewan-2022.html")
            chain.append({"source": "sources/m2/saskatchewan-2022.html", "provision": "Constitution Amendment, 2022 (Saskatchewan Act), SI/2022-25 ss.1–2", "effect": "Repeal Saskatchewan Act s.24 with retroactive effect to 1966-08-29; English source pinned, bilingual integration pending."})
        if item == 10:
            sources.extend(["sources/m2/complex-ontario1889-uk.pdf", "sources/m2/complex-ontario1889-uk.xml"])
            chain.append({"source": "sources/m2/complex-ontario1889-uk.pdf", "provision": "Original Chapter 28 only, pp.1–2; predecessor/successor Acts excluded", "effect": "Visually verified complete original top-level census: preamble, ss.1–2, one unnumbered Schedule; establishes base only."})
        documents.append({
            "schedule_item": item, "act": tags[str(item)]["act"], "closure_state": "pending",
            "missing_links": missing, "source_files": sources,
            "schedule_name_en": row["column_i_act_affected"],
            "base_census": {"rsc_appendix_ii_number": appendix, "rsc_pdf_pages": list(range(start, end + 1)), "scope": "Base page range verified; exact current constituent census pending integration, never represented as zero."},
            "amendment_chain": chain,
            "language_position": {"included": languages, "basis": "Authentic Canadian bilingual RSC base required and available." if item in [2,12,13] else "UK original English; RSC French translation is not authoritative. Authoritative bilingual Canadian amendments require separate integration where applicable."},
            "derived_provisions": [], "counts": None,
        })
    result = {"status": "DERIVED consolidation closure ledger; pending rows emit no current-law assertions", "documents": documents}
    (ROOT / "data/m2/complex.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(f"Recorded all {len(documents)} complex schedule documents with exact outstanding integration links.")


if __name__ == "__main__":
    main()
