#!/usr/bin/env python3
"""Close schedule row 2, the Manitoba Act, 1870, as a DERIVED consolidation.

M2c reviewed the bilingual RSC 1985 base text and recorded a disposition for
every coordinate, but kept the row pending on one link: the pre-repeal wording
of RSC 1927 c. 124 ss. 19-20, the last statutory successors of s. 32. M2e
established that wording (data/m2e/continuity.json). This generator refuses to
run unless that verdict is recorded. It then applies the M2e editorial
decisions (data/m2e/manitoba-decisions.json) to the M2c research ledger and
writes data/m2e/manitoba.json, the row-2 replacement package registered for
stage m2e in tools/scheduled_packages.py.

No text is typed here. Every node text comes from a reviewed witness: the M2c
base transcription, the M1 CA1982 schedule nodes, or the M2e 1877
transcriptions. The decisions file supplies only words read from the RSC 1985
title block (the Act heading, and the 1870 long title kept as history) and the
repeal markers.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
ACT = 'ManitobaAct1870'
LANGUAGES = ('en', 'fr')
DECISIONS = 'data/m2e/manitoba-decisions.json'
OUTPUT = ROOT / 'data/m2e/manitoba.json'
# The M2c ledger's statuses other than pending were final; M2e keeps them.
M2C_FINAL = {'spent': 'spent', 'repealed': 'repealed', 'title_replaced': 'inForce'}
MARGIN_ROW = re.compile(r'^\| (\d+) \| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \|$')
LOCATION = re.compile(r'^(preamble|\d+)(?:\((\d+)\))?(?:, (.+))?$')
QUOTED = {'en': re.compile(r'“(.+)”$'), 'fr': re.compile(r'«\s*(.+?)\s*»$')}


def load(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


def file_path(locator):
    """A witness page locator may carry a #page= fragment; the pinned file is before it."""
    path = locator.split('#', 1)[0]
    assert (ROOT / path).is_file(), path
    return path


def require_continuity():
    continuity = load('data/m2e/continuity.json')
    verdict = continuity['verdict']
    assert verdict['established'] is True and verdict['sections_1927'] == ['19', '20'], \
        'RSC 1927 c. 124 ss. 19-20 continuity is not established; Manitoba stays pending.'
    return continuity


def check_ledger(decisions, ledger, base):
    """Every M2c coordinate is decided, and no final M2c status is changed."""
    coordinates = [entry['coordinate'] for entry in ledger]
    assert sorted(coordinates) == sorted(decisions['provisions']), 'Decisions must cover exactly the M2c coordinates.'
    for entry in ledger:
        if entry['legal_status'] != 'pending':
            decided = decisions['provisions'][entry['coordinate']]['status']
            assert decided == M2C_FINAL[entry['legal_status']], ('M2c status changed', entry['coordinate'], decided)
    for language in LANGUAGES:
        for key, witness in base[language].items():
            assert witness['sha256'] == sha256(witness['text'].encode()).hexdigest(), ('M2c base drift', language, key)


def marginal_notes(decisions, review):
    """Marginal notes by (language, node path) from the M2c census table, in print order."""
    attachments = decisions['marginal_note_attachments']
    notes = {}
    for line in (ROOT / review).read_text(encoding='utf-8').splitlines():
        row = MARGIN_ROW.match(line)
        if not row:
            continue
        _, location, english, french = row.groups()
        where = LOCATION.match(location)
        assert where, ('Unreadable marginal-note location', location)
        section, clause, _ = where.groups()
        path = attachments.get(location) or (f'{section}/{clause}' if clause else section)
        for language, note in (('en', english), ('fr', french)):
            notes.setdefault((language, path), []).append(note)
    return {key: decisions['marginal_note_join'].join(values) for key, values in notes.items()}


def split(text, spec):
    """Lead-in and labelled clauses. Each label must occur exactly once, in order."""
    starts = []
    for label in spec['labels']:
        pattern = (r'(?:(?<=\s)|(?<=—))' + label + r'\. ') if spec['style'] == 'numbered' else (r'\(' + label + r'\) ')
        found = list(re.finditer(pattern, text))
        assert len(found) == 1, ('Clause label not unique', label, len(found), text[:60])
        starts.append(found[0])
    assert [m.start() for m in starts] == sorted(m.start() for m in starts), ('Clause labels out of order', text[:60])
    ends = [m.start() for m in starts[1:]] + [len(text)]
    clauses = [(label, text[m.end():end].strip()) for label, m, end in zip(spec['labels'], starts, ends)]
    return text[:starts[0].start()].strip(), clauses


def boundary_text(base_text, decisions, language):
    """1870 s. 1 up to its repealed description, then the 1877 substituted description."""
    spec = decisions['boundary_substitution']
    cut = spec['repealed_portion_starts'][language]
    assert base_text.count(cut) == 1, ('Repealed portion not located once', language)
    witness = load(spec['witnesses'][language])
    [section] = witness['sections']
    marker = witness['substitution_marker']
    assert section['text'].count(marker) == 1, ('Substitution marker not located once', language)
    kept = base_text[:base_text.index(cut)]
    return kept + section['text'][section['text'].index(marker):], witness, section


