#!/usr/bin/env python3
"""Write ``data/<stage>/attempts.json`` from one research stage's raw pins.

Every raw response under ``sources/<stage>/`` has adjacent metadata written by
``archival_snapshot.py``. This ledger re-verifies each file's SHA-256 and byte
count offline and lists them in a stable order. Relevance and access outcomes
are reviewed in the stage's report; HTTP success is not a source-closure finding.
"""
from hashlib import sha256
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ['file', 'url', 'final_url', 'retrieved_utc', 'status', 'content_type', 'bytes',
          'sha256', 'source_note', 'request_method', 'request_body']


def ledger(stage):
    responses = []
    for metadata_path in sorted((ROOT / 'sources' / stage).rglob('*.metadata.json')):
        metadata = json.loads(metadata_path.read_text())
        raw = metadata_path.with_name(metadata['file'])
        content = raw.read_bytes()
        assert sha256(content).hexdigest() == metadata['sha256'], raw
        assert len(content) == metadata['bytes'], raw
        responses.append({'path': str(raw.relative_to(ROOT)), **{k: metadata.get(k) for k in FIELDS}})
    return responses


def main(stage, scope):
    out = ROOT / 'data' / stage / 'attempts.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    responses = ledger(stage)
    out.write_text(json.dumps({'scope': scope, 'responses': responses}, ensure_ascii=False, indent=2) + '\n')
    print(f'{stage}: {len(responses)} raw responses verified and listed in {out.relative_to(ROOT)}')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit('Usage: stage_ledger.py stage scope-sentence')
    main(*sys.argv[1:])
