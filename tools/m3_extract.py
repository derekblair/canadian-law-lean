#!/usr/bin/env python3
"""Extract the whole-Code census and the tranche-1 provision nodes, offline.

Inputs are only the pinned Justice Laws XML files (English and French).
Outputs:
  data/m3/census.json  every Body division, section and labelled unit of the
                       whole Code in both languages, with status and provenance,
                       plus the schedules/forms and the not-in-force apparatus
  data/m3/nodes.json   tranche-1 nodes (Short Title, Interpretation, Part I)
  data/m3/tranche<n>/nodes.json
                       the nodes of each later built tranche (m3_tranches.BUILT)

Nodes use the shared Provision shape (Act-qualified key, path, kind, part,
marginal note, status, normalized local text, SHA-256, source, parent) plus
provenance: amendment history, lims identifiers and dates, pending
not-in-force amendments and inline-markup spans used by later M3 tools.

Status is the consolidation's own marking (m3_xml.marker_status): a repeal
marker gives `repealed`; an editorial "[No sections ...]" gives `placeholder`
(census only); unmarked text is `inForce`. No spent, inoperative or
validity judgment is inferred.

Definition keys are language-neutral: the slug of the English term. French
definitions name their English equivalent; a French repealed marker without
one is paired only with an English repealed marker of the same section and an
identical repeal citation, otherwise it keeps an `fr-` key and is reported as
a one-language node.
"""
from collections import Counter, defaultdict
import hashlib
import json
import re

from m3_tranches import BUILT, data_dir, divisions as tranche_divisions
from m3_xml import (ACT, CONTINUED, KINDS, ROOT, XML, body_items, citation_key, heading_title,
                    label_component, lims, load, marginal, marker_status, norm, own_text, render,
                    slug)

OUT = ROOT / 'data' / 'm3'
LANGUAGES = ('en', 'fr')
IGNORED = {'Label', 'MarginalNote', 'Text', 'HistoricalNote', 'Footnote'}
# Unlabelled text blocks embedded in a unit (statutory forms of words, quoted provisions, notes).
EMBEDDED = {'Oath': 'oath', 'Provision': 'provision', 'Note': 'note'}
OWN_TERM = {'en': 'DefinedTermEn', 'fr': 'DefinedTermFr'}
OTHER_TERM = {'en': 'DefinedTermFr', 'fr': 'DefinedTermEn'}

# In-text definitions: a unit that is not a Definition element but defines a
# term in its own text ("In this section, essential infrastructure means …").
# The source marks the definiendum with its own defined-term markup; a lead-in
# citing another definition ("the definition of …") is not a definition site.
REFERENCE_LEAD = {'en': re.compile(r'definition (?:of )?$'), 'fr': re.compile(r'définition (?:de |d’)$')}
DEFINING = {'en': re.compile(r'\b(?:means|includes?|has the same meanings?|have the same meanings?)\b'),
            'fr': re.compile(r'(?:s’entend|s’entendent|désigne|désignent|comprend|vise|se dit)\b')}
# French also puts the defining words before the term ("on entend par infraction désignée … :").
# English has no such form: (?!) matches nothing.
DEFINING_BEFORE = {'en': re.compile(r'(?!)'), 'fr': re.compile(r'\bon entend par $')}
# A definition that adopts another's meaning may carry the source's reference markup instead
# ("In this section, computer data has the same meaning as in subsection 342.1(2)"): a DefinitionRef
# that the adopting words follow directly is the term defined, not a citation of a definition.
ADOPTING = {'en': re.compile(r' (?:has|have) the same meanings? as '),
            'fr': re.compile(r' s’entend(?:ent)? au sens ')}


def in_text_terms(text, spans, language):
    """The spans of a non-Definition unit that mark a term it defines (not one it cites)."""
    own = [s for s in spans if s['tag'] == OWN_TERM[language]
           and not REFERENCE_LEAD[language].search(text[:s['start']])]
    if own and (DEFINING[language].search(text, own[0]['end'])
                or DEFINING_BEFORE[language].search(text[:own[0]['start']])):
        return own
    return [s for s in spans if s['tag'] == 'DefinitionRef' and ADOPTING[language].match(text, s['end'])
            and not REFERENCE_LEAD[language].search(text[:s['start']])]


# --- definitions -----------------------------------------------------------

