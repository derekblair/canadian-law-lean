#!/usr/bin/env python3
"""Assemble audited document packages; pending identities never create nodes."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
GROUPS = ['repealed', 'uk-simple', 'canadian-small', 'other', 'complex']


def main():
    inventory = json.loads((ROOT / 'data/m2-inventory.json').read_text())
    tags = json.loads((ROOT / 'data/m2-act-tags.json').read_text())
    packages = {}
    for group in GROUPS:
        path = ROOT / f'data/m2/{group}.json'
        if path.exists():
            for doc in json.loads(path.read_text())['documents']:
                item = doc['schedule_item']
                assert item not in packages, ('Duplicate document owner', item)
                packages[item] = doc
    corpus = []
    docs = []
    for old in inventory['documents']:
        number = old['schedule_item']
        act = tags[str(number)]['act']
        frozen = {k: old[k] for k in ['schedule_item', 'column_i_act_affected',
            'column_ii_amendment', 'column_iii_new_name', 'inventory_source',
            'original_enactment_languages', 'whole_act_repeal_in_schedule']}
        if number == 1:
            doc = dict(frozen, act=act, closure_state='m1', missing_links=[],
                source_files=['sources/semantics/61997ed1.html'],
                language_position='M1 English original; see PIN-MANIFEST.md for later bilingual-amendment limits',
                amendment_chain=[], derived_provisions=[])
        elif number in packages:
            doc = {**frozen, **packages[number]}
            assert doc['act'] == act, ('Act tag drift', number)
        else:
            doc = dict(frozen, act=act, closure_state='pending',
                missing_links=['Document package not yet supplied by its source-audit lane.'],
                source_files=['sources/m2/rsc-appendices-1985.pdf'],
                language_position='Original languages recorded; current authoritative-text closure pending',
                amendment_chain=[], derived_provisions=[])
        assert doc['closure_state'] in ['m1','closed','pending']
        if isinstance(doc['language_position'], dict):
            position = doc['language_position']
            doc['language_position_evidence'] = position
            doc['language_position'] = ' '.join(position.get(k, '') for k in ['scope', 'basis']).strip()
        rows = doc.pop('derived_provisions')
        if doc['closure_state'] == 'pending':
            assert doc['missing_links'] and not rows, ('Pending document supplied corpus rows', number)
        elif doc['closure_state'] == 'closed':
            assert rows and not doc['missing_links'], ('Closed document lacks data or has gaps', number)
            assert all(row['act'] == act for row in rows)
            for row in rows:
                for field, default in [('anchor',''), ('citations',[]), ('endnotes',[])]:
                    row.setdefault(field, default)
                assert row['sha256'] == sha256(row['text'].encode()).hexdigest()
                assert (ROOT / row['source']).exists(), row['source']
            corpus.extend(rows)
        for source in doc['source_files']:
            assert (ROOT / source).is_file(), source
        for event in doc['amendment_chain']:
            assert (ROOT / event['source']).is_file(), event
        if doc.get('chain_closure_basis') and not doc.get('closure_basis'):
            doc['closure_basis'] = doc['chain_closure_basis']
        doc['representation'] = 'M1' if number == 1 else 'DERIVED consolidation' if rows else 'PENDING; no formal provision nodes'
        doc['counts'] = dict(nodes=len(rows), sections=sum(p['kind']=='section' for p in rows),
            by_status=dict(sorted(Counter(p['status'] for p in rows).items())),
            by_language=dict(sorted(Counter(p['language'] for p in rows).items()))) if rows else None
        if rows:
            folder = ROOT / 'sources/derived/m2'
            folder.mkdir(parents=True, exist_ok=True)
            lines = [f'# DERIVED consolidation — {act}', '',
                'Audited project transformation of official source evidence. This is not a Justice Laws consolidation.', '',
                f'Schedule row: {number}. Exact source name: {frozen["column_i_act_affected"]}.', '',
                'Language position: '+doc['language_position'], '', '## Source chain', '']
            lines += ['- '+json.dumps(event,ensure_ascii=False) for event in doc['amendment_chain']]
            lines += ['', '## Provision nodes', '']
            for row in rows:
                lines += [f'### {row["key"]} ({row["language"]}; {row["status"]})', '',
                    row['text'], '', f'Source: `{row["source"]}`. Text SHA-256: `{row["sha256"]}`.', '',
                    'Status basis: '+row['statusBasis'], '']
            target = folder / (act+'.md')
            target.write_text('\n'.join(lines))
            doc['derived_snapshot'] = str(target.relative_to(ROOT))
            doc['derived_snapshot_sha256'] = sha256(target.read_bytes()).hexdigest()
        docs.append(doc)
    inventory.update(status='AUTHORIZED DERIVED consolidations; completeness restricted to closed documents',
        source_method='2026-12-09 BOSSMAN option 2; official bases plus individually provenanced amendment/repeal chains',
        documents=docs)
    closed = [d for d in docs if d['closure_state']=='closed']
    pending = [d for d in docs if d['closure_state']=='pending']
    inventory['counts'] = dict(schedule_rows=30, m1_schedule_documents=1,
        additional_closed_documents=len(closed), pending_documents=len(pending),
        included_document_identities=3+len(closed), m2_nodes=len(corpus), joined_nodes=889+len(corpus))
    (ROOT / 'data/m2-inventory.json').write_text(json.dumps(inventory,ensure_ascii=False,indent=2)+'\n')
    (ROOT / 'data/m2-corpus.json').write_text(json.dumps(corpus,ensure_ascii=False,indent=2)+'\n')
    lines = ['# M2 pin manifest — DERIVED consolidations', '',
        'Authorized 2026-12-09 by the owner’s BOSSMAN steer. Every schedule name is frozen',
        'from the Justice Laws schedule; full normalized amendment columns are in `data/m2-inventory.json`.',
        'Raw source URL, retrieval timestamp and SHA-256 are in `sources/MANIFEST.json`.',
        'Derived documents are explicitly labelled; none is presented as a Justice Laws current consolidation.', '',
        f'**{len(closed)} additional documents closed; {len(pending)} pending; {len(corpus)} M2 nodes; {889+len(corpus)} joined nodes.**',
        'M1 supplies CA1867 (schedule row 1), Canada Act 1982 and CA1982. Counts include structural nodes.',
        'Completeness means M1 plus the closed subset only. Source closure is an external editorial audit, not a theorem of legal interpretation.', '',
        'Original Canadian enactments require authentic French bases. UK French translations are excluded;',
        'separately enacted French amendments, where represented, are expressly identified as limited slices.', '',
        '## All thirty schedule documents', '',
        '| Row | Exact Column I name | New name | State | EN / FR nodes | In force / repealed / spent |',
        '|---:|---|---|---|---|---|']
    for d in docs:
        c=d['counts']
        langs=' / '.join(str(c['by_language'].get(x,0)) for x in ['en','fr']) if c else 'M1: 429 / 0' if d['closure_state']=='m1' else 'Pending'
        statuses=' / '.join(str(c['by_status'].get(x,0)) for x in ['inForce','repealed','spent']) if c else 'M1: 276 / 12 / 141' if d['closure_state']=='m1' else 'Pending'
        lines.append(f'| {d["schedule_item"]} | {d["column_i_act_affected"]} | {d["column_iii_new_name"] or "(blank: repealed)"} | {d["closure_state"]} | {langs} | {statuses} |')
    lines += ['', '## Per-document authority, closure and pending links', '']
    for d in docs:
        lines += [f'### {d["schedule_item"]}. {d["act"]}', '', d['language_position'], '']
        if d.get('closure_basis'): lines += [d['closure_basis'], '']
        lines += ['- '+x for x in d['missing_links']]
        lines += ['Sources: '+', '.join('`'+s+'`' for s in d['source_files']), '']
        if d.get('derived_snapshot'):lines += ['Derived snapshot: `'+d['derived_snapshot']+'`.', '']
    lines += ['Reproduce offline: run the document-package generators, then `python3 tools/assemble_m2.py`.', '']
    (ROOT/'PIN-MANIFEST-M2.md').write_text('\n'.join(lines))
    print(json.dumps(inventory['counts']))


if __name__=='__main__': main()