def node(language, path, text, kind, decision, *, parent=('act',), source, pages, marginal='', **extra):
    text = re.sub(r'\s+', ' ', text).strip()
    return dict(key=ACT + '/' + '/'.join(path), act=ACT, language=language, path=list(path), kind=kind,
                part='', marginal=marginal, status=decision['status'], text=text,
                sha256=sha256(text.encode()).hexdigest(), source=source,
                parent=ACT + '/' + '/'.join(parent) if parent else None,
                territorialQualification=decision['territorial_qualification'], statusBasis=decision['basis'],
                source_pages=list(pages), anchor='', citations=[], endnotes=[], **extra)


def resolve(decisions):
    """Per-coordinate status, basis, territory and evidence, with inherited bases filled in."""
    resolved = {}
    for coordinate, decision in decisions['provisions'].items():
        basis = decision.get('basis')
        if 'basis_from' in decision:
            basis = decisions['provisions'][decision['basis_from']]['basis']
        if coordinate == 'title':
            basis = decisions['long_title']['basis']
        evidence = [file_path(path) for path in decision.get('evidence', [])]
        resolved[coordinate] = dict(status=decision['status'], basis=basis or decisions['default_basis'],
                                    territorial_qualification=decision.get('territorial_qualification',
                                                                           decisions['territorial_qualification']),
                                    evidence=evidence, repeal_effective_date=decision.get('repeal_effective_date'))
    return resolved


def language_nodes(language, decisions, resolved, base, notes, m1):
    witnesses = base[language]
    act_decision = dict(status='inForce', basis=decisions['default_basis'],
                        territorial_qualification=decisions['territorial_qualification'])
    base_pdf = witnesses['1']['source']
    rows = [node(language, ['act'], decisions['root']['text'][language], 'act', act_decision, parent=None,
                 source=base_pdf, pages=decisions['root']['source_pages'])]

    def extras(coordinate):
        found = resolved[coordinate]
        return {**({'status_evidence': found['evidence']} if found['evidence'] else {}),
                **({'repeal_effective_date': found['repeal_effective_date']} if found['repeal_effective_date'] else {})}

    title = decisions['long_title']
    m1_title = m1[title['from_m1'], language]
    rows.append(node(language, ['longTitle'], QUOTED[language].search(m1_title['text'])[1], 'longTitle',
                     resolved['title'], source=m1_title['source'], pages=[],
                     historical_text=title['historical_text'][language], historical_source=base_pdf,
                     historical_source_pages=title['historical_source_pages'],
                     substitution_effective_date=title['substitution_effective_date'], **extras('title')))
    for coordinate in ['preamble'] + [str(n) for n in range(1, 37)]:
        witness = witnesses[coordinate]
        decision = resolved[coordinate]
        kind = 'preamble' if coordinate == 'preamble' else 'section'
        marginal = notes.get((language, coordinate), '')
        if coordinate in decisions['repeal_nodes']:
            spec = decisions['repeal_nodes'][coordinate]
            if 'from_m1' in spec:
                repeal = m1[spec['from_m1'], language]
                text, source, pages = repeal['text'], repeal['source'], []
            else:
                text, source, pages = spec['text'][language], spec['source'][language], spec['source_pages'][language]
            rows.append(node(language, [coordinate], text, kind, decision, source=source, pages=pages,
                             marginal=marginal, historical_text=witness['text'], historical_source=witness['source'],
                             historical_source_pages=witness['source_pages'], **extras(coordinate)))
            continue
        if coordinate == decisions['boundary_substitution']['coordinate']:
            text, amendment, section = boundary_text(witness['text'], decisions, language)
            first_page = section['pages'][0]
            rows.append(node(language, [coordinate], text, kind, decision,
                             source=file_path(amendment['pages'][first_page]),
                             pages=[int(page) for page in section['pages']], marginal=marginal,
                             base_source=witness['source'], base_source_pages=witness['source_pages'],
                             amendment_witness=decisions['boundary_substitution']['witnesses'][language],
                             substitution_determination=decisions['boundary_substitution']['determination'],
                             historical_text=witness['text'], historical_source=witness['source'],
                             historical_source_pages=witness['source_pages'], **extras(coordinate)))
            continue
        text, clauses = witness['text'], []
        if coordinate in decisions['subdivisions']:
            spec = decisions['subdivisions'][coordinate]
            text, clauses = split(text, spec)
        rows.append(node(language, [coordinate], text, kind, decision, source=witness['source'],
                         pages=witness['source_pages'], marginal=marginal, **extras(coordinate)))
        for label, clause in clauses:
            child = f'{coordinate}/{label}'
            rows.append(node(language, [coordinate, label], clause, decisions['subdivisions'][coordinate]['kind'],
                             resolved[child], parent=(coordinate,), source=witness['source'],
                             pages=witness['source_pages'], marginal=notes.get((language, child), ''), **extras(child)))
    return rows