def leading_terms(text, spans, tag):
    """Defined expressions at the head of a definition's own text."""
    terms, position = [], 0
    for span in sorted(spans, key=lambda s: s['start']):
        if span['tag'] != tag:
            continue
        gap = text[position:span['start']]
        if (terms and not re.fullmatch(r'\s*(?:,|,?\s*(?:and|or|et|ou))\s*', gap)) or (not terms and gap.strip()):
            break
        terms.append(span['text'])
        position = span['end']
    return terms


def definition_record(element, language):
    """Terms, other-language equivalents and repeal state of one Definition.

    Returns None for a Definition element with no leading defined term (an
    encoding anomaly: its children belong to the enclosing unit).
    """
    text, spans = own_text(element)
    terms = leading_terms(text, spans, OWN_TERM[language])
    if not terms:
        return None
    equivalents = [norm(''.join(node.itertext())) for node in element.iter(OTHER_TERM[language])]
    repeal = next((s for s in spans if s['tag'] == 'Repealed'), None)
    repealed = False
    if repeal is not None and repeal['end'] == len(text):
        head = text[:repeal['start']]
        for term in terms:
            head = head.replace(term, '', 1)
        repealed = not re.sub(r'[\s,]|\b(?:and|et|or|ou)\b', '', head)
    return {'terms': terms, 'equivalents': equivalents, 'repealed': repealed,
            'repeal_marker': repeal['text'] if repeal and repealed else ''}


def definition_keys(roots):
    """Language-neutral (key, pairing basis) for every Definition in both Bodies."""
    assigned, unpaired = {}, defaultdict(list)
    repealed_en = defaultdict(lambda: defaultdict(list))
    for language in LANGUAGES:
        for _division, item in body_items(roots[language]):
            if item.tag != 'Section':
                continue
            section = label_component(item.findtext('Label'))
            for element in item.iter('Definition'):
                record = definition_record(element, language)
                if record is None:
                    continue
                english = record['terms'] if language == 'en' else record['equivalents']
                if english:
                    key = slug(english[0])
                    assigned[id(element)] = (key, 'English term' if language == 'en'
                                             else 'English equivalent named in the French definition')
                    if language == 'en' and record['repealed']:
                        repealed_en[section][citation_key(record['repeal_marker'])].append(key)
                else:
                    unpaired[section].append((element, record))
    for section, items in unpaired.items():
        citations = Counter(citation_key(r['repeal_marker']) for _, r in items if r['repealed'])
        for element, record in items:
            citation = citation_key(record['repeal_marker'])
            candidates = repealed_en[section].get(citation, []) if record['repealed'] else []
            if len(candidates) == 1 and citations[citation] == 1:
                assigned[id(element)] = (candidates[0], f'identical repeal citation {citation}')
            else:
                assigned[id(element)] = ('fr-' + slug(record['terms'][0]),
                                         'no English counterpart in the consolidation')
    return assigned


# --- structural walk shared by census and nodes ----------------------------

def units(element, path, keys):
    """Yield (child, kind, path, parent_path) for structural descendants in document order.

    Definition elements without a defined term are reported with kind
    'transparent' and their children are attributed to the enclosing unit.
    Continued text after sub-units is 'continued', 'continued2', ...; embedded
    unlabelled blocks are 'unnumbered' units named 'oath', 'oath2', ...
    A printed label repeated among siblings keeps its first occurrence's
    component; later occurrences get '#2', '#3', ... (see `duplicate_label`).
    """
    continued, embedded, seen = 0, Counter(), Counter()

    def distinct(components):
        seen[tuple(components)] += 1
        n = seen[tuple(components)]
        return components if n == 1 else components[:-1] + [f'{components[-1]}#{n}']

    for child in element:
        if child.tag == 'Definition' and id(child) not in keys:
            yield child, 'transparent', path, path
            yield from units(child, path, keys)
        elif child.tag == 'Definition':
            child_path = path + distinct(['def', keys[id(child)][0]])
            yield child, 'definition', child_path, path
            yield from units(child, child_path, keys)
        elif child.tag in KINDS:
            child_path = path + distinct([label_component(child.findtext('Label'))])
            yield child, KINDS[child.tag], child_path, path
            yield from units(child, child_path, keys)
        elif child.tag in CONTINUED:
            continued += 1
            yield child, 'continued', path + ['continued' if continued == 1 else f'continued{continued}'], path
        elif child.tag in EMBEDDED:
            embedded[child.tag] += 1
            name = EMBEDDED[child.tag] + ('' if embedded[child.tag] == 1 else str(embedded[child.tag]))
            yield child, 'unnumbered', path + [name], path
        elif child.tag not in IGNORED:
            raise ValueError(f'Unexpected element {child.tag} under {"/".join(path)}')


