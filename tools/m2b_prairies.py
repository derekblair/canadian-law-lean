#!/usr/bin/env python3
"""Reproduce M2b Prairie source transcriptions and their qualified derivation.

No network access. Uses the pinned bilingual official RSC1985 Appendix II.
The text-layer column boundaries, page ranges and normalization corrections
are explicit and audited in M2B-PRAIRIES-SOURCE-REVIEW.md.
"""
from pathlib import Path
import collections
import hashlib
import json
import re
import subprocess
from xml.etree import ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
PDF='sources/m2/rsc-appendices-1985.pdf'
NS={'x':'http://www.w3.org/1999/xhtml'}
SPECS={
 'AlbertaAct1905':dict(row=12,stem='alberta',first=281,last=299,schedule=290,start=350,title={'en':'ALBERTA ACT','fr':"LOI SUR L’ALBERTA"}),
 'SaskatchewanAct1905':dict(row=13,stem='saskatchewan',first=301,last=317,schedule=310,start=350,title={'en':'SASKATCHEWAN ACT','fr':'LOI SUR LA SASKATCHEWAN'}),
}

def normalize(lines):
    result=''
    for line in lines:
        t=line['text'].strip()
        if result.endswith('-') and t:
            # Keep lexical hyphens in compounds, remove only line wrapping.
            keep=re.search(r'(?:North|north|South|south|Nord|nord|Sud|sud|half|Half|two|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|ninety-three|Lieutenant|lieutenant|Baie|Prince|Sainte|Saint|Last|Grand|Grande|Dernière|Saskatchewan-du|Saskatchewan|soixante|vingt|quatre|quatre-vingt|quatre-vingts|soixante-dix|quatre-vingt-dix|dix|trente|quarante|cinquante)-$', result)
            result=(result if keep else result[:-1])+t
        else:result+=' '+t
    result=re.sub(r'\s+',' ',result).strip()
    result=re.sub(r'(?<!\w)[1Il]\s*[1Il]\s*(th|es?)(?!\w)',lambda m:'11'+m[1],result)
    result=re.sub(r'(?<=\d) +(th|st|nd|rd|es?|er)\b',r'\1',result)
    result=re.sub(r'\bler\b','1er',result)
    return result


def extract(spec):
    dst=ROOT/'.work/m2b-prairies'/f"{spec['stem']}-bbox.html"
    dst.parent.mkdir(parents=True,exist_ok=True)
    # Scratch is a disposable output: every run derives it from the pinned PDF.
    subprocess.run(['pdftotext','-f',str(spec['first']),'-l',str(spec['last']),'-bbox-layout',str(ROOT/PDF),str(dst)],check=True)
    pages=ET.parse(dst).findall('.//x:page',NS)
    result={lang:{'body':[],'schedule':[],'marginals':[]} for lang in ['en','fr']}
    for i,page in enumerate(pages):
        pno=spec['first']+i;in_schedule=pno>=spec['schedule']
        for line in page.findall('.//x:line',NS):
            d={k:float(v) for k,v in line.attrib.items()}
            y=d['yMin'];x=d['xMin'];xmax=d['xMax'];h=d['yMax']-y
            if y<(spec['start'] if i==0 else 45) or y>640:continue
            # OCR sometimes combines body and marginal text and both columns.
            for lang in ['en','fr']:
                words=[w for w in line if ('en' if float(w.attrib['xMin'])<294 else 'fr')==lang]
                if not words:continue
                groups={'body':words} if in_schedule else {'body':[w for w in words if float(w.attrib['yMax'])-float(w.attrib['yMin'])>=8], 'marginals':[w for w in words if float(w.attrib['yMax'])-float(w.attrib['yMin'])<8]}
                for kind,ws in groups.items():
                    if not ws:continue
                    x=min(float(w.attrib['xMin']) for w in ws)
                    text=' '.join(w.text or '' for w in ws)
                    item={'page':pno,'y':y,'x':x,'height':h,'text':text}
                    if kind=='marginals':result[lang]['marginals'].append(item)
                    elif in_schedule or h>=8:result[lang]['schedule' if in_schedule else 'body'].append(item)
    for lang in result:
        for area in result[lang]:result[lang][area].sort(key=lambda d:(d['page'],d['y'],d['x']))
    return result


def sections(lines):
    chunks={'preamble':[]};current='preamble';expected=1
    for line in lines:
        m=re.match(r'^(\d+)\.\s+(.*)',line['text'])
        if m and int(m[1])==expected:
            current=m[1];expected+=1;chunks[current]=[];line={**line,'text':m[2]}
        chunks[current].append(line)
    assert expected==26,(expected, list(chunks))
    return chunks


