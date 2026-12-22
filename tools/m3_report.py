#!/usr/bin/env python3
"""Write paper/m3-statistics.tex: every M3 count the preprint prints.

All values are computed from data/m3/*.json, data/m3/tranche<n>/*.json and the
generated M3 blocks of FAULTS.md, so the paper never carries a hand-typed M3
number. verify.py regenerates this file and fails if the committed copy is stale.
"""
from collections import Counter
import json
import re

from m3_faults import TWO_BEGIN, TRANCHE_BLOCK_MARKERS   # the generator's own block markers
from m3_tranches import joined_nodes, joined_terms, load as load_tranche, title_word
from m3_xml import ROOT

DATA = ROOT / 'data' / 'm3'


def load(name):
    return json.loads((DATA / name).read_text())


def targets_list(addresses):
    """`97, 462.33(7), 681, 690, 791--793, 796 and 797, and 805`: the repealed
    targets in Code order, runs of consecutive whole sections as a range."""
    def number(address):
        lead = re.match(r'\d+(\.\d+)?', address)
        return float(lead.group()) if lead else 0.0

    def render(run):
        return [f'{run[0]}--{run[-1]}'] if len(run) >= 3 else list(run)

    shown, run = [], []
    for address in sorted(addresses, key=lambda a: (number(a), a)):
        section, _, unit = address.partition('/')
        if unit or '+' in section:
            shown += render(run) + [section.replace('+', ' and ') + (f'({unit})' if unit else '')]
            run = []
        elif run and number(address) == number(run[-1]) + 1:
            run.append(section)
        else:
            shown += render(run)
            run = [section]
    shown += render(run)
    return ', and '.join([', '.join(shown[:-1])] * (len(shown) > 1) + shown[-1:])


