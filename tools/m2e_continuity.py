#!/usr/bin/env python3
"""Continuity of RSC 1906 c. 99 into RSC 1927 c. 124, and the ss. 19-20 verdict.

Inputs are the visual transcriptions in data/m2e/text/, the hand evidence in
data/m2e/succession-evidence.json and two mechanically re-checked official
sources (the current Table of Public Statutes entry and the current XML).
Outputs data/m2e/continuity.json and its rendering data/m2e/continuity.md.

The 1927 reading of each section is taken from the best available witness:
the 1978 facsimile of the actual 1927 print for ss. 5-17, otherwise the 1943
King's Printer reprint. The reprint's fidelity is measured where both exist.
"""
from collections import Counter
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

from collation import differences

ROOT = Path(__file__).resolve().parent.parent
TEXT = ROOT / 'data/m2e/text'
EVIDENCE = ROOT / 'data/m2e/succession-evidence.json'
OUT_JSON = ROOT / 'data/m2e/continuity.json'
OUT_MD = ROOT / 'data/m2e/continuity.md'
VERDICT_SECTIONS = ('19', '20')
SOURCE_NOTE = re.compile(r'^R\.S\., c\. 99[.,] s\. (\d+)\.$')
REPEAL_1992 = '1992, c. 1, s. 146 (Sch. IX, item 35)'


def load(name):
    return json.loads((TEXT / name).read_text(encoding='utf-8'))


def by_number(witness):
    return {s['number']: s for s in witness['sections']}


def joined(items):
    return ' | '.join(items)


def misprint_readings(witness):
    return {(m['section'], m['printed']) for m in witness.get('print_misprints', []) if 'section' in m}


def tag(diff, section, misprints, side):
    """Mark a difference whose reading on `side` is a recorded misprint of that witness."""
    if (section, diff[side]) in misprints:
        return {**diff, 'misprint': True}
    return diff


def mapping(w27):
    pairs = {}
    for number, section in by_number(w27).items():
        match = SOURCE_NOTE.match(section['source_note'] or '')
        if not match:
            raise SystemExit(f'1927 s. {number}: source note {section["source_note"]!r} does not cite R.S. 1906 c. 99')
        pairs[number] = match.group(1)
    if len(set(pairs.values())) != len(pairs):
        raise SystemExit('1927 source notes do not map one-to-one onto 1906 sections')
    return pairs


def compare_fields(old, new, misprints_new):
    """Text and marginal-note differences between two readings of one section."""
    return {field: [tag(d, new['number'], misprints_new, 'right') for d in differences(getter(old), getter(new))]
            for field, getter in (('text', lambda s: s['text']),
                                  ('marginal_notes', lambda s: joined(s['marginal_notes'])))}


def headings(w06, w27, pairs):
    """Chapter headings: the same sequence, each over the successor of the section it stood over in 1906.

    A heading over a 1906 section with no 1927 successor moves to the next section that has one."""
    successor = {old: new for new, old in pairs.items()}
    sequence = {w['witness']: [(s['number'], ' '.join(s['headings'])) for s in w['sections'] if s['headings']]
                for w in (w06, w27)}
    old_seq, new_seq = sequence[w06['witness']], sequence[w27['witness']]
    if [h for _, h in old_seq] != [h for _, h in new_seq]:
        raise SystemExit(f'heading sequences differ: {old_seq} / {new_seq}')
    numbers = sorted((s['number'] for s in w06['sections']), key=int)
    placements = []
    for (old, heading), (new, _) in zip(old_seq, new_seq):
        expected = next(successor[n] for n in numbers[numbers.index(old):] if n in successor)
        if expected != new:
            raise SystemExit(f'heading {heading!r} over 1906 s. {old} should stand over 1927 s. {expected}, not s. {new}')
        if successor.get(old) != new:
            placements.append({'heading': heading, 'section_1906': old, 'section_1927': new,
                               'note': f'1906 s. {old} has no 1927 successor, so the heading stands over the next consolidated section'})
    return {'sequence': [h for _, h in new_seq], 'identical': True, 'witness_1927': w27['witness'],
            'moved': placements}