def schedule_parts(lines):
    chunks={'schedule':[]};current='schedule';expected=1
    for line in lines:
        m=re.match(r'^\((\d+)\)\s*(.*)',line['text'])
        if m and int(m[1])==expected:
            current=m[1];expected+=1;chunks[current]=[];line={**line,'text':m[2]}
        chunks[current].append(line)
    assert expected==26,(expected, list(chunks))
    return chunks


def main():
    raws={}
    for act,spec in SPECS.items():
        raw=extract(spec)
        raws[act]={}
        for lang,areas in raw.items():
            chunks=sections(areas['body']);sched=schedule_parts(areas['schedule'])
            raws[act][lang]={'sections':{k:{'text':normalize(v),'source_pages':sorted({l['page'] for l in v})} for k,v in chunks.items()},'schedule':{k:{'text':normalize(v),'source_pages':sorted({l['page'] for l in v})} for k,v in sched.items()},'marginals':areas['marginals']}
        print(act,{l:(len(raws[act][l]['sections']),len(raws[act][l]['schedule'])) for l in ['en','fr']})
    (ROOT/'data/m2b/prairies-transcription.json').write_text(json.dumps(raws,ensure_ascii=False,indent=2)+'\n')



# Corrections are limited to visually checked text-layer errors. Original
# bilingual differences and printing defects are preserved, not translated away.
CORRECTIONS={
 ('AlbertaAct1905','en','sections','5'):{'terrnination':'termination'},
 ('AlbertaAct1905','en','sections','24'):{'Pacifie':'Pacific'},
 ('SaskatchewanAct1905','en','sections','2'):{'Wwince':'province'},
 ('SaskatchewanAct1905','en','sections','22'):{'liabilitics':'liabilities'},
 ('SaskatchewanAct1905','fr','sections','14'):{'inutatis':'mutatis'},
 ('SaskatchewanAct1905','fr','sections','17'):{'41) Rien':'«(1) Rien',"((lors de l'union»":"«lors de l'union»"},
 ('SaskatchewanAct1905','fr','schedule','13'):{'de Ja dite':'de la dite'},
 ('SaskatchewanAct1905','fr','schedule','20'):{'compre nant':'comprenant'},
 ('SaskatchewanAct1905','fr','schedule','21'):{'24e .et':'24e et'},
}

MARGINALS_EN={
 'preamble':'Preamble','1':'Short title','2':'Province of {province} formed; its boundaries',
 '3':'Constitution Acts, 1867 to 1886, to apply','4':'Representation in the Senate',
 '5':'Representation in the House of Commons','6':'Readjustment after next quinquennial census',
 '7':'Election of members of House of Commons','8':'Executive Council','9':'Seat of Government',
 '10':'Powers of Lieutenant Governor and Council','11':'Great Seal','12':'Legislature',
 '13':'Legislative Assembly','14':'Election of members of Assembly','15':'Writs for first election',
 '16':'Laws, courts and officers continued','17':'Education','18':'Subsidy to province',
 '19':'Annual payment to province','20':'Compensation to province for public lands',
 '21':'Property in lands, etc.','22':'Division of assets and liabilities between Saskatchewan and Alberta',
 '23':'Rights of H.B. Co.','24':'Provision as to C.P.R. Co.','25':'Commencement of Act',
 '6/2':'Subsequent readjustments','16/2':'Province may abolish Supreme Court of N.W.T.',
 '16/3':'As to certain corporations in N.W.T.','16/4':'As to joint-stock companies',
 '18/a':'For government','18/b':'In proportion to population','20/2':'Further compensation',
}
MARGINALS_FR={
 'preamble':'Préambule','1':'Titre abrégé','2':'Province {province} constituée; ses limites',
 '3':"S’appliquent les Lois constitutionnelles de 1867 à 1886",'4':'Représentation au Sénat',
 '5':'Représentation à la Chambre des Communes','6':'Réorganisation après le prochain recensement quinquennal',
 '7':'Élections des membres de la Chambre des Communes','8':'Le conseil exécutif','9':'Siège du gouvernement',
 '10':'Pouvoirs du Lieutenant-gouverneur et du Conseil','11':'Grand sceau','12':'Législature',
 '13':'Assemblée législative','14':"Élection des membres de l’Assemblée",'15':'Brefs pour la première élection',
 '16':'Conservation des lois, des tribunaux et des fonctionnaires','17':'Instruction publique','18':'Subside à la province',
 '19':'À fournir annuellement à la province','20':'Compensation à la province pour terres publiques',
 '21':'Les terres sont la propriété de la Couronne','22':"Division de l’actif et du passif entre l’Alberta et la Saskatchewan",
 '23':"Droits de la Cie de la Baie-de-Hudson",'24':'Disposition relative à la Cie du ch. de fer C. du P.',
 '25':'Entrée en vigueur','6/2':'Réorganisation subséquente','16/2':'La province peut abolir la cour suprême des territoires du N.-O.',
 '16/3':'Quant à certaines corporations dans le N.-O.','16/4':'Quant aux compagnies anonymes',
 '18/a':'Pour le Gouvernement','18/b':'En proportion de la population','20/2':'Compensation additionnelle',
}


