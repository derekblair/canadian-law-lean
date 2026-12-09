#!/usr/bin/env python3
"""Preserve public M2 source evidence without treating it as current law.

Usage: python3 tools/snapshot_m2b_brn.py NAME URL [NAME URL ...]
Raw successful responses and source_manifest-compatible metadata are retained.
Failures are recorded separately in data/m2b/brn-acquisition.json. No credentials,
cookies, or response headers are retained.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import re
import sys
from urllib.request import Request, urlopen, build_opener, HTTPCookieProcessor
from http.cookiejar import CookieJar

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "sources" / "m2b" / "boundary-resources-newfoundland"


def fetch(pair):
    name, url = pair
    if not re.fullmatch(r"[a-z0-9][a-z0-9.-]*", name):
        raise ValueError(f"Invalid evidence name: {name}")
    record = {"url": url, "retrieved_utc": datetime.now(timezone.utc).isoformat()}
    path = DEST / name
    if path.exists():
        metadata = json.loads(path.with_name(name + ".metadata.json").read_text())
        assert metadata["url"] == url
        assert sha256(path.read_bytes()).hexdigest() == metadata["sha256"]
        return {**metadata, "cached": True}
    try:
        request = Request(url, headers={"User-Agent": "Canadian-law-source-research/1.0"})
        opener = build_opener(HTTPCookieProcessor(CookieJar()))
        response = opener.open(request, timeout=25)
        if "archivee-archived" in response.geturl():
            response.read()
            response.close()
            response = opener.open(request, timeout=25)
            record["request_note"] = "Followed archive notice with transient cookie jar; no cookies persisted"
        with response:
            content = response.read()
            record.update(status=response.status, final_url=response.geturl(),
                          content_type=response.headers.get_content_type())
        if name.endswith(".pdf") and not content.startswith(b"%PDF-"):
            name = name[:-4] + ".response.html"
            path = DEST / name
            record["content_validation"] = "Expected PDF; received non-PDF response, retained as evidence only"
        path.write_bytes(content)
        record.update(file=name, bytes=len(content), sha256=sha256(content).hexdigest())
        path.with_name(name + ".metadata.json").write_text(json.dumps(record, indent=2) + "\n")
    except Exception as error:
        record.update(error=f"{type(error).__name__}: {error}")
    return record


def main():
    arguments = sys.argv[1:]
    if arguments == ["--verify"]:
        records = []
        for metadata in sorted(DEST.glob("*.metadata.json")):
            record = json.loads(metadata.read_text())
            path = DEST / record["file"]
            content = path.read_bytes()
            assert len(content) == record["bytes"], path
            assert sha256(content).hexdigest() == record["sha256"], path
            records.append(record)
        assert records, "No M2 source evidence"
        listed = {r["file"] for r in records}
        for path in DEST.iterdir():
            if path.is_file() and not path.name.endswith(".metadata.json") and path.name not in {"MANIFEST.json", "MANIFEST.md"}:
                assert path.name in listed, f"Unrecorded source: {path}"
        (DEST / "MANIFEST.json").write_text(json.dumps({
            "status": "Official evidence for authorized DERIVED consolidations; per-document closure in M2B-BOUNDARY-RESOURCES-NEWFOUNDLAND-SOURCE-REVIEW.md",
            "sources": records,
        }, indent=2) + "\n")
        lines = ["# M2b boundary, resources and Newfoundland source manifest", "",
            "This preserves official evidence for the authorized derived-consolidation method.",
            "The first 1985 PDF request returned an archive-notice HTML page; it is explicitly",
            "named `.response.html`; the actual PDF was subsequently retrieved and is separately pinned.",
            "Failures are recorded in `data/m2b/brn-acquisition.json`; archive notices are not statutory text.", "",
            "| File | URL | Retrieved UTC | Bytes | SHA-256 |",
            "|---|---|---|---:|---|"]
        for record in records:
            lines.append(f'| {record["file"]} | {record["url"]} | {record["retrieved_utc"]} | {record["bytes"]} | `{record["sha256"]}` |')
        lines += ["", "Verify offline: `python3 tools/snapshot_m2b_brn.py --verify`.", ""]
        (DEST / "MANIFEST.md").write_text("\n".join(lines))
        print(f"Verified {len(records)} M2b evidence files; per-document closure is recorded separately.")
        return
    if not arguments or len(arguments) % 2:
        raise SystemExit(__doc__)
    DEST.mkdir(parents=True, exist_ok=True)
    pairs = list(zip(arguments[::2], arguments[1::2]))
    if len({name for name, _ in pairs}) != len(pairs):
        raise ValueError("Duplicate output name")
    with ThreadPoolExecutor(max_workers=4) as pool:
        records = list(pool.map(fetch, pairs))
    log = ROOT / "data" / "m2b" / "brn-acquisition.json"
    previous = json.loads(log.read_text()) if log.exists() else []
    log.write_text(json.dumps(previous + records, indent=2) + "\n")
    for item in records:
        print(item.get("file", item["url"]), item.get("error", item.get("status")))


if __name__ == "__main__":
    main()
