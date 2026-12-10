#!/usr/bin/env python3
"""Reproduce a research census, not a current Manitoba consolidation.

Reuses the existing bilingual RSC text-layer reader. The historical text is
explicitly a finding aid; no Provision or Lean node is emitted by this script.
Legal dispositions live in the separately reviewed decisions file.
"""
from hashlib import sha256
from pathlib import Path
import json
import re

from m2b_prairies import extract, normalize

ROOT = Path(__file__).resolve().parents[1]
BASE = 'sources/m2/rsc-appendices-1985.pdf'


def main():
    raw = extract(dict(stem='manitoba-m2c', first=203, last=212,
                       schedule=999, start=340))
    witnesses = {}
    for language, areas in raw.items():
        chunks = {'preamble': []}
        current, expected = 'preamble', 1
        for line in areas['body']:
            match = re.match(r'^(\d+)\.\s+(.*)', line['text'])
            if match and int(match[1]) == expected:
                current = match[1]
                expected += 1
                chunks[current] = []
                line = {**line, 'text': match[2]}
            chunks[current].append(line)
        assert expected == 37, (language, expected)
        witnesses[language] = {}
        for key, lines in chunks.items():
            text = normalize(lines)
            witnesses[language][key] = dict(
                text_layer_finding_aid=text,
                sha256=sha256(text.encode()).hexdigest(),
                source=BASE, source_pages=sorted({x['page'] for x in lines}))
    result = dict(
        scope='Historical RSC1985 Appendix II No.8 finding aid; NOT a current consolidation or formal corpus',
        warning='Text-layer transcription is not a visually certified legal text. Hashes establish reproducibility only.',
        source_sha256=sha256((ROOT / BASE).read_bytes()).hexdigest(),
        sections_per_language=36, witnesses=witnesses)
    (ROOT / 'data/m2c/manitoba-base-census.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    decisions_path = ROOT / 'data/m2c/manitoba-dispositions.json'
    if not decisions_path.exists():
        return
    decisions = json.loads(decisions_path.read_text())
    entries = decisions['provisions']
    assert [p['coordinate'] for p in entries if p['kind'] == 'section'] == [str(i) for i in range(1, 37)]
    assert len({p['coordinate'] for p in entries}) == len(entries)
    for entry in entries:
        assert entry['disposition'] and entry['evidence']
        for evidence in entry['evidence']:
            assert (ROOT / evidence['source']).is_file(), evidence
    lines = ['# Manitoba provision disposition inventory', '',
             decisions['scope'], '', decisions['verdict'], '',
             'All 36 historical sections, their 21 explicitly numbered subordinate clauses,',
             'the title and preamble are inventoried below. These 59 research coordinates',
             'are not 59 formal nodes or a certified current constituent census.',
             'A pending legal status is never coerced to inForce, repealed or spent.', '',
             'Bilingual historical witnesses: `data/m2c/manitoba-base-census.json`.',
             'The original Canadian Act has authentic English and French. The text layer',
             'is a finding aid, not a replacement for the pinned bilingual page images.', '',
             '| Coordinate | Subject | Disposition / exact qualification | Evidence |',
             '|---|---|---|---|']
    for entry in entries:
        evidence = '; '.join(f"`{x['source']}`: {x['locator']}" for x in entry['evidence'])
        cells = [entry['coordinate'], entry['subject'], entry['disposition'], evidence]
        lines.append('| ' + ' | '.join(x.replace('|', '&#124;').replace('\n', ' ') for x in cells) + ' |')
    lines += ['', 'Reproduce offline: `python3 tools/m2c_manitoba_inventory.py`.', '']
    (ROOT / 'M2C-PROVISION-INVENTORY.md').write_text('\n'.join(lines))
    print(f'Manitoba research inventory: {len(entries)} coordinates, 36 sections; no formal nodes emitted.')


if __name__ == '__main__':
    main()
