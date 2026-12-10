#!/usr/bin/env python3
"""Snapshot public archival responses, including explicit failed access results.

Raw response bytes and adjacent metadata do not imply statutory source closure.
Use a separate destination for each research route. No credentials are used.
"""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen
import json
import sys

ROOT = Path(__file__).resolve().parents[1]


def pin(name, url, note="Catalogue/access finding; statutory contents not yet reviewed", data=None):
    path = ROOT / "sources/m2d" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    metadata_path = path.with_name(path.name + ".metadata.json")
    if path.exists():
        metadata = json.loads(metadata_path.read_text())
        assert metadata["url"] == url
        assert sha256(path.read_bytes()).hexdigest() == metadata["sha256"]
        return path.read_bytes()
    at = datetime.now(timezone.utc).isoformat()
    try:
        response = urlopen(Request(url, data=data, headers={"User-Agent": "Mozilla/5.0"}), timeout=45)
    except HTTPError as error:
        response = error
    with response:
        content = response.read()
        metadata = {
            "file": path.name, "url": url, "final_url": response.geturl(),
            "retrieved_utc": at, "status": response.status,
            "content_type": response.headers.get("Content-Type"),
            "bytes": len(content), "sha256": sha256(content).hexdigest(),
            "source_note": note,
            "request_method": "POST" if data is not None else "GET",
            "request_body": data.decode() if data is not None else None,
        }
    path.write_bytes(content)
    metadata_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"file": name, "status": metadata["status"], "bytes": len(content)}), flush=True)
    return content


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: m2d_snapshot.py relative-output-path URL")
    pin(sys.argv[1], sys.argv[2])
