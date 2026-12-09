#!/usr/bin/env python3
"""Account for every one of the 53 retained M2 pending-document occurrences.

Occurrence identity is the exact original source coordinate and character span,
not a regenerated ordinal. A multi-target reference is resolved only when its
whole recorded target set resolves. Unclosed mentions retain individual faults.
"""
from pathlib import Path
from collections import Counter
import json

ROOT = Path(__file__).resolve().parents[1]


def coordinate(record):
    return (record['language'], record['source_key'], record['start'], record['end'], record['quote'])


def main():
    baseline = json.loads((ROOT / 'data/m2b/retained-mentions-baseline.json').read_text())
    references = json.loads((ROOT / 'data/m2-references.json').read_text())
    nodes = json.loads((ROOT / 'data/corpus.json').read_text()) + json.loads((ROOT / 'data/m2-corpus.json').read_text())
    lookup = {(n['language'], n['key']): n for n in nodes}
    resolved = {coordinate(r): r for r in references['internal']}
    external = {coordinate(r): r for r in references['external']}
    records = []
    assert len(baseline['occurrences']) == 53
    assert len({r['id'] for r in baseline['occurrences']}) == 53, 'Duplicate baseline mention ID'
    assert len({coordinate(r) for r in baseline['occurrences']}) == 53, 'Duplicate baseline mention coordinate'
    for original in baseline['occurrences']:
        key = coordinate(original)
        assert (key in resolved) != (key in external), ('Lost or ambiguous baseline occurrence', original['id'])
        source = lookup[original['language'], original['source_key']]
        assert source['text'][original['start']:original['end']] == original['quote']
        record = {k: original[k] for k in ['source_key', 'language', 'start', 'end', 'quote']}
        record['baseline_id'] = original['id']
        if key in resolved:
            current = resolved[key]
            record.update(disposition='resolved', current_id=current['id'], targets=[])
            for target, language, status, territorial in zip(current['target_keys'], current['target_languages'],
                    current['target_statuses'], current['target_territorial_qualifications'], strict=True):
                node = lookup[language, target]
                assert node['status'] == status and node['territorialQualification'] == territorial
                record['targets'].append(dict(key=target, language=language, status=status,
                                              territorial_qualification=territorial))
        else:
            current = external[key]
            reason = current.get('reason') or current.get('unresolved_reason')
            assert reason, ('Missing fault explanation', original['id'])
            record.update(disposition='fault-reported', current_id=current['id'],
                          fault_id='M2B-MENTION-' + original['id'], reason=reason)
        records.append(record)
    counts = dict(Counter(r['disposition'] for r in records))
    output = dict(scope='Exactly the 53 retained M2 occurrences; no new extraction completeness claim',
                  baseline_commit=baseline['baseline_commit'], counts=counts, occurrences=records)
    (ROOT / 'data/m2b/mention-dispositions.json').write_text(json.dumps(output, ensure_ascii=False, indent=2) + '\n')
    lines = ['# M2b retained-mention audit', '', output['scope'] + '.', '',
             f'All 53 accounted for: {counts.get("resolved", 0)} resolved; {counts.get("fault-reported", 0)} individually fault-reported.', '',
             'Resolved target coordinates, languages, statuses and territorial qualifications enter the joined Lean reference certificates.',
             'Faults are source-closure limitations; they are not allegations of a defect in legislation.', '',
             '| Baseline ID | Source | Quote | Disposition | Targets or exact fault |',
             '|---|---|---|---|---|']
    for r in records:
        detail = '; '.join(f'{t["key"]} ({t["language"]}; {t["status"]}; {t["territorial_qualification"]})' for t in r.get('targets', []))
        detail = detail or r['fault_id'] + ': ' + r['reason']
        cells = [r['baseline_id'], r['source_key'] + ' (' + r['language'] + ')', r['quote'], r['disposition'], detail]
        lines.append('| ' + ' | '.join(s.replace('|', '&#124;').replace('\n', ' ') for s in cells) + ' |')
    (ROOT / 'M2B-MENTION-REVIEW.md').write_text('\n'.join(lines) + '\n')
    print('M2b baseline mention dispositions:', counts)


if __name__ == '__main__':
    main()
