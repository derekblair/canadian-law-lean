#!/usr/bin/env python3
"""Independently inventory section labels from the pinned official PDF.

Requires the already installed Poppler pdftotext. Does not fetch sources or
install dependencies. HTML comparison input is a JSON object mapping
"CA1867/en", "CA1982/en", "CA1982/fr", "CanadaAct1982/en" and
"CanadaAct1982/fr" to lists of section labels.
"""

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).resolve().parents[1]
DERIVED = ROOT / "sources" / "derived"
PINNED_PDF_SHA256 = "9a1589a94f14b74e3d5708f84fec3c89bdb23778f609b23d58a34fcc905657ba"
SCOPE = (
    ("CA1867", "en", 16, 52),
    ("CanadaAct1982", "en", 62, 62),
    ("CA1982", "en", 63, 79),
    ("CanadaAct1982", "fr", 62, 62),
    ("CA1982", "fr", 63, 79),
)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def extract(pdf, filename, extra_args=()):
    output = DERIVED / filename
    process = subprocess.run(
        ["pdftotext", *extra_args, "-layout", str(pdf), str(output)],
        capture_output=True, text=True, check=True,
    )
    warnings = process.stderr.splitlines()
    # Poppler reports invalid source font weights; preserve this in evidence.
    return output.read_text(), {
        "file": str(output.relative_to(ROOT)), "sha256": digest(output),
        "command": ["pdftotext", *extra_args, "-layout", str(pdf.relative_to(ROOT)),
                    str(output.relative_to(ROOT))],
        "warning_count": len(warnings), "distinct_warnings": sorted(set(warnings)),
    }


def excluded_candidate(label, remainder):
    if "À jour au 1er janvier 2024" in remainder:
        return "French-column page footer"
    if label == "30" and remainder.startswith("& 31 Victoria"):
        return "Regnal-year citation, not a section"
    if label == "1" and remainder.startswith("of that year"):
        return "Continuation of July 1 population-date text in section 51"
    if label == "1982" and remainder.startswith(("ne font pas partie", "sur le Canada")):
        return "Continuation of the title Loi de 1982 sur le Canada"
    return None


def inventory(pdf):
    if digest(pdf) != PINNED_PDF_SHA256:
        raise ValueError("PDF content changed; review page boundaries before extracting")
    DERIVED.mkdir(exist_ok=True, parents=True)
    full, full_info = extract(pdf, "constitution-pdf-layout.txt")
    english, english_info = extract(pdf, "constitution-pdf-en.txt", (
        "-f", "16", "-l", "79", "-x", "0", "-y", "0", "-W", "306", "-H", "792",
    ))
    french, french_info = extract(pdf, "constitution-pdf-fr-1982.txt", (
        "-f", "62", "-l", "79", "-x", "306", "-y", "0", "-W", "306", "-H", "792",
    ))
    texts = {"en": (english.split("\f"), 16), "fr": (french.split("\f"), 62)}
    groups, excluded = {}, []
    for act, language, first_page, last_page in SCOPE:
        entries = []
        pages, offset = texts[language]
        for page_number in range(first_page, last_page + 1):
            page = pages[page_number - offset]
            for line_number, line in enumerate(page.splitlines(), 1):
                match = re.match(r"^\s*(\d+[A-Z]*(?:\.\d+)?)\s+(.+)$", line)
                if not match:
                    continue
                label, remainder = match.groups()
                entry = {
                    "label": label, "pdf_page": page_number,
                    "extracted_line": line_number, "source_line": line.strip(),
                }
                reason = excluded_candidate(label, remainder)
                if reason:
                    excluded.append({"act": act, "language": language,
                                     **entry, "reason": reason})
                else:
                    entries.append(entry)
        labels = [entry["label"] for entry in entries]
        if len(labels) != len(set(labels)):
            raise ValueError(f"Duplicate section candidates for {act}:{language}")
        groups[f"{act}/{language}"] = {"count": len(entries), "labels": labels,
                                      "entries": entries}

    full_pages = full.split("\f")
    schedule_items = {}
    for language, first, last in (("en", 80, 82), ("fr", 83, 85)):
        items = []
        for number in range(first, last + 1):
            for line_number, line in enumerate(full_pages[number - 1].splitlines(), 1):
                match = re.match(r"^(\d+)\.\s{2,}(.+)$", line)
                if match:
                    items.append({"label": match[1], "pdf_page": number,
                                  "extracted_line": line_number, "source_line": line})
        labels = [item["label"] for item in items]
        assert labels == [str(i) for i in range(1, 31)]
        schedule_items[language] = items

    headings = []
    for number in range(53, 62):
        for line in full_pages[number - 1].splitlines():
            match = re.match(r"^THE (FIRST|SECOND|THIRD|FOURTH|FIFTH|SIXTH) SCHEDULE", line)
            if match and match[1] not in [heading["ordinal"] for heading in headings]:
                headings.append({"ordinal": match[1], "pdf_page": number})
    assert len(headings) == 6
    for act in ("CA1982", "CanadaAct1982"):
        assert groups[f"{act}/en"]["labels"] == groups[f"{act}/fr"]["labels"]
    return {
        "source": str(pdf.relative_to(ROOT)), "source_sha256": digest(pdf),
        "pdf_current_to": "2024-01-01", "page_numbers": "physical, one-based",
        "scope": "section labels; six 1867 schedule headings; 1982 schedule item labels",
        "method": "independent PDF text layer, separately cropped English/French columns",
        "extractions": [full_info, english_info, french_info],
        "sections": groups, "excluded_numeric_candidates": excluded,
        "CA1867_schedules": headings, "CA1982_schedule_items": schedule_items,
    }


def compare(result, html_path):
    html = json.loads(html_path.read_text())
    comparisons = {}
    for key, group in result["sections"].items():
        labels = html[key]
        if len(labels) != len(set(labels)):
            raise ValueError(f"Duplicate HTML section labels in {key}")
        pdf_labels = group["labels"]
        comparisons[key] = {
            "pdf_count": len(pdf_labels), "html_count": len(labels),
            "pdf_only": [label for label in pdf_labels if label not in labels],
            "html_only": [label for label in labels if label not in pdf_labels],
            "same_order": pdf_labels == labels,
        }
    result["html_comparison"] = {
        "source": str(html_path.relative_to(ROOT)), "sha256": digest(html_path),
        "groups": comparisons,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", type=Path, default=ROOT / "sources/semantics/ba647721.pdf")
    parser.add_argument("--html-inventory", type=Path)
    args = parser.parse_args()
    result = inventory(args.pdf.resolve())
    if args.html_inventory:
        compare(result, args.html_inventory.resolve())
    (DERIVED / "pdf-inventory.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({key: group["count"] for key, group in result["sections"].items()}, indent=2))


if __name__ == "__main__":
    main()