def node(act,lang,path,text,kind='section',parent=None,pages=None,part='',marginal='',status='inForce',basis='',source=PDF,**extra):
    province='Alberta' if act=='AlbertaAct1905' else 'Saskatchewan'
    text=re.sub(r'\s+',' ',text).strip()
    return dict(key=act+'/'+ '/'.join(path),act=act,language=lang,path=path,kind=kind,
                part=part,marginal=marginal,status=status,text=text,
                sha256=hashlib.sha256(text.encode()).hexdigest(),source=source,
                parent=act+'/'+ '/'.join(parent) if parent else None,
                territorialQualification='Canada; '+province,
                statusBasis=basis or 'Unrepealed instrument text in the official bilingual RSC1985 reprint, checked against current Justice amendment table. inForce is an editorial text-status label, not a claim that every historical arrangement still operates.',
                source_pages=pages or [],anchor='',citations=[],endnotes=[],**extra)


def fragments(text,lang,key):
    """Split actual numbered subprovisions; quoted s93(1) stays in s17/1.

    Section17's unnumbered opening enacts a substitute for host s93(1),
    followed by its own (2) and (3); its first clause is addressable as17/1.
    """
    if key=='17':
        starts=list(re.finditer(r'\((2|3)\) (?=[A-ZÀ])',text))
        assert len(starts)==2,(key,lang,text)
        return [('1',text[:starts[0].start()].strip()),('2',text[starts[0].end():starts[1].start()].strip()),('3',text[starts[1].end():].strip())]
    if key in {'6','16','20'}:
        starts=list(re.finditer(r'\((\d+)\) ',text))
        count={'6':2,'16':4,'20':2}[key]
        assert [int(m[1]) for m in starts]==list(range(1,count+1)),(key,lang)
        return [(m[1],text[m.end():starts[i+1].start() if i+1<len(starts) else len(text)].strip()) for i,m in enumerate(starts)]
    return []


def paragraphs(text,lang):
    pattern=r'\(([ab])\) ' if lang=='en' else r'(?<!\w)([ab])\) '
    starts=list(re.finditer(pattern,text))
    assert [m[1] for m in starts]==['a','b'],(lang,text)
    return text[:starts[0].start()].strip(),[(m[1],text[m.end():starts[i+1].start() if i+1<len(starts) else len(text)].strip()) for i,m in enumerate(starts)]