def unit_text(element, kind):
    if kind == 'continued':
        return render(element.find('Text'))
    if kind == 'unnumbered':
        return render(element)
    return own_text(element)


def unit_status(element, kind, language, text, spans):
    if kind == 'definition':
        record = definition_record(element, language)
        return ('repealed', record['repeal_marker'], 'Repealed element') if record['repealed'] else ('inForce', '', '')
    return marker_status(text, spans)


def provenance(element):
    out = {'lims_id': lims(element, 'id'), 'inforce_start_date': lims(element, 'inforce-start-date')}
    for attribute, field in (('enacted-date', 'enacted_date'), ('lastAmendedDate', 'last_amended_date')):
        if lims(element, attribute):
            out[field] = lims(element, attribute)
    note = element.find('MarginalNote/HistoricalNote')
    if note is not None:
        out['marginal_note_history'] = norm(''.join(note.itertext()))
    return out


def history(section):
    note = section.find('HistoricalNote')
    return [] if note is None else [norm(''.join(i.itertext())) for i in note.findall('HistoricalNoteSubItem')]


# --- not-in-force amendments (provenance only) -----------------------------

# Amending-instruction grammar for the consolidation's not-in-force schedule.
# Each pattern names the Code unit an instruction operates on; EN and FR must agree.
_SEC = r'(?P<section>\d+(?:\.\d+)*)'
_PART = r'(?P<part>[IVXL]+(?:\.\d+)?)'
INSTRUCTIONS = {
    'en': [
        ('section', re.compile(r'^(?:The definition .+? in |Paragraph \(\w+(?:\.\d+)?\) of the definition .+? in )?'
                               r'(?:[Ss]ubsection|[Ss]ection|[Pp]aragraph|[Ss]ubparagraph)s? ' + _SEC +
                               r'(?:\([^)]*\))*(?: and \([^)]*\))? of the (?:Act|Criminal Code) (?:is|are) '
                               r'(?P<action>amended|replaced|repealed)\b')),
        ('division', re.compile(r'^Part ' + _PART + r' of the Act is (?P<action>replaced)\b')),
        ('insertion', re.compile(r'^The Act is amended by (?P<action>adding) the following after section ' + _SEC + ':')),
        ('form', re.compile(r'^The Act is (?P<action>amended) by replacing .+ in section \d+ of Form (?P<form>\d+) of Part ' + _PART)),
    ],
    'fr': [
        ('section', re.compile(r'^(?:L’alinéa \w+\) de la définition de .+?, (?:à l’article|au paragraphe) |'
                               r'La définition de .+?, à l’article |(?:Le |L’|Les )(?:paragraphe|article|alinéa|sous-alinéa)s? )'
                               + _SEC + r'\S*(?: et \S+)? (?:de la même loi|du Code criminel),? (?:est|sont) '
                               r'(?P<action>modifiée?s?|remplacée?s?|abrogée?s?)\b')),
        ('division', re.compile(r'^La partie ' + _PART + r' de la même loi est (?P<action>remplacée)\b')),
        ('insertion', re.compile(r'^La même loi est modifiée par (?P<action>adjonction), après l’article ' + _SEC + ', de ce qui suit')),
        ('form', re.compile(r'^À l’article \d+ de la formule (?P<form>\d+) de la partie ' + _PART + r' de la même loi .+ est (?P<action>remplacé)')),
    ],
}
ACTIONS = {'amended': 'amend', 'modifié': 'amend', 'modifiée': 'amend', 'modifiés': 'amend',
           'replaced': 'replace', 'remplacé': 'replace', 'remplacée': 'replace', 'remplacés': 'replace',
           'remplacées': 'replace', 'repealed': 'repeal', 'abrogé': 'repeal', 'abrogée': 'repeal',
           'adding': 'insert after', 'adjonction': 'insert after'}


