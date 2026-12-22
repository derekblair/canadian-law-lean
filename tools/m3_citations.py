#!/usr/bin/env python3
"""Citation grammar and resolver for the pinned Criminal Code (English and French).

`parse(text, spans, language)` finds citation expressions purely syntactically:
numbered designations ("subsections 7(2), (2.1) to (2.21) and (3)",
"aux alinéas 77c), d) ou g)"), Parts and Forms of the Code, definitions named
in a citation ("paragraph (a) of the definition terrorist activity in
subsection 83.01(1)"), provisions of other instruments ("subsection 2(1) of the
Immigration and Refugee Protection Act"), named statutes (the source's
XRefExternal markup) and the enclosing units ("this Act", "le présent
article").

`CodeIndex.resolve(citation, context)` maps every designator to an address in
the whole-Code census of the same language (section label + unit path), so a
reference to a later Part is checked against the same pinned consolidation
that later tranches build from. Nothing is guessed: a designator that does not
match the census is returned as unresolved, and anaphora ("of the definition
of that term", "de la définition de ce terme") is resolved only through the
reviewed table `ANAPHORA`, each entry checked against the exact text.

Deliberately not recorded: generic legislation ("any other Act", "une autre
loi fédérale") and anaphoric mentions without a designator ("that subsection",
"ces articles"), whose antecedent citation is itself recorded.
"""
from dataclasses import dataclass, field
import re

ACT = 'CriminalCode'
LEVELS = ('section', 'subsection', 'paragraph', 'subparagraph', 'clause', 'subclause')

HEADS = {
    'en': {'section': 'section', 'sections': 'section', 'subsection': 'subsection',
           'subsections': 'subsection', 'paragraph': 'paragraph', 'paragraphs': 'paragraph',
           'subparagraph': 'subparagraph', 'subparagraphs': 'subparagraph', 'clause': 'clause',
           'clauses': 'clause', 'subclause': 'subclause', 'subclauses': 'subclause',
           'Part': 'part', 'Parts': 'part', 'Form': 'form', 'Forms': 'form',
           'Article': 'article', 'Articles': 'article', 'article': 'article', 'articles': 'article'},
    'fr': {'article': 'section', 'articles': 'section', 'paragraphe': 'subsection',
           'paragraphes': 'subsection', 'alinéa': 'paragraph', 'alinéas': 'paragraph',
           'sous-alinéa': 'subparagraph', 'sous-alinéas': 'subparagraph', 'division': 'clause',
           'divisions': 'clause', 'subdivision': 'subclause', 'subdivisions': 'subclause',
           'partie': 'part', 'parties': 'part', 'formule': 'form', 'formules': 'form'},
}
SELF = {
    'en': {'Act': 'act', 'section': 'section', 'subsection': 'subsection', 'paragraph': 'paragraph',
           'subparagraph': 'subparagraph', 'Part': 'part', 'definition': 'definition'},
    'fr': {'loi': 'act', 'article': 'section', 'paragraphe': 'subsection', 'alinéa': 'paragraph',
           'sous-alinéa': 'subparagraph', 'partie': 'part', 'définition': 'definition'},
}