def emit():
    main()
    raws=json.loads((ROOT/'data/m2b/prairies-transcription.json').read_text())
    corrections=[]
    for coord,replacements in CORRECTIONS.items():
        a,l,area,k=coord;text=raws[a][l][area][k]['text']
        for old,new in replacements.items():
            assert old in text,(coord,old)
            corrections.append(dict(act=a,language=l,area=area,key=k,old=old,new=new,source_pages=raws[a][l][area][k]['source_pages']))
            text=text.replace(old,new)
        raws[a][l][area][k]['text']=text
    # One recurring OCR substitution on p298's electoral-division heading.
    for a in raws:
        for l in raws[a]:
            for area in ['sections','schedule']:
                for k,entry in raws[a][l][area].items():
                    if 'fdllows' in entry['text']:
                        corrections.append(dict(act=a,language=l,area=area,key=k,old='fdllows',new='follows',source_pages=entry['source_pages']))
                        entry['text']=entry['text'].replace('fdllows','follows')
    package=json.loads((ROOT/'data/m2b/prairies-source-decisions.json').read_text())
    for doc in package['documents']:
        act=doc['act']
        if act not in SPECS:continue
        spec=SPECS[act];province=spec['stem'].capitalize();provisions=[]
        for lang in ['en','fr']:
            root=node(act,lang,['act'],spec['title'][lang],kind='act',pages=[spec['first']])
            provisions.append(root)
            long=('An Act to establish and provide for the Government of the Province of '+province) if lang=='en' else ("Loi à l’effet d’établir la province "+("d’Alberta" if province=='Alberta' else 'de la Saskatchewan')+' et de pourvoir à son gouvernement')
            provisions.append(node(act,lang,['longTitle'],long,kind='longTitle',parent=['act'],pages=[spec['first']]))
            marginal_map=MARGINALS_EN if lang=='en' else MARGINALS_FR
            for k,item in raws[act][lang]['sections'].items():
                text=item['text'];status='inForce';basis=''
                if k in {'4','5','7','13','14','15','25'}:
                    status='spent';basis={
                      '4':'Historical four-member Senate starting arrangement; CA1915 and present CA1867 s22 give six. Spent here describes the starting arrangement, not repeal of instrument text.',
                      '5':'Transitional representation until the first readjustment after provincial entry; historical1903 districts are not current federal ridings.',
                      '7':'Initial election-law continuity pending later federal legislation; spent is editorial classification of the initial arrangement, not formal repeal.',
                      '13':'Initial25-member Assembly and1905 electoral Schedule, expressly conditional on later provincial legislation; not current seats or boundaries.',
                      '14':'Initial election-law continuity subject to later provincial determination; not current provincial election procedure.',
                      '15':'Direction for first Assembly election within six months of1905 commencement; completed historical step.',
                      '25':'Commencement on1905-09-01; completed temporal trigger, not repeal.',
                    }[k]
                if k=='18':basis='Unrepealed instrument text; later CA1907 s1 substitutes grants. These1905 amounts are historical provenance, not an assertion of present federal payments.'
                if k in {'20','21'}:basis='Unrepealed instrument text, subject to CA1930 s1 and the scheduled natural-resources agreement with force notwithstanding earlier Canadian Acts. Original wording is not an assertion of present federal ownership or present payment amounts.'
                marginal=marginal_map.get(k,'').format(province=province if lang=='en' else ("d’Alberta" if province=='Alberta' else 'de la Saskatchewan'))
                if lang=='fr' and act=='SaskatchewanAct1905':
                    marginal={'18':'Subsides à la province','21':'Propriété des terres, etc.','22':"Division de l’actif et du passif entre la Saskatchewan et l’Alberta"}.get(k,marginal)
                kind='preamble' if k=='preamble' else 'section'
                if act=='SaskatchewanAct1905' and k=='24':
                    text='Section 24 of the Saskatchewan Act is repealed.' if lang=='en' else 'L’article 24 de la Loi sur la Saskatchewan est abrogé.'
                    status='repealed';basis='SI/2022-25 Schedule s1 repeals s24; s2 deems the repeal made on1966-08-29, retroactive to that date. Node carries the exact authoritative repeal sentence, not obsolete exemption wording.'
                    provisions.append(node(act,lang,[k],text,kind=kind,parent=['act'],marginal=marginal,status=status,basis=basis,source=f'sources/m2b/prairies/saskatchewan-2022-{lang}.html',repeal_effective_date='1966-08-29',historical_text=item['text'],historical_source=PDF,historical_source_pages=item['source_pages']))
                    continue
                subs=fragments(text,lang,k)
                # Section headers with subsections own only introduction text;
                # each character of substantive text belongs to one leaf.
                parent_text='' if subs else text
                if k=='18':parent_text,pars=paragraphs(text,lang)
                provisions.append(node(act,lang,[k],parent_text,kind=kind,parent=['act'],pages=item['source_pages'],marginal=marginal,status=status,basis=basis))
                for sub,subtext in subs:
                    substatus=status;subbasis=basis;submargin=marginal_map.get(k+'/'+sub,'')
                    if k=='6' and sub=='1':substatus='spent';subbasis='First quinquennial readjustment after1905; its65-seat Quebec benchmark is historical and is not today’s redistribution formula.'
                    if k=='20' and sub=='2':substatus='spent';subbasis='Additional public-building allowance expressly limited to five years after1905 commencement.'
                    if k=='16' and sub=='4':subtext,subpars=paragraphs(subtext,lang)
                    provisions.append(node(act,lang,[k,sub],subtext,kind='subsection',parent=[k],pages=item['source_pages'],marginal=submargin,status=substatus,basis=subbasis))
                    if k=='16' and sub=='4':
                        for letter,pt in subpars:provisions.append(node(act,lang,[k,sub,letter],pt,kind='paragraph',parent=[k,sub],pages=item['source_pages'],status=substatus,basis=subbasis))
                if k=='18':
                    for letter,pt in pars:provisions.append(node(act,lang,[k,letter],pt,kind='paragraph',parent=[k],pages=item['source_pages'],marginal=marginal_map.get(k+'/'+letter,''),status=status,basis=basis))
            for k,item in raws[act][lang]['schedule'].items():
                path=['schedule'] if k=='schedule' else ['schedule',k]
                provisions.append(node(act,lang,path,item['text'],kind='schedule' if k=='schedule' else 'scheduleParagraph',parent=['act'] if k=='schedule' else ['schedule'],pages=item['source_pages'],part='Schedule' if lang=='en' else 'Annexe',status='spent',basis='Complete original1905 electoral Schedule, incorporated by s13 until later provincial provision. Spent is editorial classification of the founding districts, not a claim of textual repeal. Land-survey section and township numbers are cadastral coordinates, not statutory cross-references.',reference_extraction_scope='Cadastral survey descriptions; section/township/range numbers are not statutory cross-references.',reference_exclusions=[{'pattern':r'\bsections?\b(?!\s+13\))' if k=='schedule' else r'\b(?:sections?|parts?)\b','reason':'Reviewed land-survey section or geographic part within the complete1905 electoral description; not a numbered statutory provision.'}]))
        doc['derived_provisions']=provisions;doc['closure_state']='closed';doc['missing_links']=[]
        doc['source_chain_verdict']='closed';doc.pop('source_stage',None)
        doc['representation']='DERIVED consolidation'
        doc['source_pages']=list(range(spec['first'],spec['last']+1))
        doc['source_method']='Official bilingual RSC1985 text layer separated by word coordinates and type size, read against all36 rendered source pages. Whitespace and line-end hyphenation normalized; explicit visual OCR corrections recorded in data/m2b/prairies-corrections.json. Original bilingual differences are preserved.'
        doc['closure_basis']='Complete bilingual founding-instrument text and electoral Schedule; current Justice amendment table checked. CA1982 name modernization retained; Saskatchewan s24 authoritative2022 repeal applied where relevant. Later independent constitutional rules, provincial arrangements, and resource agreements qualify operation without being silently substituted into unamended founding text.'
        doc['current_effect_qualification']='No assertion of present Assembly sizes, electoral geography, Senate starting numbers, grants, or ownership follows from retention of the historical conditional instrument wording. Status labels are editorial: unrepealed text inForce; initial or time-limited arrangements spent; explicit Saskatchewan s24 repeal repealed.'
        doc['language_position']='Authentic enacted Canadian English and French, from official RSC1985 AppendixII. No French Constitutional Drafting Committee rewrite.'
        if act=='SaskatchewanAct1905':doc['language_position']+=' Both authoritative languages of Saskatchewan2022 amendment applied.'
        doc['language_position_evidence']={'included':['en','fr'],'basis':doc['language_position']}
        for step in doc['amendment_chain']:
            if step['provision'].startswith('RSC1985 Appendix II'):
                step['effect']='Complete authentic bilingual founding text and electoral Schedule transcribed and reviewed; later operative qualifications and explicit amendments are integrated below.'
            if step['source']=='sources/m2/saskatchewan-2022.html':
                step['effect']='Repeals Saskatchewan Act s24 retroactively to1966-08-29; exact authoritative English and French repeal text integrated from the paired M2b sources.'
        doc['counts']={'nodes':len(provisions),'sections':sum(p['kind']=='section' for p in provisions),'by_language':dict(collections.Counter(p['language'] for p in provisions)),'by_status':dict(collections.Counter(p['status'] for p in provisions))}
        # CA1907's existing derived package points to its exact original evidence.
        base_package=json.loads((ROOT/'data/m2/uk-simple.json').read_text())
        for source_doc in base_package['documents']:
            if source_doc['act']=='CA1907':
                doc['source_files']=list(dict.fromkeys(doc['source_files']+source_doc['source_files']))
                doc['amendment_chain'].append({'source':source_doc['source_files'][0],'provision':'CA1907 s1','effect':'Later substituted grants operate independently; do not assert1905 s18 amounts are current payments.'})
                break
        assert len({(p['key'],p['language']) for p in provisions})==len(provisions)
    package['status']='M2b author-derived package: Alberta and Saskatchewan closed; Manitoba remains pending at documented source-chain gaps.'
    (ROOT/'data/m2b/prairies.json').write_text(json.dumps(package,ensure_ascii=False,indent=2)+'\n')
    (ROOT/'data/m2b/prairies-corrections.json').write_text(json.dumps({'normalization':'Whitespace; line-end hyphenation (lexical compound hyphens preserved); OCR I/l versus1 in printed11th/11e ordinals and ordinal spacing normalized after visual review. Margin type-size and coordinate separation excludes notes from body.','corrections':corrections},ensure_ascii=False,indent=2)+'\n')
    for d in package['documents']:print(d['act'],d['closure_state'],len(d.get('derived_provisions',[])))

if __name__=='__main__':emit()
