#!/usr/bin/env python3
"""Extract and resolve every citation in each built tranche's text (both languages), offline.

Input: the nodes of the built tranches (m3_tranches), data/m3/census.json and
data/m3/tranches.json. Output, per built tranche: data/m3/references.json for
tranche 1 and data/m3/tranche<n>/references.json for tranche n >= 2, with
  occurrences  one record per citation expression (quote and offsets in node text)
  internal     edges to built nodes, of this tranche or an earlier one, resolved
               to a node of the same language in the joined catalogue
  forward      typed edges to provisions, Parts and Forms of later tranches,
               checked against the whole-Code census of the same language
  external     citations of other instruments (never given a Code witness)
  promoted     (tranche n >= 2) every earlier tranche's forward edge into
               tranche n, now resolved to a node of the joined catalogue
  bilingual    the English/French comparison of citation targets
  findings     repealed targets, unresolved designators and bilingual asymmetries

A range ("sections 21 to 23") yields one edge per census unit it spans; every
edge of one citation shares the occurrence id. Self references ("this Act",
"le présent article") are internal edges to the enclosing unit. Positions
(`source_index`, `target_index`) index the joined catalogue through the
tranche, in which every earlier tranche is an exact prefix.
"""
from collections import Counter, defaultdict
import json

from m3_citations import CodeIndex, container_instrument, parse, unused_anaphora
from m3_tranches import BUILT, DATA, data_dir, joined_nodes, load as load_tranche, nodes as tranche_nodes, \
    occurrence_prefix

HEADINGS = {'act', 'longTitle', 'part', 'heading'}
PREFIX = 'CriminalCode/'
LANGUAGES = ('en', 'fr')


def load(name):
    return json.loads((DATA / name).read_text())


def form(citation, target, ranged):
    if citation.level == 'self':
        return 'self-' + citation.self_level
    if citation.level == 'definition' or (citation.definition and not citation.items):
        return 'definition'
    base = citation.level + ('-of-definition' if citation.definition else '')
    return base + ('-range' if ranged else '')


def extract(nodes, joined, indexes, number):
    occurrences, internal, forward, external, unresolved = [], [], [], [], []
    position = {(n['language'], n['key']): i for i, n in enumerate(joined)}
    prefix = occurrence_prefix(number)

    def instrument_of(node):
        """The instrument the nearest enclosing unit introduces (container_instrument), if any."""
        key = node['parent']
        while key:
            parent = joined[position[(node['language'], key)]]
            found = container_instrument(parent)
            if found:
                return found
            key = parent['parent']
        return None

    for node in nodes:
        if node['kind'] in HEADINGS:
            continue
        language, key = node['language'], node['key']
        context = key[len(PREFIX):]
        for citation in parse(node['text'], node['spans'], language, key, container=instrument_of(node)):
            assert node['text'][citation.start:citation.end] == citation.quote
            occurrence = f'{prefix}{len(occurrences) + 1:04}'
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
                    assert joined[edge['target_index']]['status'] == target['status']
                    internal.append(edge)
                elif target['scope'] == 'forward':
                    forward.append(edge)
                elif target['scope'] == 'external':
                    external.append(edge)
                else:
                    unresolved.append(edge)
    stale = unused_anaphora({n['key'] for n in nodes})
    assert not stale, f'Reviewed anaphora entries no longer used: {stale}'
    return occurrences, internal, forward, external, unresolved


def promote(number, joined):
    """Every earlier tranche's forward edge into tranche `number`, resolved in the joined catalogue.

    The edge keeps its occurrence id, citing node and position (earlier tranches
    are a prefix of the joined catalogue); the census target it was checked
    against must now be a node with the same key, language and status.
    """
    position = {(n['language'], n['key']): i for i, n in enumerate(joined)}
    promoted = []
    for earlier in range(1, number):
        for e in load_tranche(earlier, 'references.json')['forward']:
            if e['tranche'] != number:
                continue
            target = position.get((e['language'], e['key']))
            if target is None:
                raise ValueError(f'Forward edge {e["occurrence"]} into tranche {number} has no node: {e["key"]}')
            assert joined[e['source_index']]['key'] == e['source_key']
            assert joined[target]['status'] == e['status'], (e['occurrence'], e['key'])
            promoted.append({**e, 'scope': 'internal', 'target_index': target, 'cited_from_tranche': earlier})
    return promoted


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


def by_language(edges, field):
    return {lang: dict(sorted(Counter(e[field] for e in edges if e['language'] == lang).items()))
            for lang in LANGUAGES}


def build(number, census, plan):
    nodes, joined = tranche_nodes(number), joined_nodes(number)
    indexes = {language: CodeIndex(census['languages'][language], plan, language, built=number)
               for language in LANGUAGES}
    occurrences, internal, forward, external, unresolved = extract(nodes, joined, indexes, number)
    edges = internal + forward + external + unresolved
    repealed = [e for e in internal + forward if e['status'] == 'repealed']
    result = {
        'description': f'Tranche-{number} citations of the pinned Criminal Code; generated by tools/m3_references.py.',
        'counts': {
            'occurrences': Counter(o['language'] for o in occurrences),
            'internal': Counter(e['language'] for e in internal),
            'forward': Counter(e['language'] for e in forward),
            'external': Counter(e['language'] for e in external),
            'unresolved': Counter(e['language'] for e in unresolved),
            'repealed_targets': Counter(e['language'] for e in repealed),
            'forward_by_tranche': by_language(forward, 'tranche'),
            'forward_by_kind': by_language(forward, 'kind'),
        },
        'occurrences': occurrences,
        'internal': internal,
        'forward': forward,
        'external': external,
        'unresolved': unresolved,
        'repealed_targets': repealed,
        'bilingual': bilingual(nodes, edges),
    }
    if number > 1:
        promoted = promote(number, joined)
        result['counts'].update(internal_by_tranche=by_language(internal, 'tranche'),
                                promoted=Counter(e['language'] for e in promoted))
        result['promoted'] = promoted
    (data_dir(number) / 'references.json').write_text(json.dumps(result, ensure_ascii=False, indent=1) + '\n')
    c = result['counts']
    print(f"Tranche-{number} references: {c['occurrences']['en']} English / {c['occurrences']['fr']} French "
          f"citations; internal {c['internal']['en']}/{c['internal']['fr']}, forward "
          f"{c['forward']['en']}/{c['forward']['fr']}, external {c['external']['en']}/{c['external']['fr']}, "
          f"unresolved {c['unresolved']['en']}/{c['unresolved']['fr']}, repealed targets "
          f"{c['repealed_targets']['en']}/{c['repealed_targets']['fr']}"
          + (f", promoted {c['promoted']['en']}/{c['promoted']['fr']}" if number > 1 else '') +
          f"; {len(result['bilingual']['section_differences'])} section-level and "
          f"{len(result['bilingual']['node_differences'])} node-level bilingual differences.")


def main():
    census, plan = load('census.json'), load('tranches.json')
    for number in BUILT:
        build(number, census, plan)


if __name__ == '__main__':
    main()