NUM = r'\d+(?:\.\d+)*'
COMPONENT = {
    'en': r'\([0-9a-z]+(?:\.\d+)?\)',
    # French paragraphs print as "a)"; subsections and subparagraphs keep "(…)".
    # A French paragraph letter normally follows the subsection directly ("184(2)c)"); the
    # consolidation also prints it after a space ("184(2) c)"), which is accepted here.
    'fr': r'(?:\([0-9a-z]+(?:\.\d+)?\)|(?<![A-Za-zÀ-ÿ’\'])\s?[a-z](?:\.\d+)?\))',
}
SEPARATOR = {
    'en': r'(?:,\s+(?:(?:and|or)\s+)?|\s+(?:and|or|to)\s+)',
    'fr': r'(?:,\s+(?:(?:et|ou)\s+)?|\s+(?:et|ou|à)\s+)',
}
# A parenthetical gloss after a designator, as historical lists print one ("section 144 (rape),
# 145 (attempt to commit rape)"; "paragraphes 85(1) (usage d'une arme à feu ...)"). A gloss is
# never a designator ("(a)", "(2.01)", "(iv)"), and a parenthetical that names a citation (a head
# word inside) is not a gloss: nothing that holds a designator or a citation is ever skipped.
ROMAN = r'm{0,4}(?:cm|cd|d?c{0,3})(?:xc|xl|l?x{0,3})(?:ix|iv|v?i{0,3})'
DESIGNATOR_FORM = r'\d+(?:\.\d+)?|[a-zA-Z](?:\.\d+)?|' + ROMAN
NO_HEAD = {'en': r'(?![^()]*\b(?:section|sections|subsection|subsections|paragraph|paragraphs|Part|Act)\b)',
           'fr': r'(?![^()]*\b(?:article|articles|paragraphe|paragraphes|alinéa|alinéas|partie|loi)\b)'}
GLOSS = {language: r' \((?!(?:' + DESIGNATOR_FORM + r')\))' + NO_HEAD[language] + r'[^()]*\)'
         for language in ('en', 'fr')}
GLOSS_RE = {language: re.compile(pattern) for language, pattern in GLOSS.items()}
# A citation joined to the next by a bare list connector ("or", "and", a comma) shares the
# instrument the next one names ("... 245 (common assault) or subsection 246(1) (assault with
# intent) of the Criminal Code, chapter C-34 of the Revised Statutes of Canada, 1970").
CONNECTOR = {'en': re.compile(r'^\s*(?:\([^()]*\))?\s*(?:,|or|and)\s+(?:to\s+)?$'),
             'fr': re.compile(r'^\s*(?:\([^()]*\))?\s*(?:,|ou|et)\s+(?:(?:à|a|au|aux|des|de|du)\s+)?$')}
# A citation of a former version of an Act by its chapter in the Revised Statutes of Canada.
FORMER_VERSION = {'en': re.compile(r', chapter ([A-Z]-\d+) of the Revised Statutes of Canada, (\d{4})'),
                  'fr': re.compile(r', chapitre ([A-Z]-\d+) des Statuts revisés du Canada de (\d{4})')}
# A unit that introduces the provisions of one instrument, which its sub-units then list
# ("any of the following provisions of the Competition Act, namely,"). A numbered citation in a
# sub-unit that names no instrument of its own cites that instrument.
CONTAINER = {'en': re.compile(r'^(?:any|either) of the following provisions of (?:the )?(.+?),? namely,$'),
             'fr': re.compile(r'^l’une des dispositions suivantes de (?:(?:la |l’|le |les |du |des |de la |de l’))?(.+?) :$')}
THIS_ACT = {'en': 'this Act', 'fr': 'la présente loi'}
RANGE = {'en': re.compile(r'\bto\b'), 'fr': re.compile(r'\bà\b')}
PART = r'(?:[IVXL]+(?:\.\d+)?|\d+)'
# A citation may open a sentence ("Subsection (1) does not apply", "Le paragraphe…").
for _language, _heads in HEADS.items():
    for _head, _level in list(_heads.items()):
        _heads.setdefault(_head[0].upper() + _head[1:], _level)

FORM = r'\d+(?:\.\d+)?'


def designator(language):
    c = COMPONENT[language]
    extra = '|premier' if language == 'fr' else ''
    return rf'(?:{NUM}(?:{c})*|(?:{c})+{extra})'


def head_pattern(language):
    heads = sorted(HEADS[language], key=len, reverse=True)
    sep, d = rf'(?:{GLOSS[language]})?{SEPARATOR[language]}', designator(language)
    alternatives = []
    for head in heads:
        level = HEADS[language][head]
        unit = PART if level == 'part' else FORM if level == 'form' else d
        alternatives.append(rf'(?P<h{len(alternatives)}>{re.escape(head)})\s+'
                            rf'(?P<l{len(alternatives)}>{unit}(?:{sep}{unit})*)')
    return re.compile(r'(?<![\w-])(?:' + '|'.join(alternatives) + r')(?![\w(])'), heads


