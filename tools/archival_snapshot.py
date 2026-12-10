#!/usr/bin/env python3
"""Snapshot public archival responses into one research stage's source folder.

Raw response bytes and adjacent metadata do not imply statutory source closure.
Each research stage keeps its own destination (``sources/<stage>/``); explicit
failed access results are retained like successes. No credentials are used.

A response whose body is shorter than its declared Content-Length is rejected
rather than pinned: the Internet Archive image service has returned truncated
bodies to earlier stages, and a truncated scan must never become evidence.
"""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_NOTE = "Catalogue/access finding; statutory contents not yet reviewed"


def pin(stage, name, url, note=DEFAULT_NOTE, data=None):
    """Return the pinned bytes for ``url``, downloading them once.

    An existing pin is re-verified (same URL, same SHA-256) instead of being
    fetched again, so reruns are offline and cannot silently replace evidence.
    """
    path = ROOT / "sources" / stage / name
    path.parent.mkdir(parents=True, exist_ok=True)
    metadata_path = path.with_name(path.name + ".metadata.json")
    if path.exists():
        metadata = json.loads(metadata_path.read_text())
        assert metadata["url"] == url, (name, metadata["url"], url)
        assert sha256(path.read_bytes()).hexdigest() == metadata["sha256"], name
        return path.read_bytes()
    at = datetime.now(timezone.utc).isoformat()
    try:
        response = urlopen(Request(url, data=data, headers={"User-Agent": "Mozilla/5.0"}), timeout=90)
    except HTTPError as error:
        response = error
    with response:
        content = response.read()
        declared = response.headers.get("Content-Length")
        if declared is not None and int(declared) != len(content):
            raise IOError(f"Truncated response for {url}: {len(content)} of {declared} bytes")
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
    print(json.dumps({"file": f"{stage}/{name}", "status": metadata["status"], "bytes": len(content)}), flush=True)
    return content


if __name__ == "__main__":
    if len(sys.argv) not in (4, 5):
        raise SystemExit("Usage: archival_snapshot.py stage relative-output-path URL [note]")
    pin(*sys.argv[1:])
