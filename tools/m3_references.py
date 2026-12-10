#!/usr/bin/env python3
"""Extract and resolve every citation in the tranche-1 text (both languages), offline.

Input: data/m3/nodes.json, data/m3/census.json, data/m3/tranches.json.
Output: data/m3/references.json with
  occurrences  one record per citation expression (quote and offsets in node text)
  internal     edges to tranche-1 nodes (resolved to a node of the same language)
  forward      typed edges to provisions, Parts and Forms of later tranches,
               checked against the whole-Code census of the same language
  external     citations of other instruments (never given a Code witness)
  bilingual    the English/French comparison of citation targets
  findings     repealed targets, unresolved designators and bilingual asymmetries

A range ("sections 21 to 23") yields one edge per census unit it spans; every
edge of one citation shares the occurrence id. Self references ("this Act",
"le présent article") are internal edges to the enclosing unit.
"""
from collections import Counter, defaultdict
import json

from m3_citations import CodeIndex, parse, unused_anaphora
from m3_xml import ROOT

DATA = ROOT / 'data' / 'm3'
HEADINGS = {'act', 'longTitle', 'part', 'heading'}
PREFIX = 'CriminalCode/'


def load(name):
    return json.loads((DATA / name).read_text())


def form(citation, target, ranged):
    if citation.level == 'self':
        return 'self-' + citation.self_level
    if citation.level == 'definition' or (citation.definition and not citation.items):
        return 'definition'
    base = citation.level + ('-of-definition' if citation.definition else '')
    return base + ('-range' if ranged else '')


def extract(nodes, indexes):
    occurrences, internal, forward, external, unresolved = [], [], [], [], []
    position = {(n['language'], n['key']): i for i, n in enumerate(nodes)}
    for node in nodes:
        if node['kind'] in HEADINGS:
            continue
        language, key = node['language'], node['key']
        context = key[len(PREFIX):]
        for citation in parse(node['text'], node['spans'], language, key):
            assert node['text'][citation.start:citation.end] == citation.quote
            occurrence = f'R{len(occurrences) + 1:04}'
            targets = indexes[language].resolve(citation, context)
            ranged = any(item.range_end for item in citation.items)
            occurrences.append({'id': occurrence, 'language': language, 'source_key': key,
                                'quote': citation.quote, 'start': citation.start, 'end': citation.end,
                                'level': citation.level, 'targets': len(targets)})
            for n, target in enumerate(targets):
                edge = {'occurrence': occurrence, 'edge': n, 'language': language, 'source_key': key,
                        'source_index': position[(language, key)], 'quote': citation.quote,
                        'start': citation.start, 'end': citation.end,
                        'form': form(citation, target, ranged), **target}
                if target['scope'] == 'internal':
                    edge['target_index'] = position.get((language, target['key']))
                    if edge['target_index'] is None:
                        raise ValueError(f'Internal target without a node: {language} {target["key"]}')
                    assert nodes[edge['target_index']]['status'] == target['status']
                    internal.append(edge)
                elif target['scope'] == 'forward':
                    forward.append(edge)
                elif target['scope'] == 'external':
                    external.append(edge)
                else:
                    unresolved.append(edge)
    stale = unused_anaphora()
    assert not stale, f'Reviewed anaphora entries no longer used: {stale}'
    return occurrences, internal, forward, external, unresolved


def bilingual(nodes, edges):
    """Compare numbered citation targets per section and per node across languages.

    Self references are excluded (drafting style differs: "la présente définition"
    has no English counterpart), as are citations of other instruments.
    """
    numbered = [e for e in edges if not e['form'].startswith('self-') and e['scope'] != 'external']
    per_node, per_section = defaultdict(Counter), defaultdict(Counter)
    for e in numbered:
        signature = (e['scope'], e['kind'], e['address'])
        per_node[(e['language'], e['source_key'])][signature] += 1
        per_section[(e['language'], e['source_key'][len(PREFIX):].split('/')[0])][signature] += 1
    sections = sorted({s for _, s in per_section}, key=lambda s: [float(x) if x.replace('.', '').isdigit() else 0
                                                                     for x in s.split('.')[:1]] + [s])
    section_differences = []
    for s in sections:
        en, fr = per_section[('en', s)], per_section[('fr', s)]
        if en != fr:
            section_differences.append({'section': s, 'english_only': render(en - fr), 'french_only': render(fr - en)})
    keys = {n['key'] for n in nodes if n['language'] == 'en'} & {n['key'] for n in nodes if n['language'] == 'fr'}
    placement = []
    for key in sorted(k for k in keys if per_node[('en', k)] != per_node[('fr', k)]):
        en, fr = per_node[('en', key)], per_node[('fr', key)]
        placement.append({'key': key, 'english_only': render(en - fr), 'french_only': render(fr - en)})
    return {'compared_edges': {'en': sum(e['language'] == 'en' for e in numbered),
                               'fr': sum(e['language'] == 'fr' for e in numbered)},
            'section_differences': section_differences, 'node_differences': placement}


def render(counter):
    return [{'scope': s, 'kind': k, 'address': a, 'count': c} for (s, k, a), c in sorted(counter.items())]


def main():
    nodes = load('nodes.json')
    census, plan = load('census.json'), load('tranches.json')
    indexes = {language: CodeIndex(census['languages'][language], plan, language) for language in ('en', 'fr')}
    occurrences, internal, forward, external, unresolved = extract(nodes, indexes)
    edges = internal + forward + external + unresolved
    repealed = [e for e in internal + forward if e['status'] == 'repealed']
    result = {
        'description': 'Tranche-1 citations of the pinned Criminal Code; generated by tools/m3_references.py.',
        'counts': {
            'occurrences': Counter(o['language'] for o in occurrences),
            'internal': Counter(e['language'] for e in internal),
            'forward': Counter(e['language'] for e in forward),
            'external': Counter(e['language'] for e in external),
            'unresolved': Counter(e['language'] for e in unresolved),
            'repealed_targets': Counter(e['language'] for e in repealed),
            'forward_by_tranche': {lang: dict(sorted(Counter(e['tranche'] for e in forward
                                                             if e['language'] == lang).items()))
                                   for lang in ('en', 'fr')},
            'forward_by_kind': {lang: dict(sorted(Counter(e['kind'] for e in forward
                                                          if e['language'] == lang).items()))
                                for lang in ('en', 'fr')},
        },
        'occurrences': occurrences,
        'internal': internal,
        'forward': forward,
        'external': external,
        'unresolved': unresolved,
        'repealed_targets': repealed,
        'bilingual': bilingual(nodes, edges),
    }
    (DATA / 'references.json').write_text(json.dumps(result, ensure_ascii=False, indent=1) + '\n')
    c = result['counts']
    print(f"References: {c['occurrences']['en']} English / {c['occurrences']['fr']} French citations; "
          f"internal {c['internal']['en']}/{c['internal']['fr']}, forward {c['forward']['en']}/{c['forward']['fr']}, "
          f"external {c['external']['en']}/{c['external']['fr']}, unresolved {c['unresolved']['en']}/{c['unresolved']['fr']}, "
          f"repealed targets {c['repealed_targets']['en']}/{c['repealed_targets']['fr']}; "
          f"{len(result['bilingual']['section_differences'])} section-level and "
          f"{len(result['bilingual']['node_differences'])} node-level bilingual differences.")


if __name__ == '__main__':
    main()
