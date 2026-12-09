#!/usr/bin/env python3
"""Reproduce M2b union-Order packages from audited local source/transcription data."""
from pathlib import Path
import json, hashlib
ROOT=Path(__file__).resolve().parents[1]
RSC='sources/m2/rsc-appendices-1985.pdf'
PREFIX='sources/m2b/union-orders/'

def documents():
    old=json.loads((ROOT/'data/m2/complex.json').read_text())['documents']
    docs=[]
    for d0 in old:
        row=d0['schedule_item']
        if row not in (3,4,6):continue
        d=dict(d0)
        d['source_stage']='chain ready; full provision transcription pending' if row in (3,4) else 'complete original available; official bilingual 1994 amendment source chain remains open'
        d['source_audit_date']='2026-12-09'
        if row==3:
            d['missing_links']=['Full provision transcription and audit of the Order, fifteen conditions and Schedules A–C, including the complete post/acreage table, remain to be integrated. The official RSC1985 base and current CA1982 renaming chain are pinned; no direct textual amendment was identified.']
            d['closure_basis']='RSC1985 Appendix II No.9 supplies the complete instrument. CA1982 s53(2) and schedule item3 rename it. Later territorial constitutions/boundary instruments operate separately and are not textual substitutions of the 1870 Order. Status inForce means unrepealed instrument text, not a judicial finding that each historic condition is presently executory.'
        elif row==4:
            d['missing_links']=['Full provision transcription and audit of the Order, first-election districts, fourteen Terms and the complete scheduled address remain to be integrated.']
            d['closure_basis']='RSC1985 Appendix II No.10 supplies the complete Order and scheduled address. CA1907 s1 substitutes grants independently rather than directing a textual replacement of Term3; CA1930 s1 and Schedule(4) transfer the railway lands independently, and paragraph24 expressly continues the Term11 annual subsidy. Original wording is retained with scoped historical-operation qualifications; no current claim that the 1871 grant or representation amounts govern today.'
            d['amendment_chain'] += [dict(source=RSC,provision='Appendix II No.22, CA1907 s1(4)',effect='Independent substitution of support grants; retained Term3 text is historical in operation, not current grant arithmetic.'),dict(source=RSC,provision='Appendix II No.26, CA1930 s1 and Schedule(4) paragraphs1,24,26–27, PDF pp333,365–370',effect='Separate agreement transfers railway lands; paragraph24 expressly continues the Term11 annual subsidy. Does not purport to replace the wording of Term11.')]
        else:
            d['source_files'] += [PREFIX+'pei1994-gazette-secondary.pdf', PREFIX+'confederation-bridge.html']
            if (ROOT/(PREFIX+'confederation-bridge-fr.html')).exists():d['source_files'].append(PREFIX+'confederation-bridge-fr.html')
            d['missing_links']=['Officially hosted complete bilingual text of SI/94-50 (Canada Gazette Part II vol128 no9, 4 May1994, pp2021–2022) remains unpinned. The complete printed bilingual Gazette scan is pinned from PrimaryDocuments, a secondary host, and the official TableP identifies SI/94-50. Official Intergovernmental Affairs summaries corroborate the fixed-crossing clause but do not reproduce the complete proclamation/toll clause; they do not close the missing promulgated-source link. Justice fulltext/PDF endpoints fail; LAC pre1998 record access returns403. No node is promoted on this weaker chain.']
            d['amendment_chain'] += [dict(source=RSC,provision='Appendix II No.22, CA1907 s1(4)',effect='Independent substitution of provincial support grants; no replacement instruction for the 1873 wording.'),dict(source=PREFIX+'pei1994-gazette-secondary.pdf',provision='Printed Gazette pp2021–2022; SI/TR/94-50',effect='Secondary-host copy locates the complete bilingual addition, including permission for tolls and private operation; not accepted as the missing official-host source.'),dict(source=PREFIX+'confederation-bridge.html',provision='Intergovernmental Affairs: constitutional amendment before Confederation Bridge',effect='Official historical account independently quotes the English fixed-crossing clause; not the whole proclamation.')]
            d['source_access_qualification']='The secondary-host Gazette scan is evidence of the precise missing source, not an official consolidation. SI/94-45 appearing in some secondary citations is contradicted by the printed SI/TR/94-50 heading and current TableP.'
        source=ROOT/f'data/m2b/union-orders-{row}-transcription.json'
        if source.exists():
            nodes=json.loads(source.read_text())
            for n in nodes:
                n['sha256']=hashlib.sha256(n['text'].encode()).hexdigest()
            d.update(closure_state='closed',missing_links=[],derived_provisions=nodes,source_stage='complete source chain and provision transcription audited')
            d['base_census']['scope']='Complete printed English instrument audited, including schedules, addresses and explicit official-reprint repetition pointers. No authoritative French original is asserted.'
            d['source_method']='DERIVED from official RSC1985 reprint and official current renaming/status chain. English-column transcription reviewed against rendered pages; line-wrap hyphens and whitespace normalized, OCR corrections reviewed. Table columns are explicitly labelled linearizations. Source editorial repetition pointers are retained and linked to the included unique text.'
            d['amendment_chain'][0]['effect']='Complete official English base transcribed and visually audited; historical original directions are status-qualified rather than treated as current grant, representation or title rules.'
            d['counts']={lang:sum(n['language']==lang for n in nodes) for lang in sorted({n['language'] for n in nodes})}
            if row==6:
                d['source_files'].append(PREFIX+'pei1994-house-adopted-resolution.pdf')
                d['closure_basis']='DERIVED current text: complete official RSC1985 English base; CA1982 bilingual renaming; exact bilingual SI94-50 inserted operative words in the official adopted House resolution of16February1994 (Journals23,p163), with promulgated identity independently recorded by current official Justice TableP and wording compared to the complete printed Gazette scan from a labelled secondary host. No official-host proclamation scan was obtained. This is an editorial source-chain judgment, not a claim that the House resolution alone promulgated the amendment.'
                d['source_access_qualification']='Complete bilingual adopted wording is official-hosted and pinned. The promulgated Gazette scan is secondary-hosted; its English toll-clause terminal semicolon is retained and disclosed because the adopted resolution prints a period. The official French historical summary substitutes annexe for enacted cédule and is not the transcription source.'
                d['language_position']={'included':['en','fr'],'scope':'Complete1873 English base; French limited to the authoritative1982 scheduled name and the two1994 enacted amendment clauses.','basis':'The Imperial original French translation is not authoritative. SI94-50 was enacted bilingually; the retained authentic French clauses are official adopted wording checked against the printed bilingual Gazette, not an assistant translation. English is the explicit target witness for references to original schedule text.'}
                d['base_census']['scope']='Complete English Order and scheduled addresses/15 unnumbered terms and12 service items, plus both1994 inserted clauses in English and French; official-reprint repetition pointers retained. French name is a structural identity node, not a full translated base.'
                d['amendment_chain'] += [dict(source=PREFIX+'pei1994-house-adopted-resolution.pdf',provision='House of Commons Journals23,16February1994,p163 (PDFp3), adopted resolution schedule1–2',effect='Complete official bilingual insertion wording and insertion point, including tolls/private operation. Word-for-word comparison with the Gazette; preserve disclosed Gazette semicolon instead of House English terminal period.'),dict(source='sources/m2/public-statutes-p.html',provision='Prince Edward Island Terms of Union amendment entry SI/94-50',effect='Current official table independently identifies the promulgated amendment; distinct from proof of adopted text.')]
                d['amendment_chain'][3]['effect']='Secondary-host complete Gazette scan confirms exact enacted bilingual words, insertion point, promulgation date and SI/TR94-50 identity. Retained as comparison evidence, not mislabelled official-host source.'
        docs.append(d)
    return docs

def main():
    out=dict(status='M2b union-Order source audit; derived text only for completely integrated documents',documents=documents())
    (ROOT/'data/m2b/union-orders.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print([(d['schedule_item'],d['closure_state'],len(d['derived_provisions'])) for d in out['documents']])
if __name__=='__main__':main()