PATTERNS = {language: head_pattern(language) for language in HEADS}
SELF_PATTERN = {
    'en': re.compile(r'\b[Tt]his (Act|section|subsection|paragraph|subparagraph|Part|definition)\b'
                     r'|\b[Tt]his(?= or any other Act)'),
    'fr': re.compile(r'\bprésente? (loi|article|paragraphe|alinéa|sous-alinéa|partie|définition)\b'),
}
DEFINITION_LEAD = {'en': re.compile(r'(?:of )?the definition '),
                   'fr': re.compile(r'(?:de )?la définition (?:de |d’)')}
DEFINITION_ANAPHOR = {'en': 'of that term', 'fr': 'ce terme'}
LOCATION = {
    'en': re.compile(rf' in (section|subsection) ({NUM}(?:{COMPONENT["en"]})*|(?:{COMPONENT["en"]})+)'),
    'fr': re.compile(rf',? (?:à l’|au |aux )(article|paragraphe|alinéa) ({NUM}(?:{COMPONENT["fr"]})*|(?:{COMPONENT["fr"]})+)'),
}
EXTERNAL_OF = {'en': re.compile(r' of (?:the )?'), 'fr': re.compile(r' (?:de la |de l’|du |des |de )')}
EXTERNAL_ANAPHOR = {'en': re.compile(r' of that Act\b'), 'fr': re.compile(r' de cette loi\b')}
TREATY = {'en': re.compile(r' of the (Convention|Agreement)\b'),
          'fr': re.compile(r' de (la [Cc]onvention|l’Accord)\b')}

# Reviewed anaphora naming another instrument's article without "of the …":
# (language, node key, quoted citation) -> the instrument it belongs to.
TREATY_ANAPHORA = {
    ('fr', 'CriminalCode/7/2.02', 'article premier'): 'Convention',   # "dont l’article premier"
    ('fr', 'CriminalCode/7/2.34/def/partner-state', 'article 25'): 'Accord',   # "son article 25"
}

# Reviewed anaphora naming another instrument's provision without "of the …":
# (language, node key, numbered citation) -> the anaphoric tail that follows it.
# The tail is checked against the exact text; the instrument is the one named
# earlier in the same provision (the edge stays anaphoric, as English "of that
# Act" does).
INSTRUMENT_ANAPHORA = {
    # "… le paragraphe 15(2) de cette dernière": the Export and Import Permits
    # Act, named earlier in 117.13(1); English writes "subsection 15(2) of
    # that Act".
    ('fr', 'CriminalCode/117.13/1', 'paragraphe 15(2)'): ' de cette dernière',
}

# Reviewed irregular designators: (language, node key, quoted citation) -> the designator the
# citation prints irregularly. "In paragraph 4(c)" (English 207(4.01)) names paragraph (4)(c) of
# its section; the French writes "À l’alinéa (4)c)". Quote and offsets stay the source's.
IRREGULAR = {
    ('en', 'CriminalCode/207/4.01', 'paragraph 4(c)'): '(4)(c)',
}
USED_IRREGULAR = set()

# Reviewed anaphora: (language, node key, quoted anaphor) -> the term it names.
ANAPHORA = {
    ('en', 'CriminalCode/25.1/3.1', 'of that term'): 'competent authority',
    ('fr', 'CriminalCode/2/def/justice-system-participant/b/vi', 'ce terme'): 'agent de la paix',
    # "… alleged to be illicit material described in any of paragraphs (a) to (d) of the
    # definition of that term in subsection (8)": the term named just before; the French
    # writes "de la définition de matériel illicite au paragraphe (8)".
    ('en', 'CriminalCode/164/1/b', 'of that term'): 'illicit material',
}


USED_ANAPHORA = set()


