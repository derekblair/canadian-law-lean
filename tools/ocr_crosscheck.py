#!/usr/bin/env python3
"""Token disagreements between a visual transcription and a page OCR.

OCR is a finding aid, never the text. This module lists every place where a
witness transcription (data/<stage>/text/*.json) and a range of OCR lines
disagree, so that each disagreement can be settled against the page image.
Line-end hyphenation in the OCR is joined before comparison; marginal notes
are not part of the transcription string, so they surface as OCR insertions.
"""
from difflib import SequenceMatcher
import json
import re
import sys

from collation import tokens

LINE_END_HYPHEN = re.compile(r'-\s*\n\s*')


def transcription_text(witness, first=None, last=None):
    """Section numbers, enacted text and source notes, in order, as one string."""
    parts = []
    for section in witness['sections']:
        number = int(section['number'])
        if (first is not None and number < first) or (last is not None and number > last):
            continue
        parts.append(f"{section['number']}. {section['text']} {section.get('source_note') or ''}")
    return ' '.join(parts)


def ocr_text(path, first_line, last_line):
    """OCR lines first_line..last_line (1-based, inclusive), hyphenation joined."""
    with open(path, encoding='utf-8', errors='replace') as handle:
        lines = handle.read().split('\n')
    return LINE_END_HYPHEN.sub('', '\n'.join(lines[first_line - 1:last_line]))


def disagreements(transcription, ocr, context=5):
    """Aligned disagreements: op is replace, delete (OCR lacks it) or insert (OCR only)."""
    left, right = tokens(transcription), tokens(ocr)
    matcher = SequenceMatcher(None, left, right, autojunk=False)
    found = []
    for op, i1, i2, j1, j2 in matcher.get_opcodes():
        if op == 'equal':
            continue
        found.append({
            'op': op,
            'transcription': ' '.join(left[i1:i2]),
            'ocr': ' '.join(right[j1:j2]),
            'context': ' '.join(left[max(0, i1 - context):i1]) + ' [...] ' + ' '.join(left[i2:i2 + context]),
        })
    return found, len(left)


def check(witness_path, ocr_path, first_line, last_line, first=None, last=None):
    with open(witness_path, encoding='utf-8') as handle:
        witness = json.load(handle)
    found, compared = disagreements(transcription_text(witness, first, last),
                                    ocr_text(ocr_path, first_line, last_line))
    return {'witness': witness['witness'], 'ocr': ocr_path, 'ocr_lines': [first_line, last_line],
            'sections': [first, last] if first is not None else None,
            'transcription_tokens': compared, 'disagreements': found}


if __name__ == '__main__':
    if len(sys.argv) not in (5, 7):
        sys.exit('usage: ocr_crosscheck.py WITNESS.json OCR.txt FIRST_LINE LAST_LINE [FIRST_SECTION LAST_SECTION]')
    span = [int(sys.argv[5]), int(sys.argv[6])] if len(sys.argv) == 7 else [None, None]
    report = check(sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), *span)
    json.dump(report, sys.stdout, ensure_ascii=False, indent=2)
    print()
