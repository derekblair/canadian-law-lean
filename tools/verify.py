#!/usr/bin/env python3
"""Offline release gate: reproducibility, clean Lean build, axioms, and PDF."""
from pathlib import Path
import datetime
import hashlib
import json
import re
import subprocess

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'verification'
OUT.mkdir(exist_ok=True)


def run(args,log=None):
    process=subprocess.Popen(args,cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    chunks=[]
    handle=(OUT/log).open('w') if log else None
    try:
        for line in process.stdout:
            chunks.append(line)
            if handle:
                handle.write(line);handle.flush()
            if log=='build.log' and ('Built ' in line or 'Build completed' in line):
                print(line.rstrip(),flush=True)
        code=process.wait()
    finally:
        if handle:handle.close()
    output=''.join(chunks)
    if code:
        print(output[-12000:]);raise SystemExit(code)
    return output


def main():
    generated=list((ROOT/'data').glob('*.json'))+list((ROOT/'CanadianLaw').rglob('*.lean'))
    generated+=list((ROOT/'sources/derived').glob('*'))
    generated += [ROOT/'sources/MANIFEST.md',ROOT/'sources/MANIFEST.json',
                  ROOT/'PIN-MANIFEST.md',ROOT/'REFERENCE-REVIEW.md',OUT/'theorems.json']
    before={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in generated}
    scripts=['source_manifest.py','source_audit.py','extract_corpus.py','update_counts.py','extract_references.py',
             'generate_lean.py','generate_references_lean.py']
    if (ROOT/'tools/generate_uniqueness.py').exists():scripts.append('generate_uniqueness.py')
    scripts.append('generate_audit.py')
    for script in scripts:run(['python3','tools/'+script])
    run(['python3','tools/pdf_inventory.py','--html-inventory','data/section-inventory.json'])
    changed=[p for p,digest in before.items() if hashlib.sha256((ROOT/p).read_bytes()).hexdigest()!=digest]
    if changed:raise SystemExit('Generated files were stale: '+', '.join(changed))
    forbidden=[]
    for path in [ROOT/'CanadianLaw.lean']+list((ROOT/'CanadianLaw').rglob('*.lean')):
        text=path.read_text()
        text=re.sub(r'"(?:\\.|[^"\\])*"','""',text)
        text=re.sub(r'/\-.*?\-/','',text,flags=re.S)
        text=re.sub(r'--[^\n]*','',text)
        for pattern in [r'\b(?:sorry|admit|native_decide|axiom|unsafe)\b',r'decide\s*\+native',r'trustEvalAsAxioms',r'\[extern',r'\[implemented_by']:
            if re.search(pattern,text):forbidden.append(str(path.relative_to(ROOT))+': '+pattern)
    if forbidden:raise SystemExit('Forbidden proof escape: '+repr(forbidden))
    if (ROOT/'lean-toolchain').read_text().strip()!='leanprover/lean4:v4.35.0':raise SystemExit('Toolchain drift')
    manifest=json.loads((ROOT/'lake-manifest.json').read_text())
    if manifest['packages']:raise SystemExit('Unexpected external Lean dependency')
    run(['lake','clean'],'clean.log')
    print('Running clean lake build...',flush=True)
    run(['lake','build'],'build.log')
    audit=run(['lake','env','lean','CanadianLaw/Audit.lean'],'axioms.log')
    expected={r['name'] for r in json.loads((OUT/'theorems.json').read_text())}
    found={name:[] for name in re.findall(r"'([^']+)' does not depend on any axioms",audit)}
    for name,body in re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]",audit,re.S):
        found[name]=[s.strip() for s in body.split(',') if s.strip()]
    if set(found)!=expected:raise SystemExit('Incomplete axiom audit: '+repr(expected-set(found)))
    allowed={'propext','Classical.choice','Quot.sound'}
    bad={name:axs for name,axs in found.items() if set(axs)-allowed}
    if bad:raise SystemExit('Unexpected axioms: '+repr(bad))
    pdf=ROOT/'paper/preprint.pdf'
    if not pdf.exists():raise SystemExit('Paper PDF missing')
    run(['pdfinfo',str(pdf)],'pdfinfo.log')
    corpus=json.loads((ROOT/'data/corpus.json').read_text())
    refs=json.loads((ROOT/'data/references.json').read_text())
    faults=len(re.findall(r'^## F\d{3}',(ROOT/'FAULTS.md').read_text(),re.M))
    result=dict(verified_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        lean_version=run(['lean','--version']).strip(),clean_build_exit_code=0,forbidden_proof_count=0,
        named_theorems=len(expected),axiom_audit='PASS: all dependencies are permitted standard axioms',
        axiom_dependencies=found,provision_instances=len(corpus),section_instances=sum(r['kind']=='section' for r in corpus),
        unique_sections=len({r['key'] for r in corpus if r['kind']=='section'}),
        internal_occurrences=len(refs['internal']),resolved_reference_edges=sum(len(r['target_keys']) for r in refs['internal']),
        external_occurrences=len(refs['external']),fault_catalogue_entries=faults,
        pdf_sha256=hashlib.sha256(pdf.read_bytes()).hexdigest(),reproducibility='PASS')
    (OUT/'result.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='axiom_dependencies'},indent=2))


if __name__=='__main__':main()
