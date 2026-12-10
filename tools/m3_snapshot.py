#!/usr/bin/env python3
"""Pin the Justice Laws consolidation of the Criminal Code, RSC 1985, c C-46.

Usage:
  python3 tools/m3_snapshot.py            acquire missing files (sequential, retried)
  python3 tools/m3_snapshot.py --verify   offline: verify bytes, regenerate MANIFEST

English and French are both authoritative (federal bilingual enactment), so each
publication format is pinned in both languages. Original bytes are retained with
a source_manifest-compatible sidecar (<file>.metadata.json). Every attempt,
including transient connection resets and any alternate official-host retrieval,
is appended to data/m3/acquisition.json. No cookies, credentials or response
headers other than the content type are retained.
"""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import signal
import sys
import time
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'sources' / 'm3' / 'criminal-code'
LOG = ROOT / 'data' / 'm3' / 'acquisition.json'
AGENT = 'Canadian-law-source-research/1.0'
WAITS = [0, 3, 8, 15, 30, 45, 60, 90]

# (file, role, [primary laws-lois URL, alternate official Justice Laws host URL])
FILES = [
    ('C-46-eng.xml', 'Primary structured English consolidation (Justice Laws XML)',
     ['https://laws-lois.justice.gc.ca/eng/XML/C-46.xml',
      'https://laws.justice.gc.ca/eng/XML/C-46.xml']),
    ('C-46-fra.xml', 'Primary structured French consolidation (Justice Laws XML)',
     ['https://laws-lois.justice.gc.ca/fra/XML/C-46.xml',
      'https://lois.justice.gc.ca/fra/XML/C-46.xml']),
    ('C-46-eng-fulltext.html', 'English full-text HTML rendering; independent inventory witness',
     ['https://laws-lois.justice.gc.ca/eng/acts/C-46/FullText.html',
      'https://laws.justice.gc.ca/eng/acts/C-46/FullText.html']),
    ('C-46-fra-textecomplet.html', 'French full-text HTML rendering; independent inventory witness',
     ['https://laws-lois.justice.gc.ca/fra/lois/C-46/TexteComplet.html',
      'https://lois.justice.gc.ca/fra/lois/C-46/TexteComplet.html']),
    ('C-46-eng-index.html', 'English Act index page: currency and last-amended dates',
     ['https://laws-lois.justice.gc.ca/eng/acts/C-46/index.html',
      'https://laws.justice.gc.ca/eng/acts/C-46/index.html']),
    ('C-46-fra-index.html', 'French Act index page: currency and last-amended dates',
     ['https://laws-lois.justice.gc.ca/fra/lois/C-46/index.html',
      'https://lois.justice.gc.ca/fra/lois/C-46/index.html']),
]


def validate(name, content):
    if name.endswith('.xml'):
        if not content.lstrip().startswith(b'<?xml'):
            raise ValueError('expected XML declaration')
        ET.fromstring(content)
    elif b'<html' not in content[:4096].lower():
        raise ValueError('expected an HTML document')


def interrupted(signum, _frame):
    raise KeyboardInterrupt(f'terminated by signal {signum}')


def record_attempt(attempts, record):
    """Persist after every attempt so an interrupted run never loses evidence."""
    attempts.append(record)
    LOG.write_text(json.dumps(attempts, ensure_ascii=False, indent=2) + '\n')


def attempt(name, url, attempts):
    at = datetime.now(timezone.utc).isoformat()
    record = {'file': name, 'url': url, 'attempted_utc': at}
    try:
        with urlopen(Request(url, headers={'User-Agent': AGENT}), timeout=90) as response:
            content = response.read()
            record.update(status=response.status, final_url=response.geturl(),
                          content_type=response.headers.get_content_type())
        if record['status'] != 200:
            raise ValueError(f'HTTP {record["status"]}')
        validate(name, content)
        record.update(outcome='pinned', bytes=len(content), sha256=sha256(content).hexdigest())
        record_attempt(attempts, record)
        return content, record
    except Exception as error:  # every failure is evidence, never silently dropped
        record.update(outcome='failed', error=f'{type(error).__name__}: {error}')
        record_attempt(attempts, record)
        return None, record


