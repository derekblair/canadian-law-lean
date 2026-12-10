#!/usr/bin/env python3
"""Token-level collation of two readings of one text.

The functions here are witness-agnostic: callers supply plain strings and get
back aligned differences, each classified as ``case``, ``punctuation``,
``hyphenation`` or ``wording``. Curly quotation marks are folded to their
straight forms, so the curly and straight forms of one mark compare equal; a
change between single and double quotation marks is still reported, as
punctuation.
"""
from difflib import SequenceMatcher
import re

FOLD = str.maketrans({'‘': "'", '’': "'", '“': '"', '”': '"'})
TOKEN = re.compile(r"[A-Za-z0-9]+(?:[-'][A-Za-z0-9]+)*|—|[^\sA-Za-z0-9]")
CLASSES = ('case', 'punctuation', 'hyphenation', 'wording')


def tokens(text):
    """Words (keeping internal hyphens and apostrophes) and single punctuation marks."""
    return TOKEN.findall(text.translate(FOLD))


def _is_punctuation(segment):
    return all(not any(ch.isalnum() for ch in token) for token in segment)


def classify(left, right):
    """Classify one aligned difference between two token segments.

    The class is the most significant kind of change present, in the order
    wording > hyphenation > case > punctuation: different letters are wording;
    the same letters split or joined differently are hyphenation; the same words
    in different case are case; otherwise only punctuation differs.
    """
    words_left = [t for t in left if not _is_punctuation([t])]
    words_right = [t for t in right if not _is_punctuation([t])]

    def letters(words):
        return ''.join(words).replace('-', '').lower()

    if letters(words_left) != letters(words_right):
        return 'wording'
    if [w.lower() for w in words_left] != [w.lower() for w in words_right]:
        return 'hyphenation'
    if words_left != words_right:
        return 'case'
    return 'punctuation'


def differences(left_text, right_text, context=4):
    """Aligned differences between two readings, with surrounding context."""
    left, right = tokens(left_text), tokens(right_text)
    matcher = SequenceMatcher(None, left, right, autojunk=False)
    found = []
    for op, i1, i2, j1, j2 in matcher.get_opcodes():
        if op == 'equal':
            continue
        found.append({
            'class': classify(left[i1:i2], right[j1:j2]),
            'left': ' '.join(left[i1:i2]),
            'right': ' '.join(right[j1:j2]),
            'context': ' '.join(left[max(0, i1 - context):i1]) + ' [...] ' + ' '.join(left[i2:i2 + context]),
        })
    return found