def tranche_macros(number, faults_text):
    """The counts of built tranche `number` (2, 3, ...): its nodes, citations and definition
    graph over the joined catalogue, and the findings of its FAULTS.md block by kind. The macros
    are named `MthreePart<Word>...` (`MthreePartTwoEnglish`); the joined counts are the catalogue
    and the term graph as they stand through that tranche."""
    name = lambda suffix: f'MthreePart{title_word(number)}{suffix}'
    nodes = load_tranche(number, 'nodes.json')
    references = load_tranche(number, 'references.json')
    refs, repealed = references['counts'], references['repealed_targets']
    graph = load_tranche(number, 'definitions.json')
    language = Counter(n['language'] for n in nodes)
    keys = {l: {n['key'] for n in nodes if n['language'] == l} for l in ('en', 'fr')}
    english = [n for n in nodes if n['language'] == 'en' and n['kind'] == 'section']
    numbers = sorted(float(re.match(r'\d+(?:\.\d+)?', n['key'].split('/')[1]).group()) for n in english)
    terms, uses, found = graph['terms'], graph['uses'], graph['findings']
    new_english = [t for t in terms if t['language'] == 'en']
    french_sites = {x['site_path'] for x in terms if x['language'] == 'fr'}
    english_sites = {x['site_path'] for x in new_english}
    modes = Counter(u['mode'] for u in uses)
    ungoverned = [uses[i] for i in found['ungoverned_uses']]
    lemmas = {next(t['term'] for t in joined_terms(number) if u['quote'] in t['surfaces'])
              for u in ungoverned}
    begin, end = TRANCHE_BLOCK_MARKERS[number]
    block = faults_text.split(begin)[1].split(end)[0]
    findings = re.findall(r'^\*\*Kind:\*\* ([^.]+)\.', block, re.M)
    of = lambda kind: sum(k == kind for k in findings)
    english_repealed = [e for e in repealed if e['language'] == 'en']
    # ambiguous uses per homonym ("counsel" ×2, "evidence" ×11): one macro per word
    ambiguous_by = Counter()
    for i in found['ambiguous_uses']:
        ambiguous_by[next(t['term'] for t in joined_terms(number) if uses[i]['quote'] in t['surfaces'])] += 1
    camel = lambda lemma: ''.join(w.capitalize() for w in re.split(r'[^a-z]+', lemma.lower()) if w)
    macros = {
        name('FirstSection'): f'{numbers[0]:g}', name('LastSection'): f'{numbers[-1]:g}',
        name('UnmatchedPointers'): len(found.get('unmatched_pointers', [])),
        name('English'): language['en'], name('French'): language['fr'],
        name('Nodes'): len(nodes), name('Sections'): len(english),
        name('RepealedSections'): sum(n['status'] == 'repealed' for n in english),
        name('JoinedNodes'): len(joined_nodes(number)),
        name('JoinedTermNodes'): len(joined_terms(number)),
        name('Pairs'): len(keys['en'] & keys['fr']),
        name('EnglishOnly'): len(keys['en'] - keys['fr']),
        name('FrenchOnly'): len(keys['fr'] - keys['en']),
        name('OccurrencesEnglish'): refs['occurrences'].get('en', 0),
        name('OccurrencesFrench'): refs['occurrences'].get('fr', 0),
        name('InternalEnglish'): refs['internal'].get('en', 0),
        name('InternalFrench'): refs['internal'].get('fr', 0),
        name('InternalEdges'): refs['internal'].get('en', 0) + refs['internal'].get('fr', 0),
        name('Promoted'): refs['promoted'].get('en', 0) + refs['promoted'].get('fr', 0),
        name('ForwardEnglish'): refs['forward'].get('en', 0),
        name('ForwardFrench'): refs['forward'].get('fr', 0),
        name('ForwardFirstTranche'): min(int(t) for t in refs['forward_by_tranche']['en']),
        name('ForwardLastTranche'): max(int(t) for t in refs['forward_by_tranche']['en']),
        name('ExternalEnglish'): refs['external'].get('en', 0),
        name('ExternalFrench'): refs['external'].get('fr', 0),
        name('Unresolved'): refs['unresolved'].get('en', 0) + refs['unresolved'].get('fr', 0),
        name('RepealedTargets'): refs['repealed_targets'].get('en', 0),
        name('RepealedSources'): len({e['source_key'] for e in english_repealed}),
        name('RepealedRangeSources'): len(
            {e['source_key'] for e in english_repealed if e['scope'] == 'forward'}),
        name('RepealedTargetsList'): targets_list({e['address'] for e in english_repealed}),
        name('TermNodesEnglish'): len(new_english),
        name('TermNodesDefined'): sum(1 for t in new_english if t['tranche'] == number),
        name('TermNodesLater'): sum(1 for t in new_english if t['tranche'] > number),
        name('Uses'): len(uses), name('ScopeUses'): modes['scope'],
        name('MentionUses'): modes['mention'], name('PointerUses'): modes['pointer'],
        name('ExternalUses'): modes['external'],
        name('Ungoverned'): len(ungoverned), name('UngovernedTerms'): len(lemmas),
        name('Ambiguous'): len(found['ambiguous_uses']),
        name('Conditional'): len(found['conditional_uses']),
        name('RepealedUses'): len(found['repealed_uses']),
        name('SelfUses'): len(found['self_uses']), name('Unused'): len(found['defined_but_unused']),
        name('ElsewhereSurfaces'): len(found['used_but_undefined']),
        name('ElsewhereOccurrences'): sum(len(x['occurrences']) for x in found['used_but_undefined']),
        name('Faults'): len(findings),
        name('EnglishOnlyTermSites'): sum(
            1 for path in dict.fromkeys(x['site_path'] for x in new_english if x['tranche'] <= number)
            if path not in french_sites),
        name('FrenchOnlyTermSites'): sum(
            1 for path in dict.fromkeys(x['site_path'] for x in terms
                                        if x['language'] == 'fr' and x['tranche'] <= number)
            if path not in english_sites),
        name('CitationAsymmetries'): of('bilingual citation asymmetry'),
        name('StructureAsymmetries'): of('bilingual structure asymmetry'),
    }
    macros.update({name('Ambiguous' + camel(lemma)): count for lemma, count in sorted(ambiguous_by.items())})
    # internal edges into each earlier tranche (per language), and promoted edges by the tranche they were
    # forward edges of (both languages); only the tranches that have such edges get a macro
    word_of = {1: 'One', 2: 'Two', 3: 'Three', 4: 'Four', 5: 'Five', 6: 'Six', 7: 'Seven', 8: 'Eight',
               9: 'Nine', 10: 'Ten'}
    for earlier in range(1, number):
        into = refs.get('internal_by_tranche', {})
        en, fr = into.get('en', {}).get(str(earlier), 0), into.get('fr', {}).get(str(earlier), 0)
        if en or fr:
            macros[name(f'InternalIntoTranche{word_of[earlier]}English')] = en
            macros[name(f'InternalIntoTranche{word_of[earlier]}French')] = fr
    promoted_by = Counter(e.get('cited_from_tranche') for e in references.get('promoted', []))
    for earlier, count in sorted(promoted_by.items()):
        macros[name(f'PromotedFromTranche{word_of[earlier]}')] = count
    return macros

