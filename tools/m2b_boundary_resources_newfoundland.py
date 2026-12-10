#!/usr/bin/env python3
"""Reproduce M2b boundary/resources/Newfoundland nodes from pinned evidence.

UK English original text and Canadian enacted bilingual slices are kept distinct.
XML supplies structural divisions; no live requests, PDF OCR, or implicit updating
occurs during regeneration. Later transformations are explicit and auditable.
"""
from pathlib import Path
from collections import Counter, defaultdict
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from html_tree import norm

ROOT = Path(__file__).resolve().parents[1]
BASE = 'sources/m2b/boundary-resources-newfoundland/'
RSC = 'sources/m2/rsc-appendices-1985.pdf'
S1982 = 'sources/semantics/61997ed1.html'
F1982 = 'sources/justice/fra-fulltext.html'
OUT = ROOT/'data/m2b/boundary-resources-newfoundland.json'


def xml(path):
    r = ET.parse(ROOT/path).getroot()
    for e in r.iter(): e.tag = e.tag.split('}')[-1]
    return r


def text(e):
    if e is None: return ''
    return norm(' '.join(e.itertext()))


def inline(e):
    """Source text, excluding explicitly editorial footnote reference markers."""
    if e is None: return ''
    def rec(x):
        if x.tag in {'FootnoteRef', 'Footnote', 'HistoricalNote'}: return ''
        return (x.text or '') + ''.join(rec(c)+(c.tail or '') for c in x)
    return norm(rec(e))


class Builder:
    def __init__(self, act, qualification):
        self.act, self.qualification, self.nodes = act, qualification, []
        self.counters = defaultdict(int)
    def next(self, path, label):
        k = tuple(path), label
        self.counters[k] += 1
        return list(path)+[label,str(self.counters[k])]
    def add(self,path,body,kind='unnumbered',lang='en',source=RSC,parent=None,part='',marginal='',status='inForce',basis='',**kw):
        path = list(path); body=norm(body)
        key=self.act+'/'+ '/'.join(path)
        p = self.act+'/'+ '/'.join(parent) if parent is not None else (self.act+'/act' if path!=['act'] else None)
        node=dict(key=key,act=self.act,path=path,kind=kind,language=lang,part=part,marginal=marginal,status=status,text=body,sha256=hashlib.sha256(body.encode()).hexdigest(),source=source,parent=p,territorialQualification=self.qualification,statusBasis=basis or 'Editorial structural census of unrepealed instrument wording; does not decide present applicability, exhaustion, jurisdiction, or validity in a concrete case.')
        node.update(kw); self.nodes.append(node)
        return node


def ontario():
    b=Builder('OntarioBoundaryAct1889','Ontario; retained 1889 instrument. Present boundaries also depend on the independent Ontario Boundaries Extension Act1912, its1950 amendment, and Ontario-Manitoba Boundary Act1953-54. No claim that the1889 description alone states the present boundary.')
    data=json.loads((ROOT/'data/m2b/brn-transcription.json').read_text())['ontario']
    b.add(['act'],'Canada (Ontario Boundary) Act, 1889','act')
    b.add(['longTitle'],data['longTitle'])
    for i,s in enumerate(data['preamble'],1): b.add(['preamble',str(i)],s,'preamble')
    b.add(['1'],data['1'],'section',marginal='Short title')
    b.add(['2'],data['2'],'section',marginal='Declaration of boundaries of Ontario')
    b.add(['schedule'],'ADDRESS TO THE QUEEN FROM THE SENATE AND HOUSE OF COMMONS OF CANADA','schedule')
    for i,s in enumerate(data['schedule'],1): b.add(['schedule',str(i)],s,parent=['schedule'])
    return b.nodes