def unused_anaphora(keys=None):
    """Reviewed table entries that no parsed text needed (a stale review).

    With `keys`, only entries for those node keys are considered: a run that
    parses one tranche cannot vouch for another tranche's entries.
    """
    entries = set(ANAPHORA) | set(TREATY_ANAPHORA) | set(INSTRUMENT_ANAPHORA) | set(IRREGULAR)
    if keys is not None:
        entries = {e for e in entries if e[1] in keys}
    return sorted(entries - USED_ANAPHORA - USED_IRREGULAR)


@dataclass
class Item:
    text: str
    start: int
    end: int
    range_end: bool = False


@dataclass
class Citation:
    start: int
    end: int
    quote: str
    level: str                      # section … subclause, part, form, article, definition, self, statute
    items: list = field(default_factory=list)
    definition: dict = None         # {'term', 'anaphor', 'location': Item|None, 'location_level'}
    external: str = None            # title of the other instrument, or '' when anaphoric
    self_level: str = None


# Why a designator resolves to no unit. The references data records one of these, word for word.
NO_UNITS = 'unit of a section the consolidation prints as repealed, without units'
NOT_IN_CENSUS = 'designator not in the census'


def components(text, language):
    """Split a designator into (section number or None, [components])."""
    if text == 'premier':
        return '1', []
    m = re.match(NUM, text)
    section = m.group() if m else None
    rest = text[m.end():] if m else text
    parts = re.findall(r'\(([0-9a-z]+(?:\.\d+)?)\)|([a-z](?:\.\d+)?)\)', rest)
    return section, [a or b for a, b in parts]


def spans_at(spans, offset, tags):
    return [s for s in spans if s['start'] == offset and s['tag'] in tags]


def former_version(title):
    """Whether an instrument title names a former version of an Act by its chapter."""
    return bool(title) and (', chapter ' in title or ', chapitre ' in title)


def instrument_title(text, spans, language, start):
    """(instrument title, end) for the XRefExternal span that starts at `start`, with a former
    version's chapter appended when the text cites one (", chapter C-34 of the Revised Statutes
    of Canada, 1970"). None when no span starts there."""
    hit = spans_at(spans, start, {'XRefExternal'})
    if not hit:
        return None
    former = FORMER_VERSION[language].match(text, hit[0]['end'])
    if former:
        chapter = ('chapter ' if language == 'en' else 'chapitre ') + former.group(1) + (
            ' of the Revised Statutes of Canada, ' if language == 'en'
            else ' des Statuts revisés du Canada de ') + former.group(2)
        return f'{hit[0]["text"]}, {chapter}', former.end()
    return hit[0]['text'], hit[0]['end']


def container_instrument(node):
    """The instrument whose provisions a unit introduces and its sub-units list, or None.

    "any of the following provisions of the Competition Act, namely," names the instrument of
    every numbered citation in the subparagraphs that follow; "... of this Act, namely,"
    names the Code itself, which the resolver reaches without help. The title must be the
    unit's own marked statute (XRefExternal); nothing is taken from an unmarked phrase."""
    m = CONTAINER[node['language']].match(node['text'])
    if not m or m.group(1) == THIS_ACT[node['language']]:
        return None
    marked = [s for s in node['spans'] if s['tag'] == 'XRefExternal' and s['text'] == m.group(1)]
    return m.group(1) if marked else None


