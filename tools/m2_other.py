#!/usr/bin/env python3
"""Reviewed derivations for the Adjacent Territories Order and scheduled CA1974 Part I."""
from pathlib import Path
from hashlib import sha256
import json
import xml.etree.ElementTree as ET
from html_tree import norm

ROOT = Path(__file__).resolve().parents[1]
RSC = 'sources/m2/rsc-appendices-1985.pdf'
EN = 'sources/semantics/61997ed1.html'
FR = 'sources/justice/fra-fulltext.html'


def node(act, path, kind, text, source, parent, language='en', part='', marginal='', basis='Unmarked source text; no claim about applicability beyond the recorded text.'):
    text = norm(text)
    return dict(key=act+'/'+ '/'.join(path), act=act, path=path, kind=kind,
        language=language, part=part, marginal=marginal, status='inForce', text=text,
        sha256=sha256(text.encode()).hexdigest(), source=source, parent=parent,
        territorialQualification='', statusBasis=basis)


def adjacent():
    act = 'AdjacentTerritoriesOrder1880'
    # Reviewed against both complete rendered source pages 261–262 of the
    # official RSC1985 volume. Line-end hyphenation is joined, not legislation.
    texts = [
        ('preamble/1', 'Whereas it is expedient that all British Territories and Possessions in North America, and the Islands adjacent to such Territories and Possessions which are not already included in the Dominion of Canada, should (with the exception of the Colony of Newfoundland and its dependencies) be annexed to and form part of the said Dominion.'),
        ('preamble/2', 'And whereas, the Senate and Commons of Canada in Parliament assembled, have, in and by an Address, dated the 3rd day of May, 1878, represented to Her Majesty "That it is desirable that the Parliament of Canada, on the transfer of the before-mentioned Territories being completed, should have authority to legislate for their future welfare and good government, and the power to make all needful rules and regulations respecting them, the same as in the case of the other territories (of the Dominion); and that the Parliament of Canada expressed its willingness to assume the duties and obligations consequent thereon:"'),
        ('preamble/3', 'And whereas, Her Majesty is graciously pleased to accede to the desire expressed in and by the said Address:'),
        ('order', 'Now, therefore, it is hereby ordered and declared by Her Majesty, by and with the advice of Her Most Honourable Privy Council, as follows:—'),
        ('operative', 'From and after the first day of September, 1880, all British Territories and Possessions in North America, not already included within the Dominion of Canada, and all Islands adjacent to any of such Territories or Possessions, shall (with the exception of the Colony of Newfoundland and its dependencies) become and be annexed to and form part of the said Dominion of Canada; and become and be subject to the laws for the time being in force in the said Dominion, in so far as such laws may be applicable thereto.'),
    ]
    rows = [node(act,['act'],'act','Adjacent Territories Order',RSC,None),
        node(act,['heading','date'],'heading','At the Court at Osborne House, Isle of Wight, the 31st day of July, 1880',RSC,act+'/act'),
        node(act,['heading','present'],'heading',"PRESENT The QUEEN'S Most Excellent Majesty Lord President Lord Steward Lord Chamberlain",RSC,act+'/act'),
        node(act,['preamble'],'preamble','',RSC,act+'/act')]
    for path, text in texts:
        rows.append(node(act,path.split('/'),'paragraph' if '/' in path else 'unnumbered',text,RSC,
            act+'/preamble' if '/' in path else act+'/act'))
    rows.append(node(act,['signature'],'unnumbered','C.L. PEEL',RSC,act+'/act'))
    for row in rows: row['source_pages']=[261,262]
    return dict(schedule_item=8,act=act,closure_state='closed',missing_links=[],
        source_files=[RSC,EN],
        amendment_chain=[dict(source=RSC,provision='Appendix II No14, physical PDF pages261–262',effect='Official English historical Order, including the complete operative annexation paragraph'),
            dict(source=EN,provision='CA1982 s53(1), schedule item8',effect='Continue under new name Adjacent Territories Order; no textual amendment in column II')],
        language_position='Original English Order. Conventional French translation in RSC is excluded; French schedule name is inventory metadata, not a translated Order.',
        closure_basis='The full Order and its s53 name change are represented. No subsequent textual amendment to this Order was identified in the inspected official sources. Later admission of Newfoundland and later territorial organization are separate instruments, not silently inserted into this original annexation rule. Closure is the recorded editorial source audit, not a theorem that future or unknown amendments do not exist.',
        cross_check='M1 Justice endnote6 independently describes the1880 Order and September1,1880 effective date; this is an event-level cross-check, not a second full-text comparison.',
        derived_provisions=rows)


