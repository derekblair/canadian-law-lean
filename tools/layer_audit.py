#!/usr/bin/env python3
"""Axiom audit of one layer of the library, for a lane that cannot hold all of it.

The release gate (tools/verify.py) audits every named theorem through
CanadianLaw/Audit.lean, which imports the whole library. A lane whose memory
limit cannot build the M2 layer can still audit a layer whose modules it has
built: here the theorems of verification/theorems.json whose module has the
given prefix are imported and printed with `#print axioms`; the output is
written to verification/<name>-axioms.log, and the run fails unless every one
of those theorems is reported with axioms among `propext`, `Classical.choice`
and `Quot.sound` (the gate's rule). Nothing else is claimed: the theorems of
other modules are not audited here.

Usage: python3 tools/layer_audit.py <module prefixes> <log name> [lake args...]
Example: python3 tools/layer_audit.py CanadianLaw.CriminalCode tranche3

The module prefixes are comma-separated, so that a layer whose modules do not
share one prefix (M1's), or of which only some modules could be built in the
lane, is audited by naming them:
  python3 tools/layer_audit.py CanadianLaw.Corpus,CanadianLaw.Charter m1-held
"""
import collections
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
ALLOWED = {'propext', 'Classical.choice', 'Quot.sound'}


def in_layer(module, prefixes):
    """Whether a module is one of the named modules or lies under one of them."""
    return any(module == prefix or module.startswith(prefix + '.') for prefix in prefixes)


def main():
    prefixes, name = sys.argv[1].split(','), sys.argv[2]
    theorems = [t for t in json.loads((ROOT / 'verification' / 'theorems.json').read_text())
                if in_layer(t['module'], prefixes)]
    if not theorems:
        raise SystemExit('No named theorem of verification/theorems.json is in ' + ', '.join(prefixes))
    modules = sorted({t['module'] for t in theorems})
    source = ROOT / '.lake' / f'layer-audit-{name}.lean'
    source.parent.mkdir(exist_ok=True)
    source.write_text('\n'.join(['-- Layer audit written by tools/layer_audit.py; not part of the library.',
                                 *(f'import {m}' for m in modules), '',
                                 *(f"#print axioms {t['name']}" for t in theorems), '']))
    run = subprocess.run(['lake', 'env', 'lean', str(source)], cwd=ROOT, text=True,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    log = ROOT / 'verification' / f'{name}-axioms.log'
    log.write_text(run.stdout)
    if run.returncode:
        print(run.stdout[-6000:])
        raise SystemExit(f'lean exited {run.returncode}')
    found = {n: [] for n in re.findall(r"'([^']+)' does not depend on any axioms", run.stdout)}
    for n, body in re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", run.stdout, re.S):
        found[n] = [s.strip() for s in body.split(',') if s.strip()]
    expected = {t['name'] for t in theorems}
    if set(found) != expected:
        raise SystemExit(f'Audit incomplete: {len(expected - set(found))} of {len(expected)} not reported, '
                         f'{len(set(found) - expected)} unexpected')
    bad = {n: axs for n, axs in found.items() if set(axs) - ALLOWED}
    if bad:
        raise SystemExit('Unexpected axioms: ' + repr(bad))
    by_module = collections.Counter(t['module'] for t in theorems)
    print(f'{log.relative_to(ROOT)}: {len(found)} named theorems in {len(modules)} modules '
          f'({", ".join(prefixes)}) depend only on subsets of {sorted(ALLOWED)}.')
    for module, count in by_module.items():
        print(f'  {count:5d}  {module}')
    shapes = collections.Counter(tuple(sorted(axs)) for axs in found.values())
    for axs, count in shapes.most_common():
        print(f'  {count:5d}  {"none" if not axs else " + ".join(axs)}')


if __name__ == '__main__':
    main()