def attach_references(rows, references):
    """Reviewed reference rules and exclusions go on the node they were written for."""
    by_node = {(row['language'], '/'.join(row['path'])): row for row in rows}
    for coordinate, languages in references.items():
        for language, decision in languages.items():
            row = by_node[language, coordinate]
            for field, entries in (('reference_rules', decision.get('rules', [])),
                                   ('reference_exclusions', decision.get('exclusions', []))):
                for entry in entries:
                    assert re.search(entry['pattern'], row['text'], re.I), ('Reference decision matches nothing', coordinate, language, entry['pattern'])
                if entries:
                    row[field] = entries


def check_nodes(rows, notes, ledger):
    keys = [(row['key'], row['language']) for row in rows]
    assert len(set(keys)) == len(keys), 'Duplicate Manitoba node'
    present = {row['key'] for row in rows}
    assert all(row['parent'] is None or row['parent'] in present for row in rows), 'Missing parent'
    for coordinate in (entry['coordinate'] for entry in ledger):
        key = ACT + '/' + ('longTitle' if coordinate == 'title' else coordinate)
        assert all((key, language) in keys for language in LANGUAGES), ('Undelivered coordinate', coordinate)
    shape = {language: [(row['key'], row['kind'], row['status'], row['parent'], bool(row['marginal']))
                        for row in rows if row['language'] == language] for language in LANGUAGES}
    assert shape['en'] == shape['fr'], 'English and French structures differ'
    attached = {(row['language'], '/'.join(row['path'])) for row in rows if row['marginal']}
    assert attached == set(notes), ('Marginal notes not attached', set(notes) - attached)
    assert all(row['text'] for row in rows), 'Empty node text'
    for row in rows:
        assert (ROOT / row['source']).is_file(), row['source']


def closed_document(document, decisions, rows, continuity):
    spec = decisions['document']
    doc = {key: value for key, value in document.items() if key != 'source_stage'}
    chain = [dict(event) for event in doc['amendment_chain']]
    for update in spec['amendment_chain_updates']:
        matches = [event for event in chain if event['source'] == update['source']]
        assert len(matches) == 1, ('Chain update must match one event', update['source'])
        matches[0]['effect'] = update['effect']
    chain += spec['amendment_chain_additions']
    sources = list(doc['source_files'])
    witnesses = [witness['file'] for witness in continuity['witnesses']]
    for witness in witnesses + list(decisions['boundary_substitution']['witnesses'].values()):
        sources += [file_path(locator) for locator in load(witness)['pages'].values()]
    sources += [row['source'] for row in rows]
    sources += [path for row in rows for path in row.get('status_evidence', []) if path.startswith('sources/')]
    sources += [event['source'] for event in chain] + [event['parallel_source'] for event in chain if 'parallel_source' in event]
    position = dict(doc['language_position'])
    position['basis'] = position['basis'] + ' ' + spec['language_position_addition']
    doc.update(closure_state='closed', missing_links=[], source_files=list(dict.fromkeys(sources)),
               language_position=position, amendment_chain=chain, representation='DERIVED consolidation',
               source_chain_verdict=spec['source_chain_verdict'], source_followup=spec['source_followup'],
               closure_basis=spec['closure_basis'], current_effect_qualification=spec['current_effect_qualification'],
               source_method=spec['source_method'], source_pages=doc['base_census']['rsc_pdf_pages'],
               counts=dict(nodes=len(rows), sections=sum(row['kind'] == 'section' for row in rows),
                           by_status=dict(sorted(Counter(row['status'] for row in rows).items())),
                           by_language=dict(sorted(Counter(row['language'] for row in rows).items()))),
               derived_provisions=rows)
    return doc


def main():
    continuity = require_continuity()
    decisions = load(DECISIONS)
    [document] = load('data/m2c/manitoba.json')['documents']
    assert document['act'] == ACT and document['closure_state'] == 'pending'
    base = load(document['base_census']['reviewed_witnesses'])['witnesses']
    ledger = load(document['base_census']['provision_dispositions'])['provisions']
    check_ledger(decisions, ledger, base)
    m1 = {(row['key'], row['language']): row for row in load('data/corpus.json') if row['key'].startswith('CA1982/schedule/2/')}
    notes = marginal_notes(decisions, document['base_census']['review'])
    resolved = resolve(decisions)
    rows = [row for language in LANGUAGES for row in language_nodes(language, decisions, resolved, base, notes, m1)]
    attach_references(rows, decisions['references'])
    check_nodes(rows, notes, ledger)
    package = {'status': decisions['document']['status'],
               'documents': [closed_document(document, decisions, rows, continuity)]}
    OUTPUT.write_text(json.dumps(package, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    counts = package['documents'][0]['counts']
    print(f"{OUTPUT.relative_to(ROOT)}: {counts['nodes']} nodes {counts['by_language']} {counts['by_status']}")


if __name__ == '__main__':
    main()
