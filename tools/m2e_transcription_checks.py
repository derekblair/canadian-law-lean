#!/usr/bin/env python3
"""Write data/m2e/transcription-checks.json from the M2e hand review.

The review (data/m2e/transcription-review.json) records how each OCR
disagreement class was settled against the page images. This re-runs every
OCR cross-check, refuses to write if the disagreement counts differ from the
reviewed counts, and emits the full disagreement lists next to the review.
"""
from collections import Counter
import json
from pathlib import Path
import sys

from ocr_crosscheck import check

ROOT = Path(__file__).resolve().parent.parent
REVIEW = ROOT / 'data/m2e/transcription-review.json'
OUTPUT = ROOT / 'data/m2e/transcription-checks.json'


def main():
    review = json.loads(REVIEW.read_text(encoding='utf-8'))
    checks, stale = [], []
    for entry in review['ocr_crosschecks']:
        result = check(str(ROOT / entry['witness_file']), str(ROOT / entry['ocr']), *entry['ocr_lines'])
        counts = Counter(item['op'] for item in result['disagreements'])
        counts = {op: counts.get(op, 0) for op in ('replace', 'delete', 'insert')}
        if counts != entry['reviewed_counts']:
            stale.append(f"{entry['witness_file']} vs {entry['ocr']}: now {counts}, reviewed {entry['reviewed_counts']}")
        checks.append({**{k: v for k, v in entry.items() if k != 'reviewed_counts'},
                       'transcription_tokens': result['transcription_tokens'], 'counts': counts,
                       'disagreements': result['disagreements']})
    if stale:
        sys.exit('transcription changed since review; re-adjudicate:\n' + '\n'.join(stale))
    output = {'scope': review['scope'], 'ocr_crosschecks': checks,
              'edition_1948': review['edition_1948'], 'facsimile_1978': review['facsimile_1978']}
    OUTPUT.write_text(json.dumps(output, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'{OUTPUT.relative_to(ROOT)}: {len(checks)} OCR cross-checks match their reviewed counts')


if __name__ == '__main__':
    main()