def parse(text, spans, language, key, container=None):
    """Return the citations in one node's text, in order, without overlaps.

    `container` is the instrument the node's enclosing unit introduces (see
    `container_instrument`): a numbered citation that names no instrument cites it."""
    pattern, heads = PATTERNS[language]
    citations, taken = [], []
    used = USED_ANAPHORA

    def free(start, end):
        return all(end <= a or start >= b for a, b in taken)

    def external_tail(offset):
        """(instrument title or '' when anaphoric, end) for "of the X Act" and the like."""
        start = offset
        gloss = GLOSS_RE[language].match(text, offset)
        if gloss:
            offset = gloss.end()
        rest = text[offset:]
        m = TREATY[language].match(rest)
        if m:
            return m.group(1), offset + m.end()
        m = EXTERNAL_ANAPHOR[language].match(rest)
        if m:
            return '', offset + m.end()
        m = EXTERNAL_OF[language].match(rest)
        if m:
            title = instrument_title(text, spans, language, offset + m.end())
            if title:
                return title
        return None, start

    def qualifiers(citation):
        """Extend a numbered citation with its definition and/or external-instrument qualifier."""
        lead = re.match(r' ' + DEFINITION_LEAD[language].pattern, text[citation.end:])
        body = definition_body(citation.end + lead.end()) if lead else None
        if body:
            citation.definition, citation.end = body
        citation.external, citation.end = external_tail(citation.end)

    def definition_body(offset):
        record = {'term': None, 'anaphor': None, 'location': None, 'location_level': None}
        # English writes "the definition of that term"; French "la définition de ce terme".
        anaphor = DEFINITION_ANAPHOR[language]
        if text.startswith(anaphor, offset):
            record['anaphor'], end = anaphor, offset + len(anaphor)
        else:
            # English also writes "the definition of terrorist activity": the
            # "of" introduces the term name, it is not part of the lead.
            if language == 'en' and text.startswith('of ', offset):
                offset += 3
            hit = spans_at(spans, offset, {'DefinitionRef', 'DefinedTermEn', 'DefinedTermFr'})
            if hit:
                record['term'], end = hit[0]['text'], hit[0]['end']
                # "la définition de biens ou propriété": one definition, two marked names
                while True:
                    joint = re.match(r' (?:or|ou|and|et) ', text[end:])
                    more = joint and spans_at(spans, end + joint.end(),
                                              {'DefinitionRef', 'DefinedTermEn', 'DefinedTermFr'})
                    if not more:
                        break
                    record.setdefault('alternates', []).append(more[0]['text'])
                    end = more[0]['end']
            else:
                loc = LOCATION[language].search(text, offset, offset + 160)
                if not loc:
                    return None
                record['term'], end = text[offset:loc.start()], loc.start()
        loc = LOCATION[language].match(text, end)
        if loc:
            record['location'] = Item(loc.group(2), loc.start(2), loc.end(2))
            record['location_level'] = HEADS[language][loc.group(1)]
            end = loc.end()
        return record, end

    # 1. numbered citations (with their qualifiers)
    for m in pattern.finditer(text):
        if not free(m.start(), m.end()):
            continue                      # inside an earlier citation's qualifier
        index = next(i for i in range(len(heads)) if m.group(f'h{i}'))
        head, listing = m.group(f'h{index}'), m.group(f'l{index}')
        level = HEADS[language][head]
        list_start = m.start(f'l{index}')
        # glosses are blanked (same length, so offsets hold): never a designator, never a range marker
        listing = GLOSS_RE[language].sub(lambda g: ' ' * len(g.group()), listing)
        items, previous_end = [], None
        for d in re.finditer(PART if level == 'part' else FORM if level == 'form' else designator(language), listing):
            item = Item(d.group(), list_start + d.start(), list_start + d.end())
            if previous_end is not None and RANGE[language].search(listing[previous_end:d.start()]):
                item.range_end = True
            items.append(item)
            previous_end = d.end()
        citation = Citation(m.start(), m.end(), '', level, items)
        instrument = TREATY_ANAPHORA.get((language, key, m.group()))
        tail = INSTRUMENT_ANAPHORA.get((language, key, m.group()))
        if instrument is not None:
            citation.level, citation.external = 'article', instrument
            used.add((language, key, m.group()))
        elif tail is not None:
            if not text.startswith(tail, citation.end):
                raise ValueError(f'Reviewed instrument anaphor {tail!r} not after {m.group()!r} in {key}')
            citation.external, citation.end = '', citation.end + len(tail)
            used.add((language, key, m.group()))
        else:
            qualifiers(citation)
        reviewed = IRREGULAR.get((language, key, m.group()))
        if reviewed is not None:
            # the reviewed designator replaces the printed one; quote and offsets stay the source's
            citation.items = [Item(reviewed, list_start, m.end())]
            USED_IRREGULAR.add((language, key, m.group()))
        if level == 'section' and citation.external is not None and language == 'fr' and \
                citation.external.lower() in ('la convention', 'l’accord'):
            citation.level = 'article'
        citation.quote = text[citation.start:citation.end]
        citations.append(citation)
        taken.append((citation.start, citation.end))

    # 1b. A citation in a unit that introduces one instrument's provisions, and that names no
    #     instrument of its own, cites that instrument. A citation joined to the next by a bare
    #     connector cites the former version of an Act that the next one names by its chapter.
    for n, citation in enumerate(citations):
        if citation.level not in LEVELS or citation.external is not None:
            continue
        following = citations[n + 1] if n + 1 < len(citations) else None
        if container:
            citation.external = container
        elif following is not None and following.level in LEVELS and former_version(following.external) and \
                CONNECTOR[language].match(text[citation.end:following.start]):
            citation.external = following.external
        elif following is not None and following.definition and not citation.definition and \
                CONNECTOR[language].match(text[citation.end:following.start]):
            # "paragraph (a) or subparagraph (b)(ii) or (iii) of the definition common gaming house in
            # subsection (1)": the definition named at the end locates every member of the list
            citation.definition = following.definition

    # 2. definitions named without a designator ("the definition peace officer in section 2")
    for m in DEFINITION_LEAD[language].finditer(text):
        if not free(m.start(), m.end()):
            continue
        body = definition_body(m.end())
        if body:
            record, end = body
            external, end = external_tail(end)
            # A numbered citation lying wholly inside is this definition's location ("in section 2").
            inside = [c for c in citations if m.start() <= c.start and c.end <= end]
            for c in inside:
                citations.remove(c)
                taken.remove((c.start, c.end))
            if not free(m.start(), end):
                raise ValueError(f'Definition citation overlaps another citation in {key}: {text[m.start():end]!r}')
            citation = Citation(m.start(), end, text[m.start():end], 'definition', definition=record,
                                external=external)
            citations.append(citation)
            taken.append((citation.start, citation.end))

    # 3. the enclosing units
    for m in SELF_PATTERN[language].finditer(text):
        if free(m.start(), m.end()):
            word = m.group(1) or 'Act'
            citations.append(Citation(m.start(), m.end(), m.group(), 'self',
                                      self_level=SELF[language][word]))
            taken.append((m.start(), m.end()))

    # 4. named statutes not already consumed as a qualifier
    for span in spans:
        if span['tag'] == 'XRefExternal' and free(span['start'], span['end']):
            citations.append(Citation(span['start'], span['end'], span['text'], 'statute',
                                      external=span['text']))
            taken.append((span['start'], span['end']))

    for citation in citations:
        if citation.definition and citation.definition['anaphor'] and citation.external is None:
            anaphor = citation.definition['anaphor']
            term = ANAPHORA.get((language, key, anaphor))
            if term is None:
                raise ValueError(f'Unreviewed definition anaphor {anaphor!r} in {language} {key}')
            used.add((language, key, anaphor))
            citation.definition['term'] = term
    citations.sort(key=lambda c: c.start)
    for a, b in zip(citations, citations[1:]):
        assert a.end <= b.start, ('overlapping citations', key, a.quote, b.quote)
    return citations