def newfoundland():
    b=Builder('NewfoundlandAct1949','Newfoundland and Labrador. Unrepealed historical arrangements retain their temporal/conditional wording; this census does not assert that initial elections, grants, transitional administration or electoral boundaries remain practically operative.')
    src=BASE+'newfoundland-uk-enacted.xml'; r=xml(src).find('Primary')
    b.add(['act'],'Newfoundland Act','act',source=S1982)
    b.add(['longTitle'],text(r.find('PrimaryPrelims/LongTitle')),source=src)
    b.add(['preamble'],text(r.find('PrimaryPrelims/PrimaryPreamble')),'preamble',source=src)
    b.add(['1'],'The Agreement containing Terms of Union between Canada and Newfoundland set out in the Schedule to this Act is hereby confirmed and shall have the force of law notwithstanding anything in the Constitution Acts, 1867 to 1940.','section',source=RSC,marginal='Confirmation of Terms of Union',historical_note='CA1982 s53/Schedule renamings modernize the collective citation;1943 and1946 Acts repealed. RSC1985 AppendixII No32 p2 confirms revised citation.')
    b.add(['2'],'In accordance with the preceding section the provisions of the Newfoundland Act, 1933, other than section three thereof (which relates to guarantee of certain securities of Newfoundland) shall be repealed as from the coming into force of the said Terms of Union.','section',source=RSC,status='spent',basis='Editorial spent classification: one-time repeal triggered at1949Union. Full wording retained inCanadianRSC1985p394. UK1969c52SchedulePtVIrepeal(effective1970)recorded separately; no unsupported1950repeal or automaticCanadianterritorialeffectasserted.')
    b.add(['3'],'','section',source=S1982)
    b.add(['3','1'],'This Act may be cited as the Newfoundland Act.','subsection',source=S1982,parent=['3'],marginal='Short title',historical_note='CA1982 substituted s3; SI/88-11 s1(1) renumbered as3(1).')
    b.add(['3','2'],'A reference to this Act, or a reference to the Terms of Union of Newfoundland with Canada set out in the Schedule to this Act, shall be deemed to include a reference to any amendments thereto.','subsection',source=BASE+'newfoundland1987-reprint.pdf',parent=['3'],marginal='References')
    sched=r.find('Schedules/Schedule'); block=sched.find('ScheduleBody/BlockAmendment')
    b.add(['schedule'],text(sched.find('TitleBlock')),'schedule',source=src)
    b.add(['schedule','memorandum'],text(block.find('Title')),source=src,parent=['schedule'])
    b.add(['schedule','preamble'],text(block.find('PrimaryPreamble')),'preamble',source=src,parent=['schedule'])
    term17 = json.loads((ROOT/'data/m2b/brn-transcription.json').read_text())['term17']
    def current(s,path):
        s=s.replace('Province- of Newfoundland','Province of Newfoundland').replace('re-: establish','re-establish').replace('thing, pr period','thing, or period').replace('under that Act..','under that Act.').replace('the. financial position','the financial position').replace('of the, judges','of the judges').replace('laws of ah Allied','laws of an Allied').replace('equal to. the','equal to the')
        s=s.replace('British North America Act, 1907','Constitution Act, 1907')
        s=s.replace('British North America Acts, 1867 to 1946','Constitution Acts, 1867 to 1940').replace('British North America Act, 1867','Constitution Act, 1867')
        s=s.replace('Province of Newfoundland','Province of Newfoundland and Labrador')
        if path[:3]==['term','33','g']: s=s.replace('Newfoundland','the Province of Newfoundland and Labrador')
        if path[:2]==['term','38']: s=s.replace('Newfoundland veterans','Newfoundland and Labrador veterans')
        if path[:2]==['term','42']: s=s.replace('Newfoundland merchant seam','Newfoundland and Labrador merchant seam')
        if path==['term','46','2']: s=s.replace('other than Newfoundland','other than Newfoundland and Labrador',1)
        if path==['term','6','3']: s=re.sub(r'\s+Provincial Constitution$', '',s)
        return s
    def walk(e,prefix,part='',marginal=''):
        if e.tag in {'Part','Chapter','Pblock'}:
            title=text(e.find('Title'))
            if title:
                part=title
                b.add(b.next(['schedule'],'heading'),title,'heading',source=src,parent=['schedule'],part=title)
        if e.tag=='P1group': marginal=text(e.find('Title'))
        if e.tag in {'table','Table'}:
            p=b.next(prefix,'table')
            b.add(p,'','unnumbered',source=src,parent=prefix,part=part)
            for i,row in enumerate(e.findall('.//tr') or e.findall('.//row'),1):
                b.add(p+['row',str(i)],' | '.join(text(c).replace('Eleventh','Eleventh year') if text(c)=='Eleventh' else text(c) for c in row),'unnumbered',source=(RSC if any(text(c)=='Eleventh' for c in row) else src),parent=p,part=part)
            return
        if e.tag in {'P1','P2','P3','P4','P5'}:
            n=text(e.find('Pnumber')); path=(['term',n] if e.tag=='P1' else prefix+[n]); depth=int(e.tag[1]); para=e.find(f'P{depth}para')
            if path==['term','17']:
                b.add(path,'','section',source=BASE+'newfoundland1998-direct.pdf',parent=['schedule'],part='Education')
                for j,s in enumerate(term17['en'],1): b.add(path+[str(j)],current(s,path+[str(j)]),'subsection',source=BASE+'newfoundland1998-direct.pdf',parent=path,part='Education',amendment_chain=['SI/88-11 s2 (superseded)','SI/97-55 s1 (superseded)','SI/98-25 s1 (replacement)','SI/2001-117 s1 (province name)'])
                return
            own=[]
            def owntext(q):
                for c in q:
                    if c.tag=='Text': own.append(inline(c))
                    elif c.tag not in {'P1','P2','P3','P4','P5','Pnumber','Title'}: owntext(c)
            if para is not None: owntext(para)
            s=current(' '.join(own),path)
            node=b.add(path,s,('paragraph' if not n.isdigit() and depth<4 else {1:'section',2:'subsection',3:'paragraph',4:'subparagraph',5:'clause'}[depth]),source=src,parent=(['schedule'] if depth==1 else prefix),part=part,marginal=marginal)
            if 'Newfoundland and Labrador' in s: node['amendment_chain']=['SI/2001-117 ss1–5, applied only at their specified word occurrences']
            if path in [['term','6','3'],['term','14','2'],['term','23'],['term','24','1'],['term','28','2'],['term','29'],['term','30'],['term','38','b'],['term','38','d']]:
                node['source']=RSC
                node['transcription_note']='Corrected UKXML OCR artifact against RSC1985 AppendixII No32; exact corrections recorded in M2B-BOUNDARY-RESOURCES-NEWFOUNDLAND-SOURCE-REVIEW.md.'
            for c in para if para is not None else []:
                if c.tag!='Text': walk(c,path,part,marginal)
            return
        for c in e:
            if c.tag not in {'Title','SignedSection','Schedules'}: walk(c,prefix,part,marginal)
    walk(block.find('Body'),['term'])
    signed=block.find('Body/SignedSection')
    if signed is None: signed=block.find('.//SignedSection')
    if signed is not None: b.add(['schedule','execution'],text(signed),source=src,parent=['schedule'])
    elect=block.find('Schedules/Schedule')
    if elect is None: elect=block.find('.//Schedules/Schedule')
    assert elect is not None
    b.add(['electoralSchedule'],'SCHEDULE — Electoral Divisions','schedule',source=src,parent=['schedule'])
    for i,p in enumerate(elect.findall('ScheduleBody/P'),1): b.add(['electoralSchedule','intro',str(i)],' '.join(text(x) for x in p.findall('Text')),source=src,parent=['electoralSchedule'])
    for i,p in enumerate(elect.findall('.//ListItem'),1): b.add(['electoralSchedule','division',str(i)],text(p),source=src,parent=['electoralSchedule'])
    assert len(elect.findall('.//ListItem'))==7
    # Structural containers below are editorial: they do not assert an enacted
    # French text of the whole Imperial Act or of unamended terms.
    q='French coverage is limited to the Canadian enacted replacements/additions and2001 replacement strings; structural containers supply identity only, never an authoritative translation of the UK Act.'
    b.add(['act'],'','act',lang='fr',source=F1982,basis=q)
    b.add(['3'],'','section',lang='fr',source=F1982,basis=q)
    b.add(['3','1'],'Titre abrégé : Loi sur Terre-Neuve.','subsection',lang='fr',source=F1982,parent=['3'],marginal='Titre abrégé')
    b.add(['3','2'],"Toute mention de la présente loi ou des conditions de l’union de Terre-Neuve au Canada figurant à l’annexe de la présente loi vaut mention des modifications qui y sont apportées.",'subsection',lang='fr',source=BASE+'newfoundland1987-reprint.pdf',parent=['3'],marginal='Mentions')
    b.add(['schedule'],'','schedule',lang='fr',source=BASE+'newfoundland1998-direct.pdf',basis=q)
    b.add(['term','17'],'','section',lang='fr',source=BASE+'newfoundland1998-direct.pdf',parent=['schedule'],basis=q)
    for j,s in enumerate(term17['fr'],1): b.add(['term','17',str(j)],s.replace('province de Terre-Neuve','province de Terre-Neuve-et-Labrador'),'subsection',lang='fr',source=BASE+'newfoundland1998-direct.pdf',parent=['term','17'],amendment_chain=['SI/98-25 s1','SI/2001-117 s1'])
    for p,s in [('1','province de Terre-Neuve-et-Labrador'),('2','la province de Terre-Neuve-et-Labrador'),('3','anciens combattants de Terre-Neuve-et-Labrador'),('4a','marins marchands de Terre-Neuve-et-Labrador'),('4b','marin marchand de Terre-Neuve-et-Labrador'),('5','autres que Terre-Neuve-et-Labrador')]:
        b.add(['schedule','replacement2001',p],s,lang='fr',source=BASE+'newfoundland2001-direct.pdf',parent=['schedule'],basis='Authoritative French replacement string enacted by SI/2001-117 s'+p.rstrip('ab')+'; limited slice, not a translation of the surrounding original UK term.')
    return b.nodes


