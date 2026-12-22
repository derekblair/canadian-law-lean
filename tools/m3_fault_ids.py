"""The register of M3 fault IDs, data/m3/fault-ids.json: one ID for each finding, for good.

The rule, which FAULTS.md prints:

- a finding keeps its ID;
- a new finding takes the next ID at the end of the catalogue, whichever tranche it is about;
- the ID of a withdrawn finding is not used again.

tools/m3_faults.py computes the findings and takes their IDs from here (`admit`). A finding is identified by its
tranche and its title. A row of the register is

    {"id": "M3-F159", "tranche": 2, "title": "…", "formerly": {"tranche 2": "M3-F154", "tranche 3": "M3-F158"}}

where `formerly` gives the ID the finding had in the records of an earlier release, if it was another one. Only
findings numbered before the rule have it: until tranche 4 the IDs followed the order of the findings, so a finding
inserted into tranche 2's block moved every ID after it.

New rows are written by the generator. Two changes are made by hand, because only a person can tell them apart when
a registered finding is no longer generated: a new `title` for a finding that was reworded, and `"withdrawn": "why"`
on a finding that is gone.

An ID is final once it is on main. To number a branch's own new findings afresh, for instance after another branch
was merged first, restore main's register and run tools/m3_faults.py again.
"""
import json

from m3_xml import ROOT

PATH = ROOT / 'data' / 'm3' / 'fault-ids.json'


def fault_id(number):
    return f'M3-F{number:03d}'


def number(identifier):
    return int(identifier.removeprefix('M3-F'))


def load():
    register = json.loads(PATH.read_text())
    if [row['id'] for row in register] != [fault_id(n) for n in range(1, len(register) + 1)]:
        raise SystemExit(f'{PATH.name}: the IDs must run from M3-F001 with no gap and no repeat')
    if len({key(row) for row in register}) != len(register):
        raise SystemExit(f'{PATH.name}: two rows have the same tranche and title, which identify a finding')
    return register


def dump(register):
    """The text of the register: one row to a line, for the people who read, edit and merge it."""
    return '[\n' + ',\n'.join(' ' + json.dumps(row, ensure_ascii=False) for row in register) + '\n]\n'


def key(row):
    return row['tranche'], row['title']


def admit(register, generated):
    """Append the new findings among `generated`, the (tranche, title) of every computed finding in catalogue order,
    and return how many there are.

    A tranche that has no findings yet is numbered first, so that its block is one run of IDs; new findings on
    earlier tranches follow it. A registered finding that is missing from `generated` stops the generator."""
    computed = set(generated)
    if len(computed) != len(generated):
        raise SystemExit('Two findings of one tranche have the same title, which identifies them')
    known = {key(row) for row in register}
    new = [finding for finding in generated if finding not in known]
    problems = [f'{row["id"]} (tranche {row["tranche"]}, “{row["title"]}”) is registered but no longer generated. '
                'If it was reworded, give its row the new title; if it is gone, add "withdrawn": "why" to its row.'
                for row in register if 'withdrawn' not in row and key(row) not in computed]
    problems += [f'{row["id"]} (tranche {row["tranche"]}, “{row["title"]}”) is marked withdrawn but is generated again.'
                 for row in register if 'withdrawn' in row and key(row) in computed]
    if problems:
        problems += [f'Generated and not registered: tranche {tranche}, “{title}”.' for tranche, title in new]
        raise SystemExit('\n'.join([f'{PATH.relative_to(ROOT)} does not match the findings:', *problems]))
    numbered = {row['tranche'] for row in register}
    for tranche, title in sorted(new, key=lambda finding: finding[0] in numbered):      # a stable sort
        register.append({'id': fault_id(len(register) + 1), 'tranche': tranche, 'title': title})
    return len(new)


def moved(register):
    """The IDs that have moved: (release, first old ID, last old ID, first present ID, last present ID) for each run of
    IDs that moved by the same number, by release and then by old ID."""
    runs = []
    for release in sorted({release for row in register for release in row.get('formerly', {})}):
        pairs = sorted((number(row['formerly'][release]), number(row['id']))
                       for row in register if release in row.get('formerly', {}))
        for old, new in pairs:
            last = runs[-1] if runs else None
            if last and last[0] == release and (last[2] + 1, last[4] + 1) == (old, new):
                last[2], last[4] = old, new
            else:
                runs.append([release, old, old, new, new])
    return [(release, *map(fault_id, ids)) for release, *ids in runs]
