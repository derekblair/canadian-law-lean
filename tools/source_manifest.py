#!/usr/bin/env python3
"""Verify downloaded bytes and regenerate the partial source manifest offline."""

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "sources"
DERIVED = {SOURCES / "secondary" / "audit-result.json"}


def main() -> None:
    records = []
    secondary = SOURCES / "secondary" / "metadata.json"
    if secondary.exists():
        for item in json.loads(secondary.read_text()):
            if item.get("file"):
                records.append((secondary.parent / item["file"], item))
    for metadata in sorted(SOURCES.rglob("*.metadata.json")):
        item = json.loads(metadata.read_text())
        records.append((metadata.parent / item["file"], item))

    manifest = []
    for path, record in records:
        content = path.read_bytes()
        digest = hashlib.sha256(content).hexdigest()
        assert digest == record["sha256"], f"Hash mismatch: {path}"
        if "bytes" in record:
            assert len(content) == record["bytes"], f"Size mismatch: {path}"
        manifest.append({
            "file": str(path.relative_to(ROOT)),
            "url": record["url"],
            "retrieved_utc": record.get("retrieved_utc", record.get("date", record.get("retrieval_date"))),
            "sha256": digest,
            "bytes": len(content),
        })
    manifest.sort(key=lambda item: item["file"])
    paths = {item["file"] for item in manifest}
    assert len(paths) == len(manifest), "Duplicate source path"
    for path in SOURCES.rglob("*"):
        if (path.is_file() and path not in DERIVED and 'derived' not in path.relative_to(SOURCES).parts
                and path.name not in {"metadata.json", "MANIFEST.json", "MANIFEST.md"}
                and not path.name.endswith(".metadata.json")):
            assert str(path.relative_to(ROOT)) in paths, f"Unrecorded source: {path}"

    (SOURCES / "MANIFEST.json").write_text(json.dumps({
        "status": "M1 and M2 pinned source evidence; M2 derived consolidations authorized 2026-12-09; M3 Criminal Code consolidation pinned 2026-12-10 (UTC)",
        "sources": manifest,
    }, ensure_ascii=False, indent=2) + "\n")
    lines = [
        "# Source manifest", "",
        "Pinned source evidence for M1, M2 and M3; see `../PIN-MANIFEST.md`, `../PIN-MANIFEST-M2.md` and `../PIN-MANIFEST-M3.md` for counts and scope.",
        "CanLII was inaccessible; the owner waived that gate on 2026-12-09 (see `../BLOCKED.md`).",
        "The official PDF text-layer inventory cross-check is recorded in `../PDF-INVENTORY.md`.",
        "Justice files are office-consolidation materials. The French CA1867 translation",
        "contained in full-document source files remains excluded from the formal corpus.",
        "Retrieved bytes are retained unchanged; hashes below were verified offline.", "",
        "`secondary/audit-result.json` is generated audit output, not a downloaded source.", "",
        "| File | Retrieved (UTC) | Bytes | SHA-256 | URL |",
        "|---|---|---:|---|---|",
    ]
    for item in manifest:
        lines.append(f'| `{item["file"]}` | {item["retrieved_utc"]} | {item["bytes"]} | '
                     f'`{item["sha256"]}` | {item["url"]} |')
    lines.extend(["", "Regenerate and verify with `python3 tools/source_manifest.py`.", ""])
    (SOURCES / "MANIFEST.md").write_text("\n".join(lines))
    print(f"Verified {len(manifest)} source files; manifest regenerated.")


if __name__ == "__main__":
    main()
