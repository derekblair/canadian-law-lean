#!/usr/bin/env python3
"""Reproducible finite fault-hunt observations, not legislative defect judgments."""
from pathlib import Path
from collections import Counter
import json

ROOT=Path(__file__).resolve().parents[1]

def main():
    nodes=json.loads((ROOT/'data/corpus.json').read_text())+json.loads((ROOT/'data/m2-corpus.json').read_text())
    lookup={(p['language'],p['key']):p for p in nodes}
    refs=json.loads((ROOT/'data/m2-references.json').read_text())
    special=[]
    for r in refs['internal']:
        for key,lang,status in zip(r['target_keys'],r['target_languages'],r['target_statuses'],strict=True):
            if status in ['repealed','spent']:
                source=lookup[r['language'],r['source_key']]
                special.append(dict(occurrence=r['id'],source=r['source_key'],source_language=r['language'],
                    source_status=source['status'],quote=r['quote'],target=key,target_language=lang,target_status=status,
                    target_status_basis=lookup[lang,key]['statusBasis'],
                    target_territorial_qualification=lookup[lang,key]['territorialQualification']))
    counts=Counter((p['language'],p['key']) for p in nodes)
    duplicates=[list(k) for k,v in counts.items() if v>1]
    missing_parents=[p['key'] for p in nodes if p['parent'] and (p['language'],p['parent']) not in lookup]
    inv=json.loads((ROOT/'data/m2-inventory.json').read_text())
    pending=[d['act'] for d in inv['documents'] if d['closure_state']=='pending']
    leakage=[p['key'] for p in nodes if p['act'] in pending]
    assert not duplicates and not missing_parents and not leakage
    result=dict(scope='Finite joined corpus and extracted references only',
        duplicates=duplicates,missing_parents=missing_parents,pending_node_leakage=leakage,
        reference_status_counts=dict(Counter(r['target_status'] for r in special)),
        references_to_marked_targets=special,pending_documents=pending,
        interpretation='References to repeal/spent markers often record repeal or amendment history; they are not automatically legal defects. Status labels are editorial source-specific classifications; qualifications remain attached.')
    (ROOT/'data/m2-faults.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    lines=['# Joined finite fault-hunt details','',result['interpretation'],'',
        f'Duplicate coordinates: {len(duplicates)}. Missing parents: {len(missing_parents)}. Pending-node leakage: {len(leakage)}.',
        'Marked target edges: '+json.dumps(result['reference_status_counts'])+'.','',
        'Westminster s4 and s7(1) repeal is Canada-only. Foreign/conditional references resolve to this Canadian-view coordinate; they make no claim of repeal in Australia, New Zealand or historical Newfoundland.', '',
        '| Occurrence | Source (language; status) | Target (language; status) | Quote | Territorial qualification |','|---|---|---|---|---|']
    for r in special:
        lines.append(f'| {r["occurrence"]} | {r["source"]} ({r["source_language"]}; {r["source_status"]}) | {r["target"]} ({r["target_language"]}; {r["target_status"]}) | '+r['quote'].replace('|','&#124;')+' | '+r['target_territorial_qualification'].replace('|','&#124;')+' |')
    (ROOT/'M2-FAULT-DETAILS.md').write_text('\n'.join(lines)+'\n')
    print('Marked targets:',result['reference_status_counts'],'; coordinate/parent/exclusion checks pass.')

if __name__=='__main__':main()
