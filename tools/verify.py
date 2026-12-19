#!/usr/bin/env python3
"""Offline release gate: reproducibility, clean Lean build, axioms, and PDF."""
from pathlib import Path
import datetime
import hashlib
import json
import re
import subprocess

# Each built tranche's FAULTS.md block is located by the generator's own markers,
# never retyped here.
from m3_faults import BEGIN as TRANCHE1_BEGIN, END as TRANCHE1_END
from m3_faults import TRANCHE_BLOCK_MARKERS as LATER_TRANCHE_BLOCK_MARKERS

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'verification'
OUT.mkdir(exist_ok=True)
TRANCHE_BLOCK_MARKERS={'tranche1':(TRANCHE1_BEGIN,TRANCHE1_END),
    **{f'tranche{n}': markers for n, markers in sorted(LATER_TRANCHE_BLOCK_MARKERS.items())}}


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
    generated=list((ROOT/'data').rglob('*.json'))+list((ROOT/'CanadianLaw').rglob('*.lean'))
    generated += [p for p in (ROOT/'sources/derived').rglob('*') if p.is_file()]
    generated += [ROOT/'sources/MANIFEST.md',ROOT/'sources/MANIFEST.json',
                  ROOT/'sources/m2/MANIFEST.md',ROOT/'sources/m2/MANIFEST.json',
                  ROOT/'PIN-MANIFEST.md',ROOT/'REFERENCE-REVIEW.md',OUT/'theorems.json',
                  ROOT/'PIN-MANIFEST-M2.md',ROOT/'M2-REFERENCE-REVIEW.md',ROOT/'M2-FAULT-DETAILS.md']
    generated += [p for p in [ROOT/'paper/m2b-statistics.tex', ROOT/'M2B-COVERAGE.md', ROOT/'M2B-MENTION-REVIEW.md'] if p.exists()]
    generated += [p for p in [ROOT/'M2C-PROVISION-INVENTORY.md', ROOT/'M2C-MENTION-REVIEW.md'] if p.exists()]
    generated += [ROOT/'PIN-MANIFEST-M3.md',ROOT/'FAULTS.md',ROOT/'paper/m3-statistics.tex',
                  ROOT/'sources/m3/criminal-code/MANIFEST.md',ROOT/'sources/m3/criminal-code/MANIFEST.json']
    generated += [p for p in [ROOT/'data/m2e/continuity.md'] if p.exists()]
    before={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in generated}
    run(['python3','tools/snapshot_m2.py','--verify'])
    run(['python3','tools/m3_snapshot.py','--verify'])
    scripts=['source_manifest.py','source_audit.py','extract_corpus.py','update_counts.py','extract_references.py',
             'generate_lean.py','generate_references_lean.py']
    if (ROOT/'tools/generate_uniqueness.py').exists():scripts.append('generate_uniqueness.py')
    scripts += ['extract_m2_inventory.py','m2_repealed.py','m2_uk_simple.py','m2_canadian_small.py',
                'm2_other.py','m2_complex.py']
    scripts += [p.name for p in sorted((ROOT/'tools').glob('m2b_*.py'))
                if p.name in {'m2b_prairies.py', 'm2b_union_orders.py', 'm2b_boundary_resources_newfoundland.py'}]
    if (ROOT/'data/m2c/manitoba-dispositions.json').exists():scripts.append('m2c_manitoba_inventory.py')
    if (ROOT/'data/m2e/continuity.json').exists():
        scripts += ['m2e_transcription_checks.py','m2e_continuity.py','m2e_manitoba.py']
    scripts += ['assemble_m2.py','generate_m2_lean.py',
                'extract_m2_new_references.py','assemble_m2_references.py','m2_fault_report.py']
    if (ROOT/'data/m2b/retained-mentions-baseline.json').exists():scripts.append('m2b_mention_audit.py')
    if (ROOT/'data/m2c/retained-mentions-baseline.json').exists():scripts.append('m2c_mention_audit.py')
    # M3 (Criminal Code): census and nodes, pin manifest, citations, definition graph, Lean, faults
    scripts += ['m3_extract.py','m3_manifest.py','m3_references.py','m3_definitions.py','m3_generate_lean.py',
                'm3_faults.py']
    for script in scripts:run(['python3','tools/'+script])
    run(['python3','tools/generate_references_lean.py','--joined'])
    run(['python3','tools/generate_audit.py'])
    if (ROOT/'tools/m2b_report.py').exists():run(['python3','tools/m2b_report.py'])
    run(['python3','tools/m3_report.py'])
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
    run(['bash','tools/build_paper.sh'],'paper-build.log')
    if not pdf.exists():raise SystemExit('Paper PDF missing')
    run(['pdfinfo',str(pdf)],'pdfinfo.log')
    corpus=json.loads((ROOT/'data/corpus.json').read_text())
    refs=json.loads((ROOT/'data/references.json').read_text())
    FAULTS_text=(ROOT/'FAULTS.md').read_text()
    faults=len(re.findall(r'^## (?:F\d{3}|M2-[\w-]+|M2B-[\w-]+|M2C-[\w-]+|M2E-[\w-]+|M3-F\d{3})',FAULTS_text,re.M))
    one_begin,one_end=TRANCHE_BLOCK_MARKERS['tranche1']
    m3_faults=len(re.findall(r'^## M3-F\d{3}',FAULTS_text.split(one_begin)[1].split(one_end)[0],re.M))
    m3_nodes=json.loads((ROOT/'data/m3/nodes.json').read_text())
    m3_refs=json.loads((ROOT/'data/m3/references.json').read_text())['counts']
    m3_graph=json.loads((ROOT/'data/m3/definitions.json').read_text())
    # M3 tranche 2 and later: every built tranche's own data layer over the joined catalogue
    m3_tranches={}
    folders=sorted(p for p in (ROOT/'data/m3').glob('tranche*') if p.is_dir())
    for folder in folders:
        t_nodes=json.loads((folder/'nodes.json').read_text())
        t_refs=json.loads((folder/'references.json').read_text())['counts']
        t_graph=json.loads((folder/'definitions.json').read_text())
        begin,end=TRANCHE_BLOCK_MARKERS[folder.name]
        block=FAULTS_text.split(begin)[1].split(end)[0]
        m3_tranches[folder.name]=dict(nodes={l:sum(n['language']==l for n in t_nodes) for l in ('en','fr')},
            joined_nodes=len(m3_nodes)+sum(len(json.loads((f/"nodes.json").read_text())) for f in folders[:folders.index(folder)+1]),
            references=t_refs,definition_graph=t_graph['counts'],
            definition_findings={k:len(v) for k,v in t_graph['findings'].items()},
            fault_catalogue_entries=len(re.findall(r'^## M3-F\d{3}',block,re.M)))
    scheduled=json.loads((ROOT/'data/m2-corpus.json').read_text())
    inventory=json.loads((ROOT/'data/m2-inventory.json').read_text())
    joined_refs=json.loads((ROOT/'data/m2-references.json').read_text())
    result=dict(verified_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        lean_version=run(['lean','--version']).strip(),clean_build_exit_code=0,forbidden_proof_count=0,
        named_theorems=len(expected),axiom_audit='PASS: all dependencies are permitted standard axioms',
        axiom_dependencies=found,provision_instances=len(corpus),section_instances=sum(r['kind']=='section' for r in corpus),
        unique_sections=len({r['key'] for r in corpus if r['kind']=='section'}),
        internal_occurrences=len(refs['internal']),resolved_reference_edges=sum(len(r['target_keys']) for r in refs['internal']),
        external_occurrences=len(refs['external']),fault_catalogue_entries=faults,
        m2_inventory=inventory['counts'],m2_provision_instances=len(scheduled),
        joined_provision_instances=len(corpus)+len(scheduled),joined_references=joined_refs['counts'],
        completeness_theorem='CanadianLaw.ScheduledCoverage.' + ('section52_ab_full_document_coverage'
            if inventory['counts']['pending_documents'] == 0 else 'section52_ab_exact_closed_subset_coverage'),
        coverage_scope=f"M1 plus {inventory['counts']['additional_closed_documents']} source-closed additions; "
            f"{inventory['counts']['pending_documents']} pending documents explicitly excluded",
        m3_tranche1=dict(nodes={l:sum(n['language']==l for n in m3_nodes) for l in ('en','fr')},
            references=m3_refs,definition_graph=m3_graph['counts'],
            definition_findings={k:len(v) for k,v in m3_graph['findings'].items()},fault_catalogue_entries=m3_faults),
        m3_tranches=m3_tranches,
        pdf_sha256=hashlib.sha256(pdf.read_bytes()).hexdigest(),reproducibility='PASS')
    (OUT/'result.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='axiom_dependencies'},indent=2))


if __name__=='__main__':main()
