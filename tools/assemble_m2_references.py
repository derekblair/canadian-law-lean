#!/usr/bin/env python3
"""Join reviewed M1 edges, schedule promotions and reviewed new-document edges."""
from collections import Counter
from pathlib import Path
import copy
import json
import re

ROOT=Path(__file__).resolve().parents[1]
# These are references to the amending 1977 statute, not to the row's scheduled Act.
PROVENANCE={'E0128','E0134','E0244','E0245','E0251','E0252'}


def main():
    corpus=json.loads((ROOT/'data/corpus.json').read_text())+json.loads((ROOT/'data/m2-corpus.json').read_text())
    lookup={(r['language'],r['key']):r for r in corpus}
    docs={d['schedule_item']:d for d in json.loads((ROOT/'data/m2-inventory.json').read_text())['documents']}
    m1=json.loads((ROOT/'data/references.json').read_text())
    internal=copy.deepcopy(m1['internal']); external=[]; promoted=[]
    for original in m1['external']:
        r=copy.deepcopy(original)
        match=re.match(r'CA1982/schedule/(\d+)(?:/|$)',r['source_key'])
        if not match:
            r['reason']='Outside individually scheduled document references; original M1 classification retained.'
            external.append(r);continue
        doc=docs[int(match[1])]
        if r['id'] in PROVENANCE:
            r['kind']='statute'
            r['reason']='1976-77 c28 amendment provenance (s38(1) or s31); not a provision of the scheduled document.'
            external.append(r);continue
        if doc['closure_state']=='pending':
            r['reason']='Pending document excluded: '+'; '.join(doc['missing_links'])
            r['pending_act']=doc['act']
            external.append(r);continue
        target=doc['act']+'/act'
        if r['kind']=='scheduledProvision':
            numbered=re.search(r'\b(?:section|subsection|article|paragraphe)\s+(\d+(?:\([\da-z]+\))*)',r['quote'],re.I)
            if numbered:
                target=doc['act']+'/'+'/'.join(re.findall(r'\d+|[a-z]+',numbered[1]))
            elif re.search(r'This Part|présente partie',r['quote'],re.I):
                target=doc['act']+'/part/I'
            elif not re.search(r'This Act|présente loi',r['quote'],re.I):
                raise ValueError(('Unreviewed schedule form',r))
        language=r['language'] if (r['language'],target) in lookup else 'en'
        assert (language,target) in lookup, ('Closed target missing',r['id'],target)
        node=lookup[language,target]
        r.update(id='P_'+r['id'],form='schedule-row-context',target_keys=[target],target_languages=[language],
            target_statuses=[node['status']],target_territorial_qualifications=[node['territorialQualification']],
            authority_note='The schedule row identifies the affected instrument. Target language follows available authoritative text; English fallback is explicit and asserts no authoritative French counterpart.')
        if 'repealed' in r['quote'].lower() or 'abrogée' in r['quote'].lower():
            r['form']='schedule-row-repeal-context'
        promoted.append(r)
    internal+=promoted
    path=ROOT/'data/m2/new-references.json'
    new=json.loads(path.read_text())
    for r in new['external']:
        r['reason']=r.get('unresolved_reason',r.get('review_reason',r['target_label']))
    internal+=new['internal'];external+=new['external']
    ids=set()
    for r in internal:
        assert r['id'] not in ids,r['id'];ids.add(r['id'])
        source=lookup[r['language'],r['source_key']]
        assert source['text'][r['start']:r['end']]==r['quote'],r
        for key,lang,status,territory in zip(r['target_keys'],r['target_languages'],
                r['target_statuses'],r['target_territorial_qualifications'],strict=True):
            target_node=lookup[lang,key]
            assert target_node['status']==status,r
            assert target_node['territorialQualification']==territory,r
    for r in external:
        source=lookup[r['language'],r['source_key']]
        assert source['text'][r['start']:r['end']]==r['quote'],r
    counts=dict(m1_edges=sum(len(r['target_keys']) for r in m1['internal']),
        promoted_m1_occurrences=len(promoted), new_occurrences=len(new['internal']),
        new_edges=sum(len(r['target_keys']) for r in new['internal']),
        joined_occurrences=len(internal),joined_edges=sum(len(r['target_keys']) for r in internal),
        external_occurrences=len(external),pending_document_mentions=sum('pending_act' in r or r['kind'].startswith('pendingScheduled') for r in external),
        target_statuses=dict(Counter(s for r in internal for s in r['target_statuses'])))
    result=dict(scope='M1 plus audited closed scheduled documents; extracted occurrences only',
        counts=counts,internal=internal,external=external,new_review=new.get('review',[]),
        limitations='Kernel checks coordinates and recorded target statuses. Python checks spans. Human review supplies reference meaning and source closure. No claim of exhaustive natural-language extraction.')
    (ROOT/'data/m2-references.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    lines=['# Joined reference review','',json.dumps(counts,indent=2),'',
        result['limitations'],'','M1 schedule mentions are promoted using their frozen schedule row, never title similarity.',
        'French references may resolve to English-only authoritative nodes; this does not make the French translation law.',
        'The six1977 provenance occurrences remain external. Collective constitutional labels remain collective.',
        'New-document extraction and exclusions are in `data/m2/new-references.json`.',
        'Target territorial qualifications are preserved in each kernel-checked edge. Foreign-context Westminster references resolve to the Canadian-view coordinate and assert no foreign repeal.',
        '', '## All retained external or pending occurrences','',
        '| ID | Source | Type | Quote | Reason |','|---|---|---|---|---|']
    for r in external:
        values=[r['id'],r['source_key']+' ('+r['language']+')',r['kind'],r['quote'],r.get('reason',r.get('target_label',''))]
        lines.append('| '+' | '.join(v.replace('|','&#124;').replace('\n',' ') for v in values)+' |')
    (ROOT/'M2-REFERENCE-REVIEW.md').write_text('\n'.join(lines)+'\n')
    print(json.dumps(counts))

if __name__=='__main__':main()
