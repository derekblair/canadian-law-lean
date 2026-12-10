"""Shared, offline readers for the pinned Justice Laws Criminal Code XML.

Every M3 tool reads the same pinned bytes through these helpers, so node text,
label normalization and inline-markup offsets are defined exactly once.
Offsets are Python code-point offsets into the normalized local text (the
string stored on the node and hashed); the Lean audit re-checks them.
"""
from pathlib import Path
import re
import unicodedata
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = 'sources/m3/criminal-code'
XML = {'en': f'{SOURCE_DIR}/C-46-eng.xml', 'fr': f'{SOURCE_DIR}/C-46-fra.xml'}
HTML = {'en': f'{SOURCE_DIR}/C-46-eng-fulltext.html', 'fr': f'{SOURCE_DIR}/C-46-fra-textecomplet.html'}
LIMS = '{http://justice.gc.ca/lims}'
ACT = 'CriminalCode'

# Inline elements whose text belongs to the provision; their spans are kept.
INLINE_SPANS = {'DefinedTermEn', 'DefinedTermFr', 'DefinitionRef', 'XRefExternal',
                'XRefInternal', 'Repealed', 'Language', 'Emphasis'}
# Editorial apparatus: never part of provision text.
EDITORIAL = {'FootnoteRef', 'Footnote', 'HistoricalNote'}
# Structural children: rendered as their own nodes, never as parent text.
STRUCTURAL = {'Subsection', 'Paragraph', 'Subparagraph', 'Clause', 'Subclause',
              'Definition', 'ContinuedSectionSubsection', 'ContinuedParagraph',
              'ContinuedSubparagraph', 'ContinuedClause', 'ContinuedDefinition',
              'Label', 'MarginalNote'}
KINDS = {'Section': 'section', 'Subsection': 'subsection', 'Paragraph': 'paragraph',
         'Subparagraph': 'subparagraph', 'Clause': 'clause', 'Subclause': 'subclause',
         'Definition': 'definition'}
CONTINUED = {'ContinuedSectionSubsection', 'ContinuedParagraph', 'ContinuedSubparagraph',
             'ContinuedClause', 'ContinuedDefinition'}


def load(language):
    return ET.parse(ROOT / XML[language]).getroot()


def lims(element, name):
    return element.get(LIMS + name)


def norm(text):
    return re.sub(r'\s+', ' ', text).strip()


def render(element):
    """Return (normalized text, spans) for one Text-like element.

    Spans are dicts {tag, start, end, text, attrs} in normalized coordinates.
    Editorial footnote references are excluded from the text.
    """
    raw, spans = [], []

    def walk(node):
        if node.tag in EDITORIAL:
            return
        start = sum(map(len, raw))
        if node.text:
            raw.append(node.text)
        for child in node:
            walk(child)
            if child.tail:
                raw.append(child.tail)
        if node is not element and node.tag in INLINE_SPANS:
            attrs = {k.replace(LIMS, 'lims:'): v for k, v in node.attrib.items()
                     if not k.startswith(LIMS)}
            spans.append({'tag': node.tag, 'raw_start': start,
                          'raw_end': sum(map(len, raw)), 'attrs': attrs})

    walk(element)
    text = ''.join(raw)
    # Map raw offsets to normalized offsets: whitespace runs collapse to one space.
    mapping, out, pending_space = [], [], False
    for char in text:
        if char.isspace():
            pending_space = bool(out)
            mapping.append(len(out) + (1 if pending_space else 0))
            continue
        if pending_space:
            out.append(' ')
            pending_space = False
        mapping.append(len(out))
        out.append(char)
    mapping.append(len(out))
    normalized = ''.join(out)
    result = []
    for span in spans:
        start = min(mapping[span['raw_start']], len(normalized))
        end = min(mapping[span['raw_end']], len(normalized))
        quote = normalized[start:end]
        # Trim whitespace captured at the span boundary.
        while quote[:1] == ' ':
            start, quote = start + 1, quote[1:]
        while quote[-1:] == ' ':
            end, quote = end - 1, quote[:-1]
        result.append({'tag': span['tag'], 'start': start, 'end': end,
                       'text': quote, 'attrs': span['attrs']})
    result.sort(key=lambda s: (s['start'], -s['end']))
    assert normalized == norm(text)
    for span in result:
        assert normalized[span['start']:span['end']] == span['text']
    return normalized, result


def own_text(element):
    """The element's own Text child (not descendants' text), rendered."""
    text = element.find('Text')
    return render(text) if text is not None else ('', [])


def marginal(element):
    note = element.find('MarginalNote')
    return render(note)[0] if note is not None else ''


