#!/usr/bin/env python3
"""Write paper/m3-statistics.tex: every M3 count the preprint prints.

All values are computed from data/m3/*.json and the generated M3 block of
FAULTS.md, so the paper never carries a hand-typed M3 number. verify.py
regenerates this file and fails if the committed copy is stale.
"""
from collections import Counter
import json
import re

from m3_xml import ROOT

DATA = ROOT / 'data' / 'm3'


def load(name):
    return json.loads((DATA / name).read_text())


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
    faults = len(re.findall(r'^## M3-F\d{3}', (ROOT / 'FAULTS.md').read_text(), re.M))
    macros = dict(
        MthreeConsolidationDate=census['source_metadata']['pit-date'],
        MthreeRetrievalDates=retrieved[0] if retrieved[0] == retrieved[-1] else f'{retrieved[0]}--{retrieved[-1]}',
        MthreeSections=len(sections), MthreeSectionsInForce=status['inForce'],
        MthreeSectionsRepealed=status['repealed'], MthreeSectionsPlaceholder=status['placeholder'],
        MthreeDivisions=len(census['languages']['en']['divisions']), MthreeTranches=len(plan['tranches']),
        MthreePartOneEnglish=language['en'], MthreePartOneFrench=language['fr'],
        MthreePartOneSections=sum(1 for n in nodes if n['language'] == 'en' and n['kind'] == 'section'),
        MthreeEnglishOnly=len(keys['en'] - keys['fr']), MthreeFrenchOnly=len(keys['fr'] - keys['en']),
        MthreeOccurrencesEnglish=refs['occurrences']['en'], MthreeOccurrencesFrench=refs['occurrences']['fr'],
        MthreeInternalEnglish=refs['internal']['en'], MthreeInternalFrench=refs['internal']['fr'],
        MthreeForwardEnglish=refs['forward']['en'], MthreeForwardFrench=refs['forward']['fr'],
        MthreeExternalEnglish=refs['external']['en'], MthreeExternalFrench=refs['external']['fr'],
        MthreeRepealedTargets=refs['repealed_targets']['en'],
        MthreeInternalEdges=refs['internal']['en'] + refs['internal']['fr'],
        MthreeForwardEdges=refs['forward']['en'] + refs['forward']['fr'],
        MthreeExternalEdges=refs['external']['en'] + refs['external']['fr'],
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
    )
    lines = ['% Generated offline by tools/m3_report.py.']
    for name, value in macros.items():
        text = f'{value:,}' if isinstance(value, int) else value
        lines.append('\\newcommand{\\' + name + '}{' + text + '}')
    (ROOT / 'paper' / 'm3-statistics.tex').write_text('\n'.join(lines) + '\n')
    print(f'paper/m3-statistics.tex: {len(macros)} macros')


if __name__ == '__main__':
    main()