def instruction_target(language, instruction):
    """The Code unit an amending instruction operates on, or None for coordinating/transitional text."""
    for kind, pattern in INSTRUCTIONS[language]:
        m = pattern.match(instruction)
        if m:
            target = {'kind': kind, 'action': ACTIONS[m.group('action')]}
            for field in ('section', 'part', 'form'):
                if field in pattern.groupindex:
                    target[field] = m.group(field)
            if kind == 'form':
                target['action'] = 'amend'
            return target
    return None


def pending_amendments(root, language):
    """Items of the consolidation's not-in-force schedule, each with its parsed target.

    Items whose instruction matches no amending pattern are coordinating or
    transitional provisions of the amending Act and are attached to no unit.
    """
    schedule = next(s for s in root.findall('Schedule') if s.get('id') == 'NifProvs')
    items = []
    for item in schedule.iter('RelatedOrNotInForce'):
        citation = norm(''.join(item.find('Heading').itertext())).lstrip('— ').strip()
        section = item.find('Section')
        text = norm(' '.join(render(t)[0] for t in section.iter('Text')))
        first = re.split(r'(?<=[:.])\s', text, maxsplit=1)[0]
        items.append({'citation': citation, 'instruction': first,
                      'target': instruction_target(language, first), 'text': text})
    return items


def pending_by_section(items):
    by_section = defaultdict(list)
    for item in items:
        if item['target'] and item['target'].get('section'):
            by_section[item['target']['section']].append(item)
    return by_section


# --- census -----------------------------------------------------------------

def schedule_record(schedule):
    """Schedule, form or editorial apparatus; repealed only when its sole content is a repeal marker."""
    heading = schedule.find('ScheduleFormHeading')
    part = lambda tag: norm(render(heading.find(tag))[0]) if heading is not None and heading.find(tag) is not None else ''
    label, title = part('Label'), part('TitleText')
    content = [c for c in schedule if c.tag not in ('ScheduleFormHeading', 'HistoricalNote')]
    repealed = len(content) == 1 and content[0].tag == 'Repealed'
    if schedule.get('id') in ('RelatedProvs', 'NifProvs'):
        role = 'editorial apparatus (not enacted Code text)'
    else:
        role = 'form' if re.match(r'(?:FORM|FORMULE) ', label) else 'schedule'
    return {'label': label, 'title': title, 'originating_reference': part('OriginatingRef'),
            'id': schedule.get('id') or '', 'role': role, 'status': 'repealed' if repealed else 'inForce',
            'marker': norm(''.join(content[0].itertext())) if repealed else '',
            'lims_id': lims(schedule, 'id')}


def census(root, language, keys, pending):
    divisions, sections, anomalies = [], [], []
    by_section = pending_by_section(pending)
    for division, item in body_items(root):
        if item.tag == 'Heading':
            if item.get('level') == '1':
                title, spans = render(item.find('TitleText'))
                divisions.append({'division': division, 'label': norm(item.findtext('Label') or ''),
                                  'title': title, 'status': marker_status(title, spans)[0]})
            continue
        label = label_component(item.findtext('Label'))
        text, spans = own_text(item)
        status, marker, marker_basis = marker_status(text, spans)
        rows = []
        for element, kind, path, _parent in units(item, [label], keys):
            if kind == 'transparent':
                anomalies.append({'section': label, 'unit': '/'.join(path),
                                  'issue': 'Definition element without a leading defined term; '
                                           'its children are inventoried under the enclosing unit'})
                continue
            if kind in ('continued', 'unnumbered'):
                continue  # unlabelled text blocks belong to the enclosing unit's count
            if '#' in path[-1]:
                anomalies.append({'section': label, 'unit': '/'.join(path),
                                  'issue': f'Printed label {norm(element.findtext("Label") or "")!r} repeats '
                                           'an earlier sibling label; occurrence suffix added to the path'})
            utext, uspans = unit_text(element, kind)
            row = {'path': '/'.join(path), 'kind': kind,
                   'status': unit_status(element, kind, language, utext, uspans)[0]}
            if kind == 'definition':
                record = definition_record(element, language)
                row.update(terms=record['terms'], equivalents=record['equivalents'])
            else:
                terms = in_text_terms(utext, uspans, language)
                if terms:
                    row.update(terms=[s['text'] for s in terms],
                               equivalents=[s['text'] for s in uspans if s['tag'] == OTHER_TERM[language]])
            rows.append(row)
        paths = [r['path'] for r in rows]
        assert len(paths) == len(set(paths)), ('duplicate unit path', language, label)
        sections.append({
            'label': label, 'printed_label': norm(item.findtext('Label')), 'division': division,
            'status': status, 'marker': marker, 'marker_basis': marker_basis, 'marginal': marginal(item), 'units': rows,
            'historical_notes': history(item),
            'pending_amendments': [p['citation'] for p in by_section.get(label, [])],
            **provenance(item),
        })
        # A section may define terms in its own text, without a subsection
        # ("In this section, device means …", 82.2).
        section_terms = in_text_terms(text, spans, language)
        if section_terms:
            sections[-1].update(terms=[s['text'] for s in section_terms],
                                equivalents=[s['text'] for s in spans if s['tag'] == OTHER_TERM[language]])
    labels = [s['label'] for s in sections]
    assert len(labels) == len(set(labels)), ('duplicate section label', language)
    schedules = [schedule_record(schedule) for schedule in root.findall('Schedule')]
    return {'divisions': divisions, 'sections': sections, 'schedules': schedules,
            'anomalies': anomalies, 'pending_amendments': pending}


