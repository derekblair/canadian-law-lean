#!/usr/bin/env python3
"""Check saved secondary-source evidence without making network requests."""

import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "sources" / "secondary"


def main() -> None:
    metadata = json.loads((SOURCES / "metadata.json").read_text())
    for item in metadata:
        if item.get("file"):
            content = (SOURCES / item["file"]).read_bytes()
            assert hashlib.sha256(content).hexdigest() == item["sha256"], item["file"]
            assert len(content) == item["bytes"], item["file"]

    tree = json.loads((SOURCES / "github-tree-object.json").read_text())
    assert tree["truncated"] is False
    paths = [entry["path"] for entry in tree["tree"]]
    path_matches = [path for path in paths if any(
        part in path.casefold() for part in ("const", "1867", "1982")
    )]
    lookup = ET.parse(SOURCES / "github-lookup.xml").getroot()
    titles = {element.text for tag in ("ShortTitle", "ReversedShortTitle")
              for element in lookup.iter(tag) if element.text}
    targets = {
        "Constitution Act, 1867", "Constitution Act, 1982", "Canada Act 1982",
        "Loi constitutionnelle de 1867", "Loi constitutionnelle de 1982",
        "Loi de 1982 sur le Canada",
    }
    related_titles = sorted(title for title in titles if any(
        term in title.casefold() for term in (
            "constitution act", "constitutionnelle", "canada act 1982",
            "1982 sur le canada",
        )
    ))
    commit = json.loads((SOURCES / "github-commit.json").read_text())
    assert commit["commit"]["tree"]["sha"] == tree["sha"]
    print(json.dumps({
        "github_commit": commit["sha"],
        "github_tree": tree["sha"],
        "tree_entries": len(paths),
        "tree_truncated": tree["truncated"],
        "matching_paths": path_matches,
        "lookup_statute_records": len(list(lookup.iter("Statute"))),
        "lookup_regulation_records": len(list(lookup.iter("Regulation"))),
        "target_title_matches": sorted(titles & targets),
        "related_titles": related_titles,
        "saved_files_verified": sum(bool(item.get("file")) for item in metadata),
        "canlii_failed_requests": sum(
            "canlii.org" in item["url"] and bool(item.get("error"))
            for item in metadata
        ),
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