def label_component(label):
    """Normalize a printed label to one language-neutral key component.

    '(1)' -> '1', '(a)'/'a)' -> 'a', '(3.2) to (3.6)'/'(3.2) à (3.6)' -> '3.2-3.6',
    '(g) and (h)'/'g) et h)' -> 'g+h'. Unrecognized shapes are rejected.
    """
    value = norm(label)
    parts = re.split(r'\s+(to|à|and|et)\s+', value)
    tokens, joins = parts[::2], parts[1::2]
    clean = []
    for token in tokens:
        token = token.strip()
        m = re.fullmatch(r'\(?([0-9]+(?:\.[0-9]+)*|[a-zA-Z]+(?:\.[0-9]+)*)\)', token) or \
            re.fullmatch(r'([0-9]+(?:\.[0-9]+)*)', token)
        if not m:
            raise ValueError(f'Unrecognized label: {label!r}')
        clean.append(m.group(1))
    if not joins:
        return clean[0]
    if len(joins) != 1:
        raise ValueError(f'Unsupported compound label: {label!r}')
    return clean[0] + ('-' if joins[0] in ('to', 'à') else '+') + clean[1]


def slug(term):
    value = unicodedata.normalize('NFKD', term)
    value = ''.join(c for c in value if not unicodedata.combining(c))
    value = value.replace('’', '').replace("'", '').lower()
    value = re.sub(r'[^a-z0-9]+', '-', value).strip('-')
    if not value:
        raise ValueError(f'Empty slug for {term!r}')
    return value


DIVISION_TITLES = {
    'Short Title': 'ShortTitle', 'Titre abrégé': 'ShortTitle',
    'Interpretation': 'Interpretation', 'Définitions et interprétation': 'Interpretation',
    'Part I': 'I', 'Partie I': 'I',
}


def division_of(heading):
    """Language-neutral identifier of a level-1 heading."""
    label = norm(heading.findtext('Label') or '')
    if label:
        m = re.fullmatch(r'(?:PART|PARTIE)\s+([IVXL]+(?:\.[0-9]+)?)', label)
        if not m:
            raise ValueError(f'Unexpected level-1 label {label!r}')
        return m.group(1)
    title = norm(''.join(heading.find('TitleText').itertext()))
    if title not in DIVISION_TITLES:
        raise ValueError(f'Unexpected unlabelled level-1 heading {title!r}')
    return DIVISION_TITLES[title]


def heading_title(heading):
    title = heading.find('TitleText')
    return render(title)[0] if title is not None else ''


def body_items(root):
    """Yield (division, heading_or_section) for the Body in document order."""
    division = None
    for item in root.find('Body'):
        if item.tag == 'Heading' and item.get('level') == '1':
            division = division_of(item)
        yield division, item


SUPPLEMENTS = {'1er suppl.': '1st Supp.', '2e suppl.': '2nd Supp.', '3e suppl.': '3rd Supp.',
               '4e suppl.': '4th Supp.', '5e suppl.': '5th Supp.'}


def citation_key(citation):
    """Language-neutral form of an amendment or repeal citation.

    '[Abrogée, L.R. (1985), ch. 27 (1er suppl.), art. 2]' and
    '[Repealed, R.S., 1985, c. 27 (1st Supp.), s. 2]' both give
    'R.S., 1985, c. 27 (1st Supp.), s. 2'. Only citation vocabulary is mapped;
    numbers are never altered, so differing numbers stay different.
    """
    value = norm(citation).strip('[]')
    value = re.sub(r'^(?:Repealed|Abrogée?s?|Abrogés?)\s*,\s*', '', value)
    value = value.replace('L.R. (1985)', 'R.S., 1985').replace('S.R.', 'R.S.')
    for french, english in SUPPLEMENTS.items():
        value = value.replace(french, english)
    value = re.sub(r'\bch\.\s*', 'c. ', value)
    value = re.sub(r'\bc\.\s*', 'c. ', value)
    value = re.sub(r'\b(?:art|ss|s)\.\s*', 's. ', value)
    value = re.sub(r'\s+(?:et|and)\s+', ', ', value)
    value = value.replace('(préambule)', '(Preamble)').replace('TR/', 'SI/').replace('DORS/', 'SOR/')
    return norm(value)


REPEALED_BEFORE_FORCE = re.compile(r'\[(?:Repealed before coming into force|Abrogée?s? avant d’entrer en vigueur), [^\]]+\]')
NO_SECTION = re.compile(r'\[(?:No sections?|Pas d’articles?) [^\]]+\]')


def marker_status(text, spans):
    """Classify a unit's local text by the consolidation's own editorial markers.

    Returns (status, marker, basis). A `Repealed` element spanning the whole text,
    or an untagged "[Repealed before coming into force, ...]" marker, gives
    `repealed`; an editorial "[No sections ...]" gives `placeholder` (no enacted
    unit exists under the label); anything else is `inForce` (unmarked). The
    classifier never infers spent or inoperative status.
    """
    if text and any(s['tag'] == 'Repealed' and s['start'] == 0 and s['end'] == len(text) for s in spans):
        return 'repealed', text, 'Repealed element'
    if REPEALED_BEFORE_FORCE.fullmatch(text):
        return 'repealed', text, 'untagged repealed-before-commencement marker'
    if NO_SECTION.fullmatch(text):
        return 'placeholder', text, 'editorial no-section placeholder'
    return 'inForce', '', ''