# --- tranche nodes ------------------------------------------------------------

class Builder:
    """Accumulates Provision-shaped nodes for one language, rejecting duplicate keys."""

    def __init__(self, language, pit):
        self.language, self.pit = language, pit
        self.nodes, self.keys = [], set()

    def basis(self, status, marker, how):
        if status == 'repealed':
            return f'Consolidation repeal marker {marker} ({how}); text retained as a marked node'
        if status != 'inForce':
            raise ValueError(f'Status {status} is not representable as a tranche node')
        return (f'Unmarked in the Justice Laws consolidation (point-in-time {self.pit}); '
                'no independent validity or operability adjudication')

    def add(self, path, kind, text, spans, parent, part, marginal_note='', status=('inForce', '', ''), **extra):
        key = ACT + '/' + '/'.join(path)
        if key in self.keys:
            raise ValueError(f'Duplicate key {key} ({self.language})')
        self.keys.add(key)
        node = {'key': key, 'act': ACT, 'language': self.language, 'path': list(path), 'kind': kind,
                'part': part, 'marginal': marginal_note, 'status': status[0], 'text': text,
                'sha256': hashlib.sha256(text.encode()).hexdigest(), 'source': XML[self.language],
                'parent': parent, 'territorialQualification': '',
                'statusBasis': self.basis(*status), 'spans': spans}
        node.update(extra)
        self.nodes.append(node)
        return node


