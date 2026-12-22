"""Where each built tranche of the Criminal Code (M3) lives, and how tranches join.

The Code is built in tranches by Part (data/m3/tranches.json). Tranche n's
layer extends the joined catalogue of tranches 1..n-1: its nodes are appended,
so every earlier node keeps its position and every earlier certificate stays
valid. Tranche 1 is the base case and keeps its original locations
(data/m3/*.json, CanadianLaw/CriminalCode/*.lean, namespace
CanadianLaw.CriminalCode); tranche n >= 2 lives in data/m3/tranche<n>/ and
CanadianLaw/CriminalCode/Tranche<n>/, namespace CanadianLaw.CriminalCode.Tranche<n>.
"""
import json

from m3_xml import ROOT

DATA = ROOT / 'data' / 'm3'
LEAN = ROOT / 'CanadianLaw' / 'CriminalCode'
BASE_NAMESPACE = 'CanadianLaw.CriminalCode'

# Tranches whose nodes are generated, in Code order. Each must follow the last.
BUILT = (1, 2, 3, 4, 5)
assert BUILT == tuple(range(1, len(BUILT) + 1)), 'tranches are built in order'

WORDS = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight',
         9: 'nine', 10: 'ten', 11: 'eleven'}


def data_dir(number):
    return DATA if number == 1 else DATA / f'tranche{number}'


def lean_dir(number):
    return LEAN if number == 1 else LEAN / f'Tranche{number}'


def namespace(number):
    return BASE_NAMESPACE if number == 1 else f'{BASE_NAMESPACE}.Tranche{number}'


def module(number, name):
    return f'{namespace(number)}.{name}'


def word(number):
    """'one', 'two', … for theorem names (tranche_two_scope)."""
    return WORDS[number]


def title_word(number):
    return WORDS[number].capitalize()


def plan():
    return json.loads((DATA / 'tranches.json').read_text())


def divisions(number):
    return next(t['divisions'] for t in plan()['tranches'] if t['number'] == number)


def load(number, name):
    return json.loads((data_dir(number) / name).read_text())


def nodes(number):
    """The nodes of one tranche: English then French, each in document order."""
    return load(number, 'nodes.json')


def joined_nodes(number):
    """The joined catalogue through `number`: tranche 1's nodes, then tranche 2's, …"""
    out = []
    for n in range(1, number + 1):
        out += nodes(n)
    return out


def occurrence_prefix(number):
    """Citation occurrence ids: R0001 … in tranche 1, T2-R0001 … in tranche 2."""
    return 'R' if number == 1 else f'T{number}-R'


def definitions(number):
    """One tranche's definition-graph file: tranche 1's is the base graph;
    tranche n >= 2 records only its new terms and surfaces (ids continue the
    joined lists), its use sites and its findings."""
    return load(number, 'definitions.json')


def joined_terms(number):
    """The term nodes through `number`: tranche 1's, then each later tranche's,
    with ids continuing the joined list."""
    out = definitions(1)['terms']
    for n in range(2, number + 1):
        graph = definitions(n)
        assert graph['base_terms'] == len(out), 'definition-graph base drifted'
        assert [t['id'] for t in graph['terms']] == list(range(len(out), len(out) + len(graph['terms'])))
        out = out + graph['terms']
    return out


def joined_surfaces(number):
    """The surface-form table through `number`, in the same order."""
    out = definitions(1)['surfaces']
    for n in range(2, number + 1):
        graph = definitions(n)
        assert graph['base_surfaces'] == len(out), 'surface-table base drifted'
        out = out + graph['surfaces']
    return out