def ca1974():
    act='CA1974'
    rows=[]
    files=[RSC,EN,FR,'sources/m2/public-statutes-r.html']
    for language in ['en','fr']:
        source=f'sources/m2/representation1974-{language}.xml'
        files.append(source)
        tree=ET.parse(ROOT/source).getroot()
        body=tree.find('Body')
        in_part=False
        found=[]
        title='Constitution Act, 1974' if language=='en' else 'Loi constitutionnelle de 1974'
        rows.append(node(act,['act'],'act',title,source,None,language))
        for element in body:
            if element.tag=='Heading':
                label=element.findtext('Label','')
                if label in ['PART I','PARTIE I']:
                    in_part=True
                    rows.append(node(act,['part','I'],'part',norm(''.join(element.itertext())),source,act+'/act',language,part='I'))
                elif in_part:break
            elif in_part and element.tag=='Section':
                label=element.findtext('Label')
                text=norm(''.join(element.find('Text').itertext()))
                basis='Official unmarked Part I text. [Amendment]/[Modification] is the publication marker for an executed amendment; it is not a current Commons allocation formula.'
                row=node(act,[label],'section',text,source,act+'/part/I',language,part='I',basis=basis)
                row['historical_note']=norm(''.join(element.find('HistoricalNote').itertext())) if element.find('HistoricalNote') is not None else ''
                rows.append(row);found.append(label)
        assert found==['2','3'], ('Part-I boundary changed',found)
    return dict(schedule_item=28,act=act,closure_state='closed',missing_links=[],source_files=files,
        amendment_chain=[dict(source=RSC,provision='Appendix II No40, physical PDF pages433–437, Part I only',effect='Official historical bilingual reprint of Part I; parent s1 and Part II excluded'),
            dict(source=RSC,provision='Appendix II No43, physical PDF page443, s38(1)',effect='1977 replacement of Part I s3 short title'),
            dict(source=EN,provision='CA1982 s53; schedule item28',effect='1982 replacement of Part I s3; s53(2) name-reference modernization'),
            dict(source=FR,provision='CA1982 annexe item28',effect='Authentic French replacement short-title text'),
            dict(source='sources/m2/representation1974-en.xml',provision='Body, Part I ss2–3, official pinned Justice XML',effect='Independent current-consolidation series comparison: executed-amendment marker and short title; metadata current-date2025-07-24, not a claim of2026 XML currency'),
            dict(source='sources/m2/representation1974-fr.xml',provision='Body, Partie I art2–3',effect='Authentic parallel French text, not committee redraft'),
            dict(source='sources/m2/public-statutes-r.html',provision='Representation Act, 1974, entries for ss2–3',effect='Current official amendment table lists s2 as consequential amendments and s3 amended by1976-77 c28 s38 and CA1982 schedule28; confirms the Part I chain against the later table')],
        language_position='Authentic enacted English and French Canadian Part I, checked against official RSC1985 and Justice XML. The scheduled document is Part I only.',
        closure_basis='The chain for the Part I instrument text is1974 enactment →1977 s38(1) →1982 schedule28, with the same final text in the Justice XML series. Subsequent replacement of the host CA1867 s51(1) is represented in M1; original1974 inserted rules are historical provenance, not current rules of this document. XML pin currency is explicitly2025-07-24; latest website/PDF comparison is separately recorded when retrieved.',
        derived_provisions=rows)


def main():
    out=ROOT/'data/m2/other.json';out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps({'documents':[adjacent(),ca1974()]},ensure_ascii=False,indent=2)+'\n')
    print('Derived Adjacent Territories Order and CA1974 Part I;18 nodes.')


if __name__=='__main__':main()