def tranche_nodes(root, language, keys, pending, divisions, anomalies, act_level):
    """Provision-shaped nodes of the given divisions in one language, in document order.

    `act_level` adds the Act's own nodes (short title, long title): they belong
    to the first tranche, and later tranches' Part nodes name the Act node as
    their parent. An encoding anomaly is accepted only if the census recorded it
    for this language, section and unit, and is handled as the census handles
    it: a Definition element without a leading defined term contributes no node
    (it must have no text of its own) and its children attach to the enclosing
    unit; a printed label repeated among siblings keeps the census's occurrence
    suffix (`e#2`). Any other anomaly is an error.
    """
    builder = Builder(language, lims(root, 'pit-date'))
    if act_level:
        identification = root.find('Identification')
        short, long_title = render(identification.find('ShortTitle')), render(identification.find('LongTitle'))
        builder.add(['act'], 'act', *short, None, '', **provenance(root))
        builder.add(['longTitle'], 'unnumbered', *long_title, ACT + '/act', '')
    items = [(d, i) for d, i in body_items(root) if d in divisions]
    division_key = None
    by_section = pending_by_section(pending)
    for index, (division, item) in enumerate(items):
        if item.tag == 'Heading':
            level = item.get('level')
            first = label_component(next(i for _, i in items[index:] if i.tag == 'Section').findtext('Label'))
            title, spans = render(item.find('TitleText'))
            if level == '1':
                path = ['part', division] if division not in ('ShortTitle', 'Interpretation') else ['heading', '1', first]
                node = builder.add(path, path[0], title, spans, ACT + '/act', division,
                                   status=marker_status(title, spans), **provenance(item))
                division_key = node['key']
            else:
                builder.add(['heading', level, first], 'heading', title, spans, division_key, division,
                            status=marker_status(title, spans), **provenance(item))
            continue
        label = label_component(item.findtext('Label'))
        text, spans = own_text(item)
        section = builder.add([label], 'section', text, spans, division_key, division, marginal(item),
                              marker_status(text, spans), printed_label=norm(item.findtext('Label')),
                              historical_notes=history(item),
                              pending_amendments=[{k: p[k] for k in ('citation', 'instruction', 'target', 'text')}
                                                  for p in by_section.get(label, [])],
                              **provenance(item))
        parents = {label: section['key']}
        for element, kind, path, parent_path in units(item, [label], keys):
            if kind == 'transparent' or '#' in path[-1]:
                if (label, '/'.join(path)) not in anomalies:
                    raise ValueError(f'Encoding anomaly in tranche section {label}: {kind} {path}')
                if kind == 'transparent':
                    if element.find('Text') is not None:
                        raise ValueError(f'Transparent definition with text of its own: {label} {path}')
                    continue
            utext, uspans = unit_text(element, kind)
            extra = provenance(element)
            if kind == 'definition':
                record = definition_record(element, language)
                extra.update(defined_terms=record['terms'], equivalent_terms=record['equivalents'],
                             definition_pairing=keys[id(element)][1])
            labelled = kind not in ('continued', 'unnumbered')
            if labelled:
                extra['printed_label'] = norm(element.findtext('Label') or '')
            node = builder.add(path, kind, utext, uspans, parents['/'.join(parent_path)], division,
                               marginal(element) if labelled else '',
                               unit_status(element, kind, language, utext, uspans), **extra)
            parents['/'.join(path)] = node['key']
    return builder.nodes


def source_metadata(root):
    meta = {k: lims(root, k) for k in ('pit-date', 'lastAmendedDate', 'current-date')}
    date = root.find('Identification/BillHistory/Stages/Date')
    meta['consolidation_stage_date'] = '-'.join(date.findtext(p).zfill(2) for p in ('YYYY', 'MM', 'DD'))
    return meta


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    roots = {language: load(language) for language in LANGUAGES}
    metadata = {language: source_metadata(roots[language]) for language in LANGUAGES}
    if metadata['en'] != metadata['fr']:
        raise SystemExit(f'Language versions differ in consolidation metadata: {metadata}')
    keys = definition_keys(roots)
    pending = {language: pending_amendments(roots[language], language) for language in LANGUAGES}
    targets = [[p['target'] for p in pending[language]] for language in LANGUAGES]
    if targets[0] != targets[1]:
        raise SystemExit('English and French not-in-force instructions parse to different targets')
    data = {'source_metadata': metadata['en'],
            'languages': {l: census(roots[l], l, keys, pending[l]) for l in LANGUAGES}}
    (OUT / 'census.json').write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n')

    for language in LANGUAGES:
        sections = data['languages'][language]['sections']
        print(language, 'census sections', len(sections), Counter(s['status'] for s in sections),
              'units', sum(len(s['units']) for s in sections))

    # Each built tranche extends the joined catalogue: parents resolve in it, keys stay distinct.
    present = set()
    anomalies = {l: {(a['section'], a['unit']) for a in data['languages'][l]['anomalies']} for l in LANGUAGES}
    for number in BUILT:
        nodes = [n for l in LANGUAGES for n in tranche_nodes(roots[l], l, keys, pending[l],
                                                              tranche_divisions(number), anomalies[l],
                                                              act_level=number == 1)]
        before = len(present)
        present |= {(n['language'], n['key']) for n in nodes}
        assert len(present) == before + len(nodes), f'tranche {number} repeats a coordinate'
        for n in nodes:
            assert n['parent'] is None or (n['language'], n['parent']) in present, (n['key'], n['parent'])
            assert n['key'] == ACT + '/' + '/'.join(n['path'])
        folder = data_dir(number)
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'nodes.json').write_text(json.dumps(nodes, ensure_ascii=False, indent=1) + '\n')
        print(f'tranche-{number} nodes', Counter(n['language'] for n in nodes))
        print(sorted(Counter((n['language'], n['kind'], n['status']) for n in nodes).items()))


if __name__ == '__main__':
    main()
