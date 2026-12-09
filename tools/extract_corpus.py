#!/usr/bin/env python3
"""Reproduce the constitutional provision inventory from pinned Justice HTML."""
from pathlib import Path
from collections import Counter
import hashlib
import json
import re
from html_tree import Tree, Element, norm

ROOT = Path(__file__).resolve().parents[1]
FILES = {'en': 'sources/semantics/61997ed1.html', 'fr': 'sources/justice/fra-fulltext.html'}


def extract(language):
    source = FILES[language]
    tree = Tree((ROOT / source).read_text()).root
    rows = []
    owners = {}
    act = None
    part = ''
    section = None
    subsection = None
    schedule = None
    marginal = ''
    current = None
    pending_preamble = []
    schedule_items = Counter()
    special_paragraph = None
    body_elements = []

    def add(path, kind, text, element, parent=None, note=None):
        nonlocal current
        key = act + '/' + '/'.join(path)
        status = 'inForce'
        direct = norm(text)
        if re.match(r'^(?:\d+[A-Z.]?\s+)?(?:Repealed|Abrog[ée]s?|Abrog[ée]e)', direct, re.I):
            status = 'repealed'
        if schedule in {'1','2'} and act == 'CA1867':
            status = 'spent'
        scope = ''
        if act == 'CA1982' and path == ['23','1','a']:
            scope = 'Not in force in respect of Quebec under section 59; in force elsewhere.'
        row = dict(key=key, act=act, language=language, path=path, kind=kind,
                   part=part, marginal=marginal if note is None else note,
                   status=status, territorialQualification=scope, text=direct,
                   source=source, anchor=element.attrs.get('id',''), parent=parent,
                   citations=[norm(e.text()) for e in element.walk() if e.tag == 'cite'],
                   endnotes=[e.attrs.get('href','')[1:] for e in element.walk()
                             if e.tag == 'a' and e.attrs.get('href','').startswith('#end')])
        rows.append(row)
        owners[element] = row
        current = row
        return row

    def append(row, text, element):
        if row is not None:
            row['text'] = norm(row['text'] + ' ' + text)
            row['citations'].extend(norm(x.text()) for x in element.walk() if x.tag=='cite')
            row['endnotes'].extend(x.attrs.get('href','')[1:] for x in element.walk() if x.tag=='a' and x.attrs.get('href','').startswith('#end'))
            owners[element] = row

    def nearest_owner(element):
        for a in element.ancestors():
            if a in owners:
                return owners[a]
            if a.tag == 'li':
                for child in a.children:
                    if isinstance(child, Element) and child in owners:
                        return owners[child]
        return None

    for e in tree.walk():
        txt = norm(e.text())
        if e.tag == 'h2' and (not e.attrs.get('class') or e.has('Title-of-Act')):
            if txt in {'CONSTITUTION ACT, 1867','LOI CONSTITUTIONNELLE DE 1867'}:
                act = 'CA1867'
            elif txt in {'CANADA ACT 1982','LOI DE 1982 SUR LE CANADA'}:
                act = 'CanadaAct1982'
            elif txt in {'CONSTITUTION ACT, 1982','LOI CONSTITUTIONNELLE DE 1982'}:
                act = 'CA1982'
            else:
                continue
            part = ''; section = subsection = schedule = current = special_paragraph = None; marginal = ''
            if language == 'en' or act != 'CA1867':
                add(['act'], 'act', txt, e, note='')
            continue
        if act is None or (language == 'fr' and act == 'CA1867'):
            continue
        if e.tag == 'h2' and e.attrs.get('id') == 'h-64':
            break
        if e.tag == 'p' or e.has('listItemBlock1') or e.has('listItemBlock3'):
            body_elements.append(e)
        if e.tag in {'h2','h3','h4'}:
            if e.has('Part'):
                label = e.find_class('HLabel1')
                p = norm(label.text()) if label else txt.split('.')[0]
                part = re.sub(r'^(PART|PARTIE)\s+', '', p).replace('IV.I','IV.1')
                schedule = None; section = subsection = None; marginal = ''
                add(['part',part], 'part', txt, e, act+'/act', note='')
            elif e.has('scheduleLabel'):
                ident = e.attrs.get('id','')
                if ident in {'h-'+str(n) for n in range(34,40)}:
                    schedule = str(int(ident[2:])-33)
                    path = ['schedule',schedule]
                elif ident == 'h-62':
                    schedule = 'modernization'; path = ['schedule']
                else:
                    continue
                part = 'Schedule '+schedule; section = subsection = None; marginal = ''
                add(path, 'schedule', txt, e, act+'/act', note='')
            continue
        if (e.has('MarginalNote') or e.has('MarginalNoteDefinedTerm')) and e.tag == 'p':
            marginal = txt
            continue
        # Modernization table rows and their numbered amendment instructions.
        if schedule == 'modernization' and e.tag == 'tr' and e.parent.tag == 'tbody':
            cells = [x for x in e.children if isinstance(x, Element) and x.tag == 'td']
            if not cells:
                continue
            label = norm(cells[0].text()).rstrip('.')
            if not label.isdigit():
                continue
            # Whole row is a provision; subordinate instructions are separate nodes below.
            numbered = any(x.has('sectionLabel') and re.fullmatch(r'\(\d+\)',norm(x.text())) for x in cells[2].walk())
            local_cells = [cells[1],cells[3]] if numbered else cells[1:]
            row = add(['schedule',label], 'item', ' | '.join(norm(c.text()) for c in local_cells), e, act+'/schedule', note='')
            owners[e] = row
            continue
        if schedule == 'modernization':
            if e.tag == 'p' and e.has('indent-1-0'):
                label = e.find_class('sectionLabel')
                parent = nearest_owner(e)
                if label is not None and parent:
                    lab = norm(label.text()).strip('()')
                    if lab.isdigit():
                        add(parent['path']+[lab], 'subitem', txt[len(norm(label.text())):].strip(), e, parent['key'], note='')
            elif e.tag == 'p':
                parent=nearest_owner(e)
                if parent and parent['kind']=='subitem':
                    append(parent,txt,e)
            continue
        if e.tag == 'p' and (e.has('Section') or e.has('Subsection')):
            sec_label = next((x for x in e.walk() if x.tag == 'a' and x.has('sectionLabel')), None)
            if sec_label is not None:
                label = norm(sec_label.text())
                if not label:
                    add(['preamble'], 'preamble', txt, e, act+'/act', note='')
                    continue
                section = label; subsection = None; special_paragraph = None
                section_text = re.sub('^'+re.escape(label)+r'\s*', '', txt)
                if e.has('Subsection'):
                    section_row = add([label], 'section', '', e, act+'/part/'+part if part else act+'/act')
                    law = e.find_class('lawlabel')
                    subsection = norm(law.text()).strip('()')
                    child_text = re.sub(r'^\('+re.escape(subsection)+r'\)\s*', '', section_text)
                    add([label,subsection], 'subsection', child_text, e, section_row['key'])
                else:
                    add([label], 'section', section_text, e, act+'/part/'+part if part else act+'/act')
            elif e.has('Subsection'):
                law = e.find_class('lawlabel')
                if law is None:
                    raise ValueError(('subsection missing label',txt))
                subsection = norm(law.text()).strip('()')
                add([section,subsection], 'subsection', re.sub(r'^\('+re.escape(subsection)+r'\)\s*','',txt), e, act+'/'+section)
            continue
        if (e.tag == 'p' and e.has('Paragraph')) or (e.tag == 'div' and (e.has('listItemBlock1') or e.has('listItemBlock3'))) or (schedule and e.tag == 'p' and e.find_class('lawlabel')):
            law = e.find_class('lawlabel')
            if law is None:
                if schedule and e.tag == 'div':
                    schedule_items[schedule] += 1
                    add(['schedule',schedule,'u'+str(schedule_items[schedule])], 'unnumbered',txt,e,act+'/schedule/'+schedule,note='')
                continue
            label = norm(law.text()).strip('(). ')
            parent = nearest_owner(e)
            if parent:
                path = parent['path'] + [label]
            elif schedule:
                path = ['schedule',schedule,label]
            elif subsection:
                path = [section,subsection,label]
            else:
                path = [section,label]
            if section in {'91','92'} and len(path)==2 and not schedule:
                kind = 'class'
            elif schedule:
                kind = 'item' if len(path)==3 else 'paragraph'
            elif label.isdigit() and section == '51':
                kind = 'rule'
            else:
                kind = 'paragraph'
            stripped = txt[len(norm(law.text())):].lstrip()
            add(path, kind, stripped, e, act+'/'+'/'.join(path[:-1]))
            continue
        if e.tag == 'p' and e.has('ContinuedSectionSubsection'):
            target = next((r for r in reversed(rows) if r['act']==act and r['path']==([section,subsection] if subsection else [section])),None)
            append(target, txt, e)
            continue
        if e.tag == 'p' and not any(a in owners for a in e.ancestors()):
            # Unnumbered preambles, schedule entries, and section continuation text.
            if section is None and schedule is None and (e.has('Provision') or e.has('indent-0-2')):
                append(next(r for r in reversed(rows) if r['key']==act+'/act'),txt,e)
            elif section is None and schedule is None and (e.has('intro') or 'Whereas' in txt or 'WHEREAS' in txt or 'whereas' in txt or 'Attendu' in txt or (act=='CanadaAct1982' and e.has('indent-1-0'))):
                previous = next((r for r in rows if r['act']==act and r['kind']=='preamble'),None)
                if previous:
                    append(previous,txt,e)
                else:
                    add(['preamble'],'preamble',txt,e,act+'/act',note='')
            elif schedule and (e.attrs.get('class','').startswith('indent-') or e.has('centered')):
                schedule_items[schedule] += 1
                path=['schedule',schedule,'u'+str(schedule_items[schedule])]
                add(path,'heading' if e.has('centered') else 'unnumbered',txt,e,act+'/schedule/'+schedule,note='')
            elif act=='CA1867' and section=='40' and e.has('centered') and re.match(r'^[1-4]\. ',txt):
                label=txt.split('.')[0]
                special_paragraph=add(['40',label],'paragraph',txt[len(label)+1:].strip(),e,act+'/40')
            elif section and e.attrs.get('class') in {'indent-0-0','indent-1-0','indent-1-1'}:
                target=special_paragraph or next((r for r in reversed(rows) if r['path']==([section,subsection] if subsection else [section])),None)
                append(target,txt,e)
    for row in rows:
        row['sha256']=hashlib.sha256(row['text'].encode()).hexdigest()
    notes = {}
    for e in tree.walk():
        if e.tag == 'tr':
            anchor=next((x.attrs['id'] for x in e.walk() if x.attrs.get('id','').startswith('end')),None)
            if anchor:
                notes[anchor]=norm(e.text())
    section_status = {}
    for row in rows:
        row['statusBasis']='Explicit repeal text' if row['status']=='repealed' else ('Frozen scope: 1867 Schedules 1 and 2 spent' if row['status']=='spent' else 'Unmarked in office-consolidation body; no independent validity adjudication')
        for note_id in row['endnotes']:
            note=notes.get(note_id,'')
            if re.match(r'^\(\d+\)\s*Spent\.',note):
                if row['act']=='CA1867' and row['path'][0].isdigit():
                    section_status[row['path'][0]]=('spent',note_id)
            elif 'Probably spent.' in note:
                row['statusBasis']='Editorial uncertainty: '+note
    for row in rows:
        if row['act']=='CA1867' and (row['path'][0] in section_status or row['path'][0] in [str(n) for n in range(72,81)]):
            status,note=section_status.get(row['path'][0],('spent','end36' if row['path'][0]=='80' else 'end35'))
            row['status']=status;row['statusBasis']='Office-consolidation endnote '+note
        if row['act']=='CA1982' and row['path'] in [['part','IV'],['part','IV.1']]:
            row['status']='repealed';row['statusBasis']='Part contains only repealed section 37 or 37.1'
    (ROOT/'data').mkdir(exist_ok=True)
    (ROOT/'data'/f'endnotes-{language}.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2)+'\n')
    ignored = [dict(tag=e.tag,classes=e.attrs.get('class',''),text=norm(e.text())) for e in body_elements
               if e not in owners and not any(a in owners for a in e.ancestors()) and not e.has('MarginalNote') and not e.has('MarginalNoteDefinedTerm')]
    (ROOT/'data').mkdir(exist_ok=True)
    (ROOT/'data'/f'unassigned-{language}.json').write_text(json.dumps(ignored,ensure_ascii=False,indent=2)+'\n')
    return rows


def main():
    rows = extract('en') + extract('fr')
    keys = [(r['language'],r['key']) for r in rows]
    duplicates = [key for key,count in Counter(keys).items() if count>1]
    assert not duplicates, duplicates
    out = ROOT/'data'; out.mkdir(exist_ok=True)
    (out/'corpus.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
    counts = Counter((r['act'],r['language'],r['part'],r['kind'],r['status']) for r in rows)
    (out/'counts.json').write_text(json.dumps([dict(act=a,language=l,part=p,kind=k,status=s,count=n) for (a,l,p,k,s),n in sorted(counts.items())],ensure_ascii=False,indent=2)+'\n')
    sections = {(a,l):[r['path'][0] for r in rows if r['act']==a and r['language']==l and r['kind']=='section'] for a,l in sorted({(r['act'],r['language']) for r in rows})}
    (out/'section-inventory.json').write_text(json.dumps({a+'/'+l:v for (a,l),v in sections.items()},indent=2)+'\n')
    print('Nodes:',len(rows))
    print('Sections:',{a+'/'+l:len(v) for (a,l),v in sections.items()})
    print('Kinds:',dict(Counter(r['kind'] for r in rows)))


if __name__=='__main__':
    main()
