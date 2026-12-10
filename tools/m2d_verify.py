#!/usr/bin/env python3
"""Offline gate for the source-blocked M2d research delivery.

Preserve the existing corpus, build it cleanly, audit every named theorem, and
check new response pins. This does not claim Manitoba source closure.
"""
from pathlib import Path
import datetime
import hashlib
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'verification/m2d'
BASE = '4194530'


def run(args, log):
    with (OUT / log).open('w') as handle:
        result = subprocess.run(args, cwd=ROOT, stdout=handle, stderr=subprocess.STDOUT)
    if result.returncode:
        raise RuntimeError(f'{args}: exit {result.returncode}; see {log}')
    return (OUT / log).read_text()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    # A new interrupted run must not leave an older successful verdict visible.
    for name in ('result.json', 'exit-status.txt'):
        path = OUT / name
        if path.exists():
            path.replace(OUT / ('previous-' + name))
    baseline = subprocess.check_output(['git', 'rev-parse', BASE], cwd=ROOT, text=True).strip()
    paths = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', baseline], cwd=ROOT, text=True).splitlines()
    preserved = [p for p in paths if p.startswith(('CanadianLaw/', 'data/', 'sources/derived/'))
                 or p in {'CanadianLaw.lean', 'lean-toolchain', 'lakefile.toml', 'lake-manifest.json',
                          'FAULTS.md', 'paper/preprint.tex', 'paper/preprint.pdf'}]
    changed = []
    for name in preserved:
        original = subprocess.check_output(['git', 'show', baseline + ':' + name], cwd=ROOT)
        if (ROOT / name).read_bytes() != original:
            changed.append(name)
    if changed:
        raise RuntimeError('Inherited formal/source-derived state changed: ' + repr(changed))
    assert (ROOT / 'lean-toolchain').read_text().strip() == 'leanprover/lean4:v4.35.0'
    assert json.loads((ROOT / 'lake-manifest.json').read_text())['packages'] == []
    forbidden = []
    for path in [ROOT / 'CanadianLaw.lean'] + list((ROOT / 'CanadianLaw').rglob('*.lean')):
        body = re.sub(r'"(?:\\.|[^"\\])*"', '""', path.read_text())
        body = re.sub(r'/\-.*?\-/', '', body, flags=re.S)
        body = re.sub(r'--[^\n]*', '', body)
        for pattern in [r'\b(?:sorry|admit|native_decide|axiom|unsafe)\b', r'decide\s*\+native',
                        r'trustEvalAsAxioms', r'\[extern', r'\[implemented_by']:
            if re.search(pattern, body):
                forbidden.append((str(path.relative_to(ROOT)), pattern))
    assert not forbidden, forbidden
    run(['python3', 'tools/source_manifest.py'], 'source-manifest.log')
    run(['lake', 'clean'], 'clean.log')
    run(['lake', 'build'], 'build.log')
    audit = run(['lake', 'env', 'lean', 'CanadianLaw/Audit.lean'], 'axioms.log')
    expected = {r['name'] for r in json.loads((ROOT / 'verification/theorems.json').read_text())}
    found = {name: [] for name in re.findall(r"'([^']+)' does not depend on any axioms", audit)}
    for name, body in re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", audit, re.S):
        found[name] = [s.strip() for s in body.split(',') if s.strip()]
    assert set(found) == expected, (expected - set(found), set(found) - expected)
    assert all(set(axs) <= {'propext', 'Classical.choice', 'Quot.sound'} for axs in found.values())
    headline = 'CanadianLaw.ScheduledCoverage.section52_ab_exact_closed_subset_coverage'
    assert headline in found
    refs = json.loads((ROOT / 'data/m2-references.json').read_text())
    inventory = json.loads((ROOT / 'data/m2-inventory.json').read_text())
    attempts = json.loads((ROOT / 'data/m2d/attempts.json').read_text())['responses']
    for record in attempts:
        content = (ROOT / record['path']).read_bytes()
        assert hashlib.sha256(content).hexdigest() == record['sha256']
        assert len(content) == record['bytes']
    manifest = json.loads((ROOT / 'sources/MANIFEST.json').read_text())['sources']
    result = {
        'verified_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'source_verdict': 'BLOCKED: actual RSC1927 c124 ss19-20 wording not acquired',
        'manitoba_nodes': 0, 'baseline_commit': baseline, 'preserved_baseline_files': len(preserved),
        'clean_build_exit_code': 0, 'forbidden_proof_count': 0, 'sorry_count': 0,
        'named_theorems': len(expected), 'axiom_dependencies': found,
        'headline_theorem': headline, 'headline_axioms': found[headline],
        'coverage_scope': 'M1 section52(2)(a) roots plus schedule rows1 and3-30; row2 pending',
        'nodes': len(json.loads((ROOT / 'data/corpus.json').read_text()))
                 + len(json.loads((ROOT / 'data/m2-corpus.json').read_text())),
        'joined_references': refs['counts'], 'inventory': inventory['counts'],
        'fault_catalogue_entries': len(re.findall(r'^## (?:F\d{3}|M2-[\w-]+|M2B-[\w-]+|M2C-[\w-]+)',
                                                  (ROOT / 'FAULTS.md').read_text(), re.M)),
        'new_raw_responses_verified': len(attempts), 'all_raw_sources_verified': len(manifest),
        'pdf_status': 'Inherited PDF and TeX unchanged; no full-coverage paper update or recompilation',
        'pdf_sha256': hashlib.sha256((ROOT / 'paper/preprint.pdf').read_bytes()).hexdigest(),
    }
    (OUT / 'result.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'axiom_dependencies'}, indent=2), flush=True)


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        (OUT / 'exit-status.txt').write_text('1\n')
        print(repr(error), file=sys.stderr, flush=True)
        raise
    else:
        (OUT / 'exit-status.txt').write_text('0\n')
