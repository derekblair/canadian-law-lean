#!/usr/bin/env python3
"""Write data/m2e/transcription-checks.json from the M2e hand review.

The review (data/m2e/transcription-review.json) records how each OCR
disagreement class was settled against the page images. This re-runs every
OCR cross-check, refuses to write if the disagreement counts differ from the
reviewed counts, and emits the full disagreement lists next to the review.

A witness with no OCR (a French print, where no French OCR model is installed)
is checked against its English counterpart instead: the reviewed vocabulary
maps numerals, ordinals and compass words of each language to shared tokens,
and the two token sequences must be identical and of the reviewed length.
"""
from collections import Counter
import json
from pathlib import Path
import re
import sys

from ocr_crosscheck import check

ROOT = Path(__file__).resolve().parent.parent
REVIEW = ROOT / 'data/m2e/transcription-review.json'
OUTPUT = ROOT / 'data/m2e/transcription-checks.json'


def described_sequence(witness_path, vocabulary):
    """Shared tokens of the text from the witness's substitution_marker onwards."""
    witness = json.loads(Path(witness_path).read_text(encoding='utf-8'))
    [section] = witness['sections']
    text = section['text']
    start = text.index(witness['substitution_marker'])
    return [vocabulary[word] for word in re.findall(r'[\w-]+', text[start:].lower()) if word in vocabulary]


def bilingual_check(entry):
    """Compare the shared-token sequences of the English and French witnesses."""
    sequences = {language: described_sequence(ROOT / path, entry['vocabulary'][language])
                 for language, path in entry['witnesses'].items()}
    english, french = sequences['en'], sequences['fr']
    problems = []
    if english != french:
        problems.append(f"sequences differ (en {len(english)} tokens, fr {len(french)} tokens)")
    if len(english) != entry['reviewed_tokens']:
        problems.append(f"now {len(english)} tokens, reviewed {entry['reviewed_tokens']}")
    result = {key: entry[key] for key in ('witnesses', 'scope', 'purpose')}
    result.update({'tokens': len(english), 'identical': english == french, 'sequence': english})
    return result, problems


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
    sequences = []
    for entry in review['bilingual_sequence_checks']:
        result, problems = bilingual_check(entry)
        stale.extend(f"{entry['witnesses']['fr']} vs {entry['witnesses']['en']}: {problem}" for problem in problems)
        sequences.append(result)
    if stale:
        sys.exit('transcription changed since review; re-adjudicate:\n' + '\n'.join(stale))
    output = {'scope': review['scope'], 'ocr_crosschecks': checks, 'bilingual_sequence_checks': sequences,
              'edition_1948': review['edition_1948'], 'facsimile_1978': review['facsimile_1978']}
    OUTPUT.write_text(json.dumps(output, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'{OUTPUT.relative_to(ROOT)}: {len(checks)} OCR cross-checks match their reviewed counts; '
          f'{len(sequences)} bilingual sequence checks agree')


if __name__ == '__main__':
    main()