def resources():
    b=Builder('CA1930','Agreement-specific: Manitoba(1), Alberta(2), Saskatchewan(3), British Columbia(4). Unrepealed agreement wording; independent later land dispositions, parks legislation, supplemental arrangements and present ownership are not inferred from this census.')
    t=json.loads((ROOT/'data/m2b/brn-transcription.json').read_text())['ca1930']
    b.add(['act'],'Constitution Act, 1930','act',source=S1982)
    b.add(['longTitle'],t['longTitle'])
    b.add(['preamble'],t['preamble'],'preamble')
    for n in ['1','2','3']: b.add([n],t[n],'section',source=S1982 if n=='3' else RSC)
    b.add(['act'],'','act',lang='fr',source=F1982,basis='Editorial identity container for enacted Canadian French s3 and Canadian-approved agreements; not a French enactment of the Imperial Act.')
    b.add(['3'],'Titre abrégé : Loi constitutionnelle de 1930.','section',lang='fr',source=F1982)
    for lang,suffix in [('en','eng'),('fr','fra')]:
        b.counters.clear()
        b.add(['schedule'],'SCHEDULE' if lang=='en' else 'ANNEXE','schedule',lang=lang,source=RSC,basis='Editorial collective container for the four separately approved agreements.')
        school=xml(BASE+f'school-resources-{suffix}.xml').findall('Schedule')
        for num,pre,province in [(1,'mb','Manitoba'),(2,'ab','Alberta'),(3,'sk','Saskatchewan'),(4,'bc','British Columbia')]:
            src=BASE+f'{pre}-resources-{suffix}.xml'; root=xml(src); sched=root.find('Schedule'); path=['schedule',str(num)]
            b.add(path,text(sched.find('ScheduleFormHeading')) or province,'schedule',lang=lang,source=src,parent=['schedule'],part=province)
            def walk(e,prefix,heading=province):
                if e.tag in {'Footnote','FootnoteRef','HistoricalNote','ScheduleFormHeading','Label','Text'}: return
                if e.tag=='Group':
                    h=text(e.find('GroupHeading'))
                    if h:
                        heading=h
                        b.add(b.next(prefix,'heading'),h,'heading',lang=lang,source=src,parent=prefix,part=province)
                if e.tag=='Schedule':
                    p=b.next(path,'subschedule')
                    b.add(p,text(e.find('ScheduleFormHeading')),'schedule',lang=lang,source=src,parent=path,part=province)
                    for c in e: walk(c,p,heading)
                    return
                if e.tag=='Provision':
                    label=text(e.find('Label')).strip('“”«» .()')
                    own=' '.join(inline(x) for x in e.findall('Text'))
                    if not own and not label and all(c.tag in {'Footnote','HistoricalNote'} for c in e): return
                    p=prefix+[label] if label else b.next(prefix,'unnumbered')
                    node=b.add(p,own,'paragraph' if label else 'unnumbered',lang=lang,source=src,parent=prefix,part=heading)
                    h=e.find('HistoricalNote')
                    if h is not None: node['historical_note']=text(h)
                    if prefix==path and label=='7' and pre!='bc':
                        idx={'mb':0,'ab':1,'sk':2}[pre]
                        replacements=[x for x in school[idx].iter('Provision') if text(x.find('Label')).strip('“”«» .()')=='7']
                        assert len(replacements)==2,(pre,lang,len(replacements))
                        body=inline(replacements[-1].find('Text')).rstrip('”»').strip()
                        node.update(text=body,sha256=hashlib.sha256(body.encode()).hexdigest(),source=BASE+f'school-resources-{suffix}.xml',amendment_chain=['1960-61 c62, scheduled agreement '+ 'ABC'[idx]+' para1 substitutes paragraph7; para2 requires Canadian and provincial statutory approval.'])
                    for c in e: walk(c,p,heading)
                    return
                if e.tag in {'table','Table'}:
                    p=b.next(prefix,'table')
                    b.add(p,text(e.find('title')),'unnumbered',lang=lang,source=src,parent=prefix,part=heading)
                    for i,row in enumerate(e.findall('.//row') or e.findall('.//tr'),1):
                        cells=[text(c) for c in row if c.tag in {'entry','td','th'}]
                        b.add(p+['row',str(i)],' | '.join(cells),'unnumbered',lang=lang,source=src,parent=p,part=heading)
                    return
                for c in e:
                    if c.tag not in {'GroupHeading'}: walk(c,prefix,heading)
            for child in sched: walk(child,path)
            for extra in root.findall('Schedule')[1:]:
                if extra.get('id') != 'RelatedProvs': walk(extra,path)
            # Historical notes attached at schedule level are provenance, not law.
            h=sched.find('HistoricalNote')
            if h is not None:
                for n in b.nodes:
                    if n['language']==lang and n['path'][:2]==path: n.setdefault('historical_note',text(h))
    for n in b.nodes:
        if n['path'][:2]==['schedule','2']:
            n['territorialQualification']+=' S.C.1931c15 applies the October1 rather than August1,1930 date-reading rule; S.C.1940-41c22 supplies the independent Minnewanka/Anthracite rights exception, with no claim to an exact1941 effective day.'
        if n['path'][:2]==['schedule','3']:
            n['territorialQualification']+=' S.C.1931c51 applies the October1 rather than August1,1930 date-reading rule; original numbered wording is retained subject to that qualification.'
        if n['language']=='fr' and n['path'][:1]==['schedule']:
            n['territorialQualification']+=' French agreement text is the bilingual Canadian statutory approval/schedule witness; no enacted French version of the1930ImperialconstitutionalAct or independent constitutional authority of this translated agreement wording is asserted.'
    return b.nodes