def reprint_fidelity(facsimile, reprint):
    """The 1943 reprint against the actual 1927 print, where the facsimile exists."""
    fac, rep = by_number(facsimile), by_number(reprint)
    fac_misprints = misprint_readings(facsimile)
    ambiguous = {a['section'] for a in facsimile.get('punctuation_ambiguities', [])}
    found, tokens = [], 0
    for number, section in fac.items():
        for field in ('text', 'marginal_notes', 'source_note'):
            left = section[field] if field != 'marginal_notes' else joined(section[field])
            right = rep[number][field] if field != 'marginal_notes' else joined(rep[number][field])
            tokens += len(left.split())
            for diff in differences(left, right):
                if (number, diff['left']) in fac_misprints:
                    finding = '1927 misprint silently corrected in the reprint'
                elif diff['class'] == 'wording':
                    finding = 'reprint wording deviation'
                else:
                    finding = f'reprint {diff["class"]} deviation'
                found.append({'section': number, 'field': field, **diff, 'finding': finding})
    summary = Counter(d['finding'] for d in found)
    return {'sections': sorted(fac, key=int), 'words_compared': tokens,
            'differences': found, 'summary': dict(summary),
            'facsimile_punctuation_ambiguities': facsimile.get('punctuation_ambiguities', []),
            'ambiguities_in_sections': sorted(ambiguous, key=int),
            'wording_deviations': sum(1 for d in found if d['finding'] == 'reprint wording deviation')}


def xml_sections(path):
    """Label -> plain text of the current consolidation's sections (Text, paragraphs)."""
    root = ET.parse(path).getroot()
    out = {}
    for section in root.iter('Section'):
        label = section.findtext('Label')
        parts = []
        for child in section:
            if child.tag == 'Text':
                parts.append(''.join(child.itertext()))
            elif child.tag == 'Paragraph':
                parts.append(f"{child.findtext('Label')} {''.join(child.find('Text').itertext())}")
        out[label] = ' '.join(parts)
    return out


def current_text_check(reprint):
    """The reprint's ss. 1-4 against the current Justice Laws English text (still in force)."""
    current = xml_sections(ROOT / 'sources/m2b/manitoba-followup/manitoba-supplementary-eng.xml')
    misprints = misprint_readings(reprint)
    found = []
    for number in ('1', '2', '3', '4'):
        for diff in differences(by_number(reprint)[number]['text'], current[number]):
            if (number, diff['left']) in misprints:
                finding = 'reprint misprint; the current text has the correct word'
            elif diff['class'] in ('case', 'punctuation'):
                finding = 'current consolidation style (defined terms without quotation marks)'
            else:
                finding = 'wording difference'
            found.append({'section': number, **diff, 'finding': finding})
    return {'source': 'sources/m2b/manitoba-followup/manitoba-supplementary-eng.xml', 'sections': ['1', '2', '3', '4'],
            'differences': found, 'wording_differences': sum(1 for d in found if d['finding'] == 'wording difference')}


def table_entry_references():
    page = (ROOT / 'sources/m2b/prairies/public-statutes-m.html').read_text(encoding='utf-8')
    start = page.index('<section><h2 class="Heading3" id="R.S.C. 1927, c. 124">')
    entry = page[start:page.index('</section>', start)]
    refs = [re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', r)).strip()
            for r in re.findall(r'<div class="Reference">(.*?)</div>', entry, re.S)]
    if not refs or not all(REPEAL_1992 in r for r in refs):
        raise SystemExit(f'Table of Public Statutes entry for R.S.C. 1927 c. 124 cites more than the 1992 repeal: {refs}')
    return refs


def repeal_markers():
    markers = {}
    for lang, label, citation in (('eng', '19 to 34', '[Repealed, 1992, c. 1, s. 146 (Sch. IX, item 35)]'),
                                  ('fra', '19 à 34', '[Abrogés, 1992, ch. 1, art. 146, (ann. IX, no 35)]')):  # 'o' is superscript
        path = f'sources/m2b/manitoba-followup/manitoba-supplementary-{lang}.xml'
        texts = {k: re.sub(r'\s+', ' ', v).strip() for k, v in xml_sections(ROOT / path).items()}
        if texts.get(label) != citation:
            raise SystemExit(f'{path}: expected {label!r} marked {citation!r}, found {texts.get(label)!r}')
        markers[lang] = {'source': path, 'label': label, 'marker': citation}
    return markers


