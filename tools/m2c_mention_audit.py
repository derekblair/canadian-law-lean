#!/usr/bin/env python3
"""Recheck all thirteen Manitoba mentions retained at the M2b boundary."""
from collections import Counter
from pathlib import Path
import json

from m2b_mention_audit import coordinate

ROOT = Path(__file__).resolve().parents[1]


def main():
    baseline = json.loads((ROOT / 'data/m2c/retained-mentions-baseline.json').read_text())
    refs = json.loads((ROOT / 'data/m2-references.json').read_text())
    nodes = json.loads((ROOT / 'data/corpus.json').read_text()) + json.loads((ROOT / 'data/m2-corpus.json').read_text())
    lookup = {(p['language'], p['key']): p for p in nodes}
    internal = {coordinate(r): r for r in refs['internal']}
    external = {coordinate(r): r for r in refs['external']}
    originals = baseline['occurrences']
    assert len(originals) == 13 and len({coordinate(r) for r in originals}) == 13
    assert sum(r['original_m2_baseline_id'] is not None for r in originals) == 11
    records = []
    for old in originals:
        key = coordinate(old)
        assert (key in internal) != (key in external), ('Lost or ambiguous retained mention', old['id'])
        source = lookup[old['language'], old['source_key']]
        assert source['text'][old['start']:old['end']] == old['quote']
        record = dict(old)
        if key in internal:
            current = internal[key]
            targets = []
            for target, language, status, territory in zip(current['target_keys'], current['target_languages'],
                    current['target_statuses'], current['target_territorial_qualifications'], strict=True):
                node = lookup[language, target]
                assert node['status'] == status and node['territorialQualification'] == territory
                targets.append(dict(key=target, language=language, status=status, territorial_qualification=territory))
            record.update(disposition='resolved', current_id=current['id'], targets=targets)
        else:
            current = external[key]
            reason = current.get('reason') or current.get('unresolved_reason')
            assert reason
            record.update(disposition='fault-reported', current_id=current['id'],
                          fault_id='M2C-MENTION-' + old['id'], reason=reason)
        records.append(record)
    counts = dict(Counter(r['disposition'] for r in records))
    result = dict(scope=baseline['scope'], baseline_commit=baseline['baseline_commit'],
                  counts=counts, occurrences=records)
    (ROOT / 'data/m2c/mention-dispositions.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    lines = ['# M2c retained Manitoba mention audit', '', baseline['scope'], '',
             f"All13 accounted for: {counts.get('resolved', 0)} resolved; {counts.get('fault-reported', 0)} individually fault-reported.", '',
             'The original11 retained mentions and the two later resource-agreement mentions',
             'are all shown. Repealed targets may resolve only when a source-closed node exists;',
             'no missing provision receives an invented target or an assumed repeal status.', '',
             '| M2b ID / original M2 ID | Source and language | Exact quote | Result | Targets or fault |',
             '|---|---|---|---|---|']
    for r in records:
        detail = '; '.join(f"{t['key']} ({t['language']}; {t['status']}; {t['territorial_qualification']})" for t in r.get('targets', []))
        detail = detail or r['fault_id'] + ': ' + r['reason']
        cells = [r['id'] + ' / ' + (r['original_m2_baseline_id'] or 'new in M2b'),
                 r['source_key'] + ' (' + r['language'] + ')', r['quote'], r['disposition'], detail]
        lines.append('| ' + ' | '.join(x.replace('|', '&#124;').replace('\n', ' ') for x in cells) + ' |')
    lines += ['', 'These are checked extraction occurrences, not a claim of exhaustive natural-language extraction.',
              'Reproduce offline: `python3 tools/m2c_mention_audit.py`.', '']
    (ROOT / 'M2C-MENTION-REVIEW.md').write_text('\n'.join(lines))
    print('M2c retained mention dispositions:', counts)


if __name__ == '__main__':
    main()