def main():
    seed=json.loads((ROOT/'data/m2/complex.json').read_text())
    docs=[]
    source_decisions=json.loads((ROOT/'data/m2b/brn-source-decisions.json').read_text())
    for item,make in [(10,ontario),(16,resources),(21,newfoundland)]:
        d=next(x.copy() for x in seed['documents'] if x['schedule_item']==item)
        d['derived_provisions']=make()
        d['closure_state']=source_decisions[str(item)]['closure_state']
        d['missing_links']=source_decisions[str(item)]['missing_links']
        d['source_files']=sorted(set(d['source_files']+[n['source'] for n in d['derived_provisions']]))
        counts=Counter(n['language'] for n in d['derived_provisions'])
        d['counts']={'nodes':len(d['derived_provisions']),'by_language':dict(counts),'by_status':dict(Counter(n['status'] for n in d['derived_provisions']))}
        d['representation']='Derived current structural text with explicit amendments and temporal/territorial qualifications; no judgment of substantive legal correctness.'
        d['language_position']={'included':list(counts),'basis':{10:'UK original English only; ordinary RSC French translation excluded.',16:'UK Act English; s3 Canadian enacted French replacement; four agreement texts reproduced as statutory schedules to bilingual Canadian approval enactments. This does not prove enactment of a French Imperial constitutional schedule or constitutional co-authority of its wording. Later1961 French agreement source labels itself Traduction; represented as statutory schedule wording, not asserted original negotiation language.',21:'UK original English plus Canadian enacted French s3 and1998Term17, and limited2001 French replacement strings. No French translation of the whole Imperial Act is asserted.'}[item]}
        decisions=source_decisions[str(item)]
        files=d['source_files']
        d.update(decisions)
        d['source_files']=sorted(set(files+decisions.get('source_files',[])))
        d['base_census']['scope']='Complete constituent census of source divisions; agreements and attached schedules explicitly enumerated in source review.'
        docs.append(d)
    for d in docs:
        nodes=d['derived_provisions']; seen=set()
        if d['act']=='NewfoundlandAct1949':
            terms={n['path'][1] for n in nodes if n['language']=='en' and len(n['path'])==2 and n['path'][0]=='term'}
            assert terms=={str(i) for i in range(1,51)},terms
            grants=[n for n in nodes if n['language']=='en' and n['path'][:6]==['term','28','1','table','1','row']]
            assert len(grants)==13 and '6,500,000' in grants[1]['text'] and '350,000' in grants[-1]['text']
        if d['act']=='CA1930':
            for language in ['en','fr']:
                for ag,count,extra in [('1',25,[]),('2',25,['19a']),('3',28,['20A']),('4',27,[])]:
                    found={n['path'][2] for n in nodes if n['language']==language and len(n['path'])==3 and n['path'][:2]==['schedule',ag] and re.fullmatch(r'\d+[A-Za-z]?',n['path'][2])}
                    assert found=={str(i) for i in range(1,count+1)}|set(extra),(language,ag,found)
        for n in nodes:
            k=n['key'],n['language']; assert k not in seen,k; seen.add(k)
        for n in nodes:
            assert not n['parent'] or (n['parent'],n['language']) in seen,(n['key'],n['parent'])
        assert all(n['sha256']==hashlib.sha256(n['text'].encode()).hexdigest() for n in nodes)
    draft={d['act']:d['derived_provisions'] for d in docs if d['closure_state']=='pending'}
    draft_path=ROOT/'data/m2b/brn-draft-nodes.json'
    if draft: draft_path.write_text(json.dumps(draft,ensure_ascii=False,indent=2)+'\n')
    elif draft_path.exists(): draft_path.unlink()
    for d in docs:
        if d['closure_state']=='pending': d['derived_provisions']=[]; d['counts']=None
    OUT.write_text(json.dumps({'status':'M2b derived structural package; reviewed source chain and explicit transformations','documents':docs},ensure_ascii=False,indent=2)+'\n')
    print([(d['act'],d['counts']) for d in docs])


if __name__=='__main__': main()