def acquire():
    DEST.mkdir(parents=True, exist_ok=True)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    attempts = json.loads(LOG.read_text()) if LOG.exists() else []
    signal.signal(signal.SIGTERM, interrupted)
    try:
        for name, role, urls in FILES:
            path = DEST / name
            if path.exists():
                metadata = json.loads(path.with_name(name + '.metadata.json').read_text())
                assert sha256(path.read_bytes()).hexdigest() == metadata['sha256'], path
                print(name, 'cached', flush=True)
                continue
            content = record = None
            for url in urls:
                for wait in WAITS:
                    time.sleep(wait)
                    content, record = attempt(name, url, attempts)
                    print(name, url, record['outcome'], record.get('error', record.get('bytes')), flush=True)
                    if content is not None:
                        break
                if content is not None:
                    break
            if content is None:
                raise SystemExit(f'Unable to pin {name}; attempts recorded in {LOG.relative_to(ROOT)}')
            path.write_bytes(content)
            metadata = {
                'file': name, 'url': record['url'], 'final_url': record['final_url'],
                'requested_urls': urls, 'retrieved_utc': record['attempted_utc'],
                'retrieval_date': record['attempted_utc'][:10], 'status': record['status'],
                'content_type': record['content_type'], 'bytes': len(content),
                'sha256': record['sha256'], 'role': role,
                'publisher': 'Department of Justice Canada, Justice Laws Website',
            }
            path.with_name(name + '.metadata.json').write_text(
                json.dumps(metadata, ensure_ascii=False, indent=2) + '\n')
    finally:
        LOG.write_text(json.dumps(attempts, ensure_ascii=False, indent=2) + '\n')


def verify():
    records, missing = [], []
    for name, role, urls in FILES:
        path = DEST / name
        if not path.exists():
            missing.append((name, role, urls))
            continue
        record = json.loads(path.with_name(name + '.metadata.json').read_text())
        content = path.read_bytes()
        assert record['file'] == name, path
        assert len(content) == record['bytes'], f'Size mismatch: {path}'
        assert sha256(content).hexdigest() == record['sha256'], f'Hash mismatch: {path}'
        validate(name, content)
        records.append(record)
    listed = {record['file'] for record in records}
    for path in DEST.iterdir():
        if path.is_file() and not path.name.endswith('.metadata.json') and path.name not in {'MANIFEST.json', 'MANIFEST.md'}:
            assert path.name in listed, f'Unrecorded source: {path}'
    (DEST / 'MANIFEST.json').write_text(json.dumps({
        'status': 'M3 tranche 1 pin: Justice Laws consolidation of the Criminal Code, RSC 1985, c C-46, English and French',
        'sources': records,
        'not_pinned': [{'file': name, 'role': role, 'requested_urls': urls} for name, role, urls in missing],
    }, ensure_ascii=False, indent=2) + '\n')
    lines = ['# M3 Criminal Code source manifest', '',
             'Original bytes of the Justice Laws consolidation of the *Criminal Code*,',
             'R.S.C. 1985, c. C-46, in both authoritative languages. XML is the primary',
             'structured source; the full-text HTML pages are an independent inventory',
             'witness; the index pages record the published currency dates. Attempts,',
             'including transient connection resets, are in `data/m3/acquisition.json`.', '',
             '| File | Role | URL | Retrieved UTC | Bytes | SHA-256 |',
             '|---|---|---|---|---:|---|']
    for record in records:
        lines.append(f'| `{record["file"]}` | {record["role"]} | {record["url"]} | '
                     f'{record["retrieved_utc"]} | {record["bytes"]} | `{record["sha256"]}` |')
    if missing:
        lines += ['', 'Not pinned (every failed attempt is in `data/m3/acquisition.json`; nothing depends on these files):', '']
        lines += [f'- `{name}` — {role}' for name, role, _urls in missing]
    lines += ['', 'Verify offline: `python3 tools/m3_snapshot.py --verify`.', '']
    (DEST / 'MANIFEST.md').write_text('\n'.join(lines))
    print(f'Verified {len(records)} M3 Criminal Code source files; {len(missing)} not pinned.')


if __name__ == '__main__':
    if sys.argv[1:] == ['--verify']:
        verify()
    elif sys.argv[1:]:
        raise SystemExit(__doc__)
    else:
        acquire()