# --- resolution against the census -------------------------------------------

def parent_path(path):
    parts = path.split('/')[:-1]
    if parts and parts[-1] == 'def':
        parts = parts[:-1]
    return '/'.join(parts)


def ancestors(path):
    while path:
        yield path
        path = parent_path(path)


class CodeIndex:
    """The whole-Code census of one language as an address space.

    `built` is the last built tranche: a target in tranches 1..built is
    `internal` (a node exists for it), a target in a later tranche `forward`.
    """

    def __init__(self, census_language, plan, language, built=1):
        self.language, self.built = language, built
        self.tranche = {d: t['number'] for t in plan['tranches'] for d in t['divisions']}
        self.divisions = {d['division']: d for d in census_language['divisions']}
        self.sections = [s['label'] for s in census_language['sections']]
        self.order = {label: i for i, label in enumerate(self.sections)}
        self.units, self.children = {}, {}
        self.number = {}
        for s in census_language['sections']:
            label = s['label']
            self.units[label] = {'kind': 'section', 'status': s['status'], 'section': label,
                                 'division': s['division'], 'terms': s.get('terms', []),
                                 'equivalents': s.get('equivalents', [])}
            for number in re.split(r'[+-]', label):
                self.number.setdefault(number, label)
            for u in s['units']:
                self.units[u['path']] = {'kind': u['kind'], 'status': u['status'], 'section': label,
                                         'division': s['division'], 'terms': u.get('terms', []),
                                         'equivalents': u.get('equivalents', [])}
                self.children.setdefault(parent_path(u['path']), []).append(u['path'])
        self.forms = {}
        for schedule in census_language['schedules']:
            m = re.fullmatch(r'(?:FORM|FORMULE) (\d+(?:\.\d+)?)', schedule['label'])
            if m and schedule['role'] == 'form':
                self.forms[m.group(1)] = schedule['status']

    # targets ---------------------------------------------------------------
    def target(self, kind, address, label, status, division):
        tranche = self.tranche[division]
        if kind == 'act':
            key = f'{ACT}/act'
        elif kind == 'part':
            key = f'{ACT}/part/{address}'
        elif kind == 'form':
            key = f'{ACT}/form/{address}'
        else:
            key = f'{ACT}/{address}'
        return {'scope': 'internal' if tranche <= self.built else 'forward', 'kind': kind, 'address': address,
                'key': key, 'label': label, 'status': status, 'division': division, 'tranche': tranche}

    def unit_target(self, path):
        u = self.units[path]
        return self.target(u['kind'], path, path, u['status'], u['division'])

    @staticmethod
    def unresolved(reason, text):
        return {'scope': 'unresolved', 'kind': '', 'address': '', 'key': '', 'label': text,
                'status': '', 'division': '', 'tranche': 0, 'reason': reason}

    @staticmethod
    def external(title, text):
        return {'scope': 'external', 'kind': 'instrument', 'address': '', 'key': '', 'label': text,
                'status': '', 'division': '', 'tranche': 0, 'instrument': title}

    # designators -------------------------------------------------------------
    def absolute(self, section, parts, level):
        label = self.number.get(section)
        if label is None:
            return None
        path = '/'.join([label] + parts)
        unit = self.units.get(path)
        return path if unit and unit['kind'] == level else None

    def relative(self, parts, level, bases):
        for base in bases:
            path = '/'.join([base] + parts) if base else '/'.join(parts)
            unit = self.units.get(path)
            if unit and unit['kind'] == level:
                return path
        return None

    def expand(self, first, last, level):
        if level == 'section':
            a, b = self.order[first], self.order[last]
            return self.sections[a:b + 1] if a <= b else None
        parent = parent_path(first)
        if parent != parent_path(last):
            return None
        siblings = self.children[parent]
        a, b = siblings.index(first), siblings.index(last)
        return siblings[a:b + 1] if a <= b else None

    def definition_container(self, record, context):
        """The census path of the definition a citation names."""
        location, level = record['location'], record['location_level']
        if location is not None:
            section, parts = components(location.text, self.language)
            if section is None:
                where = self.relative(parts, level, ancestors(context))
            elif parts:
                where = self.absolute(section, parts, level)
            else:
                where = self.number.get(section)
        else:
            where = context.split('/')[0]          # the enclosing section's own definitions
        if where is None:
            return None, 'definition location not in the census'
        names = [record['term']] + record.get('alternates', [])

        def defines(path):
            unit = self.units.get(path)
            return unit is not None and all(name in unit.get('terms', []) for name in names)

        for path in self.children.get(where, []):
            unit = self.units[path]
            if unit['kind'] == 'definition' and all(name in unit['terms'] for name in names):
                return path, ''
        # In-text definitions ("In this section, essential infrastructure means
        # …"): the located unit itself defines the term, a child of it does, or
        # the location lies inside one ("à l’alinéa (2)i)").
        if defines(where):
            return where, ''
        for path in self.children.get(where, []):
            if self.units[path]['kind'] != 'definition' and defines(path):
                return path, ''
        for path in ancestors(where):
            if defines(path):
                return path, ''
        term = ' / '.join(names)
        return None, f'no definition of {term!r} at {where}'

    def resolve(self, citation, context):
        """Targets of one citation made from the census unit path `context`."""
        if citation.level == 'self':
            return [self.self_target(citation.self_level, context)]
        if citation.level == 'statute':
            return [self.external(citation.external, citation.quote)]
        if citation.external is not None:
            return [self.external(citation.external, citation.quote)]
        if citation.level == 'article':
            return [self.unresolved('treaty article without an instrument', citation.quote)]
        if citation.level == 'part':
            out = []
            for item in citation.items:
                division = self.divisions.get(item.text)
                out.append(self.target('part', item.text, f'Part {item.text}', division['status'], item.text)
                           if division else self.unresolved('Part not in the census', item.text))
            return out
        if citation.level == 'form':
            return [self.target('form', item.text, f'Form {item.text}', self.forms[item.text], 'XXVIII')
                    if item.text in self.forms else self.unresolved('Form not in the census', item.text)
                    for item in citation.items]
        container = None
        if citation.definition:
            container, reason = self.definition_container(citation.definition, context)
            if container is None:
                return [self.unresolved(reason, citation.quote)]
            if not citation.items:
                return [self.unit_target(container)]
        paths, previous = [], None
        for item in citation.items:
            section, parts = components(item.text, self.language)
            if section is not None:
                path = self.absolute(section, parts, citation.level) if parts or citation.level != 'section' \
                    else self.number.get(section)
            elif container is not None:
                # A range end may abbreviate the first designator's parent
                # ("subparagraphs (a)(i) to (ix) of the definition …").
                bases = [container]
                if previous is not None:
                    bases.append('/'.join(previous.split('/')[:-len(parts)]))
                path = self.relative(parts, citation.level, bases)
            elif previous is not None:
                base = '/'.join(previous.split('/')[:-len(parts)])
                path = self.relative(parts, citation.level, [base])
            else:
                path = self.relative(parts, citation.level, ancestors(context))
            if path is None:
                paths.append(('unresolved', item.text))
                previous = None
                continue
            if item.range_end and previous is not None:
                members = self.expand(previous, path, citation.level)
                if members is None:
                    paths.append(('unresolved', f'range {previous} to {path}'))
                else:
                    paths.extend(('path', p) for p in members[1:])
            else:
                paths.append(('path', path))
            previous = path
        out = []
        for kind, p in paths:
            if kind == 'path':
                out.append(self.unit_target(p))
                continue
            section, parts = components(p, self.language)
            row = self.units.get(section) if section and parts else None
            if row and row['status'] == 'repealed' and not self.children.get(section):
                # e.g. subsection 212(1): the consolidation prints section 212 as repealed, without its units
                out.append(self.unresolved(NO_UNITS, p))
            else:
                out.append(self.unresolved(NOT_IN_CENSUS, p))
        return out

    def self_target(self, level, context):
        section = context.split('/')[0]
        division = self.units[section]['division']
        if level == 'act':
            return self.target('act', '', 'this Act', 'inForce', division)
        if level == 'part':
            return self.target('part', division, f'Part {division}', self.divisions[division]['status'], division)
        for path in ancestors(context):           # continued text is not a census unit
            unit = self.units.get(path, {})
            # "this definition" also reaches an in-text definition's own unit
            # ("La présente définition exclut …", 83(2)).
            if unit.get('kind') == level or (level == 'definition' and unit.get('terms')):
                return self.unit_target(path)
        return self.unresolved(f'no enclosing {level}', context)