def main():
    census, plan, nodes = load('census.json'), load('tranches.json'), load('nodes.json')
    refs, graph = load('references.json')['counts'], load('definitions.json')
    acquisition = load('acquisition.json')
    retrieved = sorted(a['attempted_utc'][:10] for a in acquisition if a['outcome'] != 'failed')
    sections = census['languages']['en']['sections']
    status = Counter(s['status'] for s in sections)
    language = Counter(n['language'] for n in nodes)
    keys = {l: {n['key'] for n in nodes if n['language'] == l} for l in ('en', 'fr')}
    terms, uses, found = graph['terms'], graph['uses'], graph['findings']
    english = [t for t in terms if t['language'] == 'en']
    modes = Counter(u['mode'] for u in uses)
    ungoverned = [uses[i] for i in found['ungoverned_uses']]
    lemmas = {next(t['term'] for t in english if u['quote'] in t['surfaces']) for u in ungoverned}
    faults_text = (ROOT / 'FAULTS.md').read_text()
    faults = len(re.findall(r'^## M3-F\d{3}', faults_text.split(TWO_BEGIN)[0], re.M))   # tranche 1's block
    macros = dict(
        MthreeConsolidationDate=census['source_metadata']['pit-date'],
        MthreeRetrievalDates=retrieved[0] if retrieved[0] == retrieved[-1] else f'{retrieved[0]}--{retrieved[-1]}',
        MthreeSections=len(sections), MthreeSectionsInForce=status['inForce'],
        MthreeSectionsRepealed=status['repealed'], MthreeSectionsPlaceholder=status['placeholder'],
        MthreeDivisions=len(census['languages']['en']['divisions']), MthreeTranches=len(plan['tranches']),
        MthreePartOneEnglish=language['en'], MthreePartOneFrench=language['fr'],
        MthreePartOneSections=sum(1 for n in nodes if n['language'] == 'en' and n['kind'] == 'section'),
        MthreeEnglishOnly=len(keys['en'] - keys['fr']), MthreeFrenchOnly=len(keys['fr'] - keys['en']),
        MthreeOccurrencesEnglish=refs['occurrences'].get('en', 0), MthreeOccurrencesFrench=refs['occurrences'].get('fr', 0),
        MthreeInternalEnglish=refs['internal'].get('en', 0), MthreeInternalFrench=refs['internal'].get('fr', 0),
        MthreeForwardEnglish=refs['forward'].get('en', 0), MthreeForwardFrench=refs['forward'].get('fr', 0),
        MthreeExternalEnglish=refs['external'].get('en', 0), MthreeExternalFrench=refs['external'].get('fr', 0),
        MthreeRepealedTargets=refs['repealed_targets'].get('en', 0),
        MthreeInternalEdges=refs['internal'].get('en', 0) + refs['internal'].get('fr', 0),
        MthreeForwardEdges=refs['forward'].get('en', 0) + refs['forward'].get('fr', 0),
        MthreeExternalEdges=refs['external'].get('en', 0) + refs['external'].get('fr', 0),
        MthreeDefinitionSites=graph['counts']['index_sites']['en'],
        MthreeTermNodes=len(terms), MthreeTermNodesEnglish=len(english),
        MthreeTermNodesPartOne=sum(1 for t in english if t['tranche'] == 1),
        MthreeTermNodesLater=sum(1 for t in english if t['tranche'] > 1),
        MthreeUses=len(uses), MthreeScopeUses=modes['scope'], MthreeMentionUses=modes['mention'],
        MthreePointerUses=modes['pointer'], MthreeExternalUses=modes['external'],
        MthreeUngoverned=len(ungoverned), MthreeUngovernedTerms=len(lemmas),
        MthreeAmbiguous=len(found['ambiguous_uses']), MthreeConditional=len(found['conditional_uses']),
        MthreeSelfUses=len(found['self_uses']), MthreeUnused=len(found['defined_but_unused']),
        MthreeUnusedNowhere=sum(1 for x in found['defined_but_unused']
                                if x['code_occurrences'] == 0 and x['status'] != 'repealed'),
        MthreeElsewhereSurfaces=len(found['used_but_undefined']), MthreeElsewhereOccurrences=len(graph['elsewhere']),
        MthreeFaults=faults,
        MthreeFaultsAll=len(re.findall(r'^## M3-F\d{3}', faults_text, re.M)),   # every built tranche
    )
    for number in sorted(TRANCHE_BLOCK_MARKERS):
        macros.update(tranche_macros(number, faults_text))
    in_blocks = faults + sum(macros[f'MthreePart{title_word(number)}Faults'] for number in TRANCHE_BLOCK_MARKERS)
    macros['MthreeFaultsLater'] = macros['MthreeFaultsAll'] - in_blocks     # on a tranche already released
    lines = ['% Generated offline by tools/m3_report.py.']
    for name, value in macros.items():
        text = f'{value:,}' if isinstance(value, int) else value
        lines.append('\\newcommand{\\' + name + '}{' + text + '}')
    (ROOT / 'paper' / 'm3-statistics.tex').write_text('\n'.join(lines) + '\n')
    print(f'paper/m3-statistics.tex: {len(macros)} macros')


if __name__ == '__main__':
    main()