def main():
    w06, fac, w43 = load('rsc1906-c99.json'), load('rsc1927-c124-facsimile1978.json'), load('rsc1927-c124-bna1943.json')
    evidence = json.loads(EVIDENCE.read_text(encoding='utf-8'))
    pairs = mapping(w43)
    for number, section in by_number(fac).items():
        if SOURCE_NOTE.match(section['source_note']).group(1) != pairs[number]:
            raise SystemExit(f'facsimile and reprint disagree on the source of s. {number}')
    unmapped = sorted(set(by_number(w06)) - set(pairs.values()), key=int)
    if unmapped != evidence['disposal_1927']['unconsolidated_1906_sections']:
        raise SystemExit(f'1906 sections without a 1927 successor {unmapped} contradict the p. 4308 disposal')
    for new, old in evidence['concordance_1927']['pairs_1927_to_1906'].items():
        if pairs[new] != old:
            raise SystemExit(f'p. 4370 concordance maps 1906 s. {old} to 1927 s. {new}; source notes say {pairs[new]}')

    fidelity = reprint_fidelity(fac, w43)
    current = current_text_check(w43)
    table_refs = table_entry_references()
    markers = repeal_markers()

    old, fac_s, rep_s = by_number(w06), by_number(fac), by_number(w43)
    chapter_headings = headings(w06, w43, pairs)
    sections = []
    for number in sorted(pairs, key=int):
        best, witness = (fac_s[number], fac['witness']) if number in fac_s else (rep_s[number], w43['witness'])
        misprints = misprint_readings(fac if number in fac_s else w43)
        fields = compare_fields(old[pairs[number]], best, misprints)
        classes = Counter(('misprint' if d.get('misprint') else d['class'])
                          for diffs in fields.values() for d in diffs)
        sections.append({'section_1927': number, 'section_1906': pairs[number], 'witness_1927': witness,
                         'differences': fields, 'classes': dict(classes)})

    verdict_rows = [s for s in sections if s['section_1927'] in VERDICT_SECTIONS]
    unchanged = all(not d for s in verdict_rows for d in s['differences'].values())
    established = unchanged and fidelity['wording_deviations'] == 0 and current['wording_differences'] == 0
    verdict = {
        'sections_1927': list(VERDICT_SECTIONS),
        'sections_1906': [pairs[n] for n in VERDICT_SECTIONS],
        'text_and_marginal_note_differences': sum(len(d) for s in verdict_rows for d in s['differences'].values()),
        'established': established,
        'statement': ('The wording of RSC 1927 c. 124 ss. 19-20, from the 1927 revision until their repeal by '
                      f'{REPEAL_1992}, is the wording of RSC 1906 c. 99 ss. 21-22 without change: the reprinted 1927 '
                      'text agrees with the 1906 print word for word and mark for mark, marginal notes included.')
                     if established else 'Not established; see the differences listed for ss. 19-20.',
        'qualification': ('The 1927 print of ss. 19-20 itself was not seen. Their 1927 text is read from the 1943 '
                          "King's Printer reprint, reissued from the same setting in 1948. Against the actual 1927 print "
                          f"of ss. 5-17 ({fidelity['words_compared']} words) that reprint has no wording deviation, but it "
                          'silently corrected one misspelling and added one comma. The wording of ss. 19-20 is '
                          'established at that fidelity; their exact 1927 punctuation and spelling are attested only '
                          'through the reprint, where they agree with 1906 in every mark.'),
        'amendments_1927_to_1992': {'none_found_in': [e['location'] for e in evidence['no_amendment_1927_to_1992']],
                                    'current_table_entry': table_refs},
        'terminal_repeal': {'citation': REPEAL_1992, 'assent': evidence['terminal_repeal']['assent'], 'markers': markers},
    }
    totals = Counter()
    for s in sections:
        totals.update(s['classes'])
    output = {
        'scope': ('Collation of RSC 1906 c. 99 with RSC 1927 c. 124 section by section, the fidelity of the 1943 '
                  'reprint, and the verdict on 1927 ss. 19-20. Generated by tools/m2e_continuity.py; do not edit.'),
        'witnesses': [
            {'id': w06['witness'], 'file': 'data/m2e/text/rsc1906-c99.json', 'role': '1906 text (original print)'},
            {'id': fac['witness'], 'file': 'data/m2e/text/rsc1927-c124-facsimile1978.json',
             'role': '1927 print, photographic facsimile of ss. 5-17'},
            {'id': w43['witness'], 'file': 'data/m2e/text/rsc1927-c124-bna1943.json',
             'role': "1927 text in the 1943 King's Printer reprint (complete; reissued from the same setting in 1948)"},
        ],
        'mapping_1927_to_1906': pairs,
        'unconsolidated_1906_sections': unmapped,
        'reprint_fidelity': fidelity,
        'current_text_check': current,
        'headings': chapter_headings,
        'sections': sections,
        'difference_totals': dict(totals),
        'verdict': verdict,
    }
    OUT_JSON.write_text(json.dumps(output, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    OUT_MD.write_text(render(output), encoding='utf-8')
    print(f"{OUT_JSON.relative_to(ROOT)}: ss. 19-20 {'ESTABLISHED' if established else 'NOT established'}; "
          f"{sum(1 for s in sections if any(s['differences'].values()))} of {len(sections)} sections differ from 1906")
    if not established:
        sys.exit(1)


def cell(text):
    return text.replace('|', '\\|') or '(none)'


def render(o):
    v, f, c = o['verdict'], o['reprint_fidelity'], o['current_text_check']
    lines = ['# RSC 1906 c. 99 → RSC 1927 c. 124: continuity (M2e)', '',
             'Generated by `tools/m2e_continuity.py` from the witness transcriptions in `data/m2e/text/`; do not edit.', '',
             '## Verdict on 1927 ss. 19–20', '',
             f"**{'Established' if v['established'] else 'Not established'}.** {v['statement']}", '',
             v['qualification'], '',
             f"No amendment between 1927 and the repeal: {'; '.join(v['amendments_1927_to_1992']['none_found_in'])}. "
             f"Current table entry: {' / '.join(v['amendments_1927_to_1992']['current_table_entry'])}.", '',
             f"Terminal repeal: {v['terminal_repeal']['citation']}, assented {v['terminal_repeal']['assent']}; "
             f"both official XML files mark ss. 19–34 repealed.", '',
             '## Witnesses', '']
    lines += [f"- `{w['id']}` ({w['role']}): `{w['file']}`" for w in o['witnesses']]
    lines += ['', f"Mapping from the 1927 source notes: 1906 ss. {', '.join(o['unconsolidated_1906_sections'])} have no "
              'successor (s. 3 repealed 1912 c. 32 s. 5; s. 5 neither repealed nor consolidated, p. 4308); every other '
              '1906 section maps one-to-one, and ss. 21–22 → ss. 19–20 as in the p. 4370 concordance.', '',
              '## Fidelity of the 1943 reprint to the 1927 print (ss. 5–17)', '',
              f"{f['words_compared']} words compared; wording deviations: {f['wording_deviations']}.", '',
              '| s. | field | 1927 print | reprint | finding |', '|---|---|---|---|---|']
    lines += [f"| {d['section']} | {d['field']} | {cell(d['left'])} | {cell(d['right'])} | {d['finding']} |"
              for d in f['differences']]
    lines += ['', 'Facsimile punctuation the reproduction cannot settle (comma tails lost):', '']
    lines += [f"- s. {a['section']}, {a['position']}: readings {' or '.join(a['readings'])}." for a in f['facsimile_punctuation_ambiguities']]
    lines += ['', '## The reprint against the current text of ss. 1–4', '',
              '| s. | reprint | current | finding |', '|---|---|---|---|']
    lines += [f"| {d['section']} | {cell(d['left'])} | {cell(d['right'])} | {d['finding']} |" for d in c['differences']]
    h = o['headings']
    lines += ['', '## Headings', '', 'The 1927 chapter has the same headings in the same order as 1906 ('
              + '; '.join(h['sequence']) + '), each over the successor of the section it stood over, except: '
              + '; '.join(f"{m['heading']} now stands over 1927 s. {m['section_1927']} ({m['note']})" for m in h['moved'])
              + '. The facsimile does not reproduce headings, so they are read from the reprint.']
    lines += ['', '## Where the 1927 text differs from 1906', '',
              'Columns: 1927 section, 1906 section, 1927 witness, field, class, 1906 reading, 1927 reading; '
              '"(none)" marks an empty side and "—" is the printed dash. '
              'Sections 5–17 are read from the actual 1927 print; the rest from the reprint, so their punctuation '
              'differences may be the reprint\'s.', '',
              '| 1927 | 1906 | witness | field | class | 1906 | 1927 |', '|---|---|---|---|---|---|---|']
    for s in o['sections']:
        rows = [(field, d) for field, diffs in s['differences'].items() for d in diffs]
        if not rows:
            lines.append(f"| {s['section_1927']} | {s['section_1906']} | {s['witness_1927']} | | unchanged | | |")
        for field, d in rows:
            klass = 'misprint' if d.get('misprint') else d['class']
            lines.append(f"| {s['section_1927']} | {s['section_1906']} | {s['witness_1927']} | {field} | {klass} | "
                         f"{cell(d['left'])} | {cell(d['right'])} |")
    lines += ['', 'Totals by class: ' + ', '.join(f'{k} {n}' for k, n in sorted(o['difference_totals'].items())) + '.', '']
    return '\n'.join(lines)


if __name__ == '__main__':
    main()
