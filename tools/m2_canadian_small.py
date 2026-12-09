#!/usr/bin/env python3
"""Reviewed bilingual transcriptions of schedule rows 27, 29 and 30.

The RSC1985 Appendix II reprint displays superseded short-title sections in
italics beside their replacements. Only the replacements are corpus nodes;
the italic text and 1977 change are amendment provenance. Amendment directions
are kept distinct from current text of the amended Constitution Act, 1867.
"""
from pathlib import Path
import hashlib
import json
import subprocess
from html_tree import norm

ROOT = Path(__file__).resolve().parents[1]
PDF = 'sources/m2/rsc-appendices-1985.pdf'
M1 = 'sources/semantics/61997ed1.html'
FR_M1 = 'sources/justice/fra-fulltext.html'
SCHEDULE = 'sources/m2/schedule-en.html'


def node(act, lang, path, kind, text, *, parent=None, part='', marginal='', status='inForce', basis='', page=0, **extras):
    text = norm(text)
    if 'quoted_act' in extras:
        extras['reference_scope'] = extras['quoted_act']
        extras['reference_path'] = extras['quoted_path']
    return dict(key=act + '/' + '/'.join(path), act=act, language=lang,
                path=path, kind=kind, part=part, marginal=marginal, status=status,
                territorialQualification='', text=text,
                sha256=hashlib.sha256(text.encode()).hexdigest(), source=PDF,
                parent=act + '/' + '/'.join(parent) if parent else None,
                statusBasis=basis or 'Unmarked provision in the official bilingual RSC1985 Appendix II reprint; current short title applied under CA1982 s53 and schedule.',
                source_pages=[page] if page else [], citations=[], endnotes=[], **extras)


def general_nodes(act, lang, title, page, part=False):
    nodes = [node(act, lang, ['act'], 'act', title, page=page)]
    preamble = ('Her Majesty, by and with the advice and consent of the Senate and House of Commons of Canada, enacts as follows:' if lang == 'en' else
                'Sa Majesté, sur l’avis et du consentement du Sénat et de la Chambre des communes du Canada, décrète:')
    nodes.append(node(act, lang, ['preamble'], 'preamble', preamble, parent=['act'], page=page))
    if part:
        heading = 'PART I AMENDMENTS TO CONSTITUTION ACT, 1867' if act == 'CA1965' else 'PART I CONSTITUTION ACT, 1867'
        if lang == 'fr':
            heading = 'PARTIE I MODIFICATIONS À LA LOI CONSTITUTIONNELLE DE 1867' if act == 'CA1965' else 'PARTIE I LOI CONSTITUTIONNELLE DE 1867'
        nodes.append(node(act, lang, ['part', 'I'], 'part', heading, parent=['act'], part='I', page=page))
    return nodes


def source_excerpts():
    result = {}
    for start, end in [(431, 432), (439, 443)]:
        raw = subprocess.check_output(['pdftotext', '-f', str(start), '-l', str(end), '-layout', str(ROOT / PDF), '-'], text=True)
        assert 'CONSTITUTION ACT' in raw and 'LOI CONSTITUTIONNELLE' in raw
        result[str(start) + '-' + str(end)] = raw
    return result


def make_documents():
    docs = []
    common = dict(source_files=[PDF, SCHEDULE, M1, FR_M1, 'sources/m2/public-statutes-c.html'],
                  language_position='English and French enacted Canadian legislation, preserved in the official bilingual RSC1985 Appendix II reprint; the committee proposed French redraft is not used.',
                  source_method='Visually reviewed transcription of official bilingual reprint. Superseded italic short-title versions retained as provenance only. Normalized whitespace, unwrapped line-end hyphenation, and verified OCR digit/letter corrections.',
                  current_effect_qualification='These are texts of the named amending instruments. Quoted host text and historically enacted representation totals are not silently promoted to current host rules; M1 supplies the current CA1867 text.')
    for row, act, pages, titles in [
        (27, 'CA1965', [431, 432], ['CONSTITUTION ACT, 1965', 'LOI CONSTITUTIONNELLE DE 1965']),
        (29, 'CA1975No1', [439, 440], ['CONSTITUTION ACT (No. 1), 1975', 'LOI CONSTITUTIONNELLE N° 1 DE 1975']),
        (30, 'CA1975No2', [441, 442], ['CONSTITUTION ACT (No. 2), 1975', 'LOI CONSTITUTIONNELLE N° 2 DE 1975']),
    ]:
        provisions = []
        for lang, title in zip(['en', 'fr'], titles):
            provisions.extend(general_nodes(act, lang, title, pages[0], part=row != 30))
            if row == 27:
                direction = ('Section 29 of the Constitution Act, 1867 is repealed and the following substituted therefor:' if lang == 'en' else
                             'L’article 29 de la Loi constitutionnelle de 1867 est abrogé et remplacé par ce qui suit:')
                basis = 'One-time substitution implemented on 1965-06-02; current CA1867 s29 and official endnote18 preserve its effect. Spent denotes the amending direction, not repeal of the enacted host rule.'
                provisions.append(node(act,lang,['1'],'section',direction,parent=['part','I'],part='I',status='spent',basis=basis,page=431,amends='CA1867/29'))
                provisions.append(node(act,lang,['1','quoted','29'],'quotedSection','',parent=['1'],part='I',status='spent',basis=basis,page=431,quoted_act='CA1867',quoted_path=['29']))
                texts = ([
                    'Subject to subsection (2), a Senator shall, subject to the provisions of this Act, hold his place in the Senate for life.',
                    'A Senator who is summoned to the Senate after the coming into force of this subsection shall, subject to this Act, hold his place in the Senate until he attains the age of seventy-five years.',
                ] if lang == 'en' else [
                    'Sous réserve du paragraphe (2), un sénateur occupe sa place au Sénat sa vie durant, sauf les dispositions de la présente loi.',
                    'Un sénateur qui est nommé au Sénat après l’entrée en vigueur du présent paragraphe occupe sa place au Sénat, sous réserve de la présente loi, jusqu’à ce qu’il atteigne l’âge de soixante-quinze ans.',
                ])
                notes = ['Tenure of place in Senate','Retirement upon attaining age of seventy-five years'] if lang == 'en' else ['Sénateurs nommés à vie','Retraite à l’âge de soixante-quinze ans']
                for index, (text, marginal) in enumerate(zip(texts, notes),1):
                    provisions.append(node(act,lang,['1','quoted','29',str(index)],'quotedSubsection',text,parent=['1','quoted','29'],part='I',marginal=marginal,status='spent',basis=basis,page=431,quoted_act='CA1867',quoted_path=['29',str(index)]))
                short = 'This Part may be cited as the Constitution Act, 1965.' if lang == 'en' else 'Titre abrégé de la présente partie : Loi constitutionnelle de 1965.'
                provisions.append(node(act,lang,['2'],'section',short,parent=['part','I'],part='I',marginal='Short title' if lang=='en' else 'Titre abrégé',page=432))
            elif row == 29:
                direction = ('Subsection 51(2) of the Constitution Act, 1867, as enacted by the British North America Act, 1952, is repealed and the following substituted therefor:' if lang == 'en' else
                             'Le paragraphe 51(2) de la Loi constitutionnelle de 1867, dans la version qu’en donne l’Acte de l’Amérique du Nord britannique, 1952, est abrogé et remplacé par ce qui suit:')
                basis = 'One-time 1975 substitution implemented; its quoted CA1867 s51(2) text was replaced by Constitution Act1999 (Nunavut), s46, as recorded in the current official endnote28. Historical amending direction, not present territorial representation.'
                provisions.append(node(act,lang,['2'],'section',direction,parent=['part','I'],part='I',status='spent',basis=basis,page=439,amends='CA1867/51/2'))
                quote = ('The Yukon Territory as bounded and described in the schedule to chapter Y-2 of the Revised Statutes of Canada, 1970, shall be entitled to one member, and the Northwest Territories as bounded and described in section 2 of chapter N-22 of the Revised Statutes of Canada, 1970, shall be entitled to two members.' if lang == 'en' else
                         'Le territoire du Yukon et les territoires du Nord-Ouest, dans les limites et selon la description qu’en donnent l’annexe du chapitre Y-2 et l’article 2 du chapitre N-22 des Statuts revisés du Canada de 1970, ont droit respectivement à un et à deux députés.')
                provisions.append(node(act,lang,['2','quoted','51','2'],'quotedSubsection',quote,parent=['2'],part='I',status='spent',basis=basis,page=439,quoted_act='CA1867',quoted_path=['51','2'],marginal='Yukon Territory and Northwest Territories' if lang=='en' else 'Territoire du Yukon et territoires du Nord-Ouest'))
                short = 'This Part may be cited as the Constitution Act (No. 1), 1975.' if lang == 'en' else 'Titre abrégé de la présente partie : Loi constitutionnelle n° 1 de 1975.'
                provisions.append(node(act,lang,['3'],'section',short,parent=['part','I'],part='I',marginal='Short title' if lang=='en' else 'Titre abrégé',page=440))
            else:
                introduction = ('Notwithstanding anything in the Constitution Act, 1867, or in any Act amending that Act, or in any Act of the Parliament of Canada, or in any order in council or terms or conditions of union made or approved under any such Act,' if lang == 'en' else
                                'Par dérogation à la Loi constitutionnelle de 1867, aux lois modifiant cette loi, aux lois du Parlement du Canada, aux arrêtés en conseil ou aux termes et conditions d’union pris ou approuvés en vertu de ces lois,')
                provisions.append(node(act,lang,['1'],'section',introduction,parent=['act'],marginal='Constitution of Senate altered' if lang=='en' else 'Modification de la composition du Sénat',page=441))
                texts = ([
                    'the number of Senators provided for under section 21 of the Constitution Act, 1867, as amended, is increased from one hundred and two to one hundred and four;',
                    'the maximum number of Senators is increased from one hundred and ten to one hundred and twelve; and',
                    'the Yukon Territory and the Northwest Territories shall be entitled to be represented in the Senate by one member each.',
                ] if lang == 'en' else [
                    'le nombre de sénateurs prévu à l’article 21 de la Loi constitutionnelle de 1867, dans sa forme modifiée, est porté de cent deux à cent quatre;',
                    'le nombre maximal de sénateurs est porté de cent dix à cent douze; et',
                    'le territoire du Yukon et les territoires du Nord-Ouest ont le droit d’être représentés au Sénat par un sénateur chacun.',
                ])
                for letter, text in zip('abc',texts):
                    basis = ('Fixed 1975 increase implemented; CA1999 (Nunavut) later adds one Senator and adjusts the host maximum. Official CA1867 endnotes11 and17. The numbers104 and112 are historical, not current totals.' if letter in 'ab' else
                             'Continuing territorial entitlement; additional Nunavut representation is separately enacted and reflected in current CA1867 s22.')
                    provisions.append(node(act,lang,['1',letter],'paragraph',text,parent=['1'],status='spent' if letter in 'ab' else 'inForce',basis=basis,page=441))
                definition = ('For the purposes of this Act, the term “Province” in section 23 of the Constitution Act, 1867 has the same meaning as is assigned to the term “province” by section 28 of the Interpretation Act.' if lang == 'en' else
                              'Pour l’application de la présente loi, le terme «province» a, à l’article 23 de la Loi constitutionnelle de 1867, le même sens que dans l’article 28 de la Loi d’interprétation.')
                provisions.append(node(act,lang,['2'],'section',definition,parent=['act'],marginal='“Province”' if lang=='en' else '«Province»',page=441,interpretation_context='Original cross-reference is Interpretation Act RSC1970 cI-23 s28; current Act definition and Nunavut expansion are distinct references; see CA1867 endnote13.'))
                short = 'This Act may be cited as the Constitution Act (No. 2), 1975.' if lang == 'en' else 'Titre abrégé : Loi constitutionnelle n° 2 de 1975.'
                provisions.append(node(act,lang,['3'],'section',short,parent=['act'],marginal='Short title' if lang=='en' else 'Titre abrégé',page=442))
        chain = [dict(source=PDF,provision=f'Appendix II No.{ {27:39,29:41,30:42}[row] }, physical pp.{pages[0]}–{pages[1]}',effect='Official bilingual base text with replaced short title shown separately from italic superseded version.'),
                 dict(source=SCHEDULE,provision=f'CA1982/53 and schedule item{row}',effect=f'Replace short-title section {2 if row==27 else 3} and rename scheduled instrument.')]
        if row == 29:
            chain.insert(1,dict(source=PDF,provision='Appendix II No.43 s31, physical p443',effect='1977 replacement of s3 before its 1982 replacement; retained as provenance.'))
        host_refs = {27:'CA1867 s29, endnote18',29:'CA1867 s51(2), endnote28',30:'CA1867 ss21–23,28; endnotes11–13,17'}
        chain.append(dict(source=M1,provision=host_refs[row],effect='Check implemented amendment and distinguish current host text from the historical direction.'))
        docs.append(dict(common, schedule_item=row,act=act,closure_state='closed',missing_links=[],
                         source_pages=pages,amendment_chain=chain,derived_provisions=provisions,
                         closure_basis='Official bilingual RSC1985 instrument text with all named later short-title replacements applied; current Justice schedule and host consolidation confirm the source chain. Later host amendments do not rewrite the wording of the earlier amending directions.',
                         authenticity_basis='Canadian parliamentary enactment; bilingual official reprint. No committee French redraft used.',
                         superseded_versions_policy='Italic obsolete short-title provisions excluded from current provision count; their source pages and amendment chain remain recorded.'))
    return docs


def main():
    excerpts = source_excerpts()
    docs = make_documents()
    m1 = json.loads((ROOT/'data/corpus.json').read_text())
    for row in [27,29,30]:
        assert any(p['key']==f'CA1982/schedule/{row}' and p['language']=='en' for p in m1)
    assert any(p['key']=='CA1867/29/2' and 'seventy-five' in p['text'] for p in m1)
    documents = dict(documents=docs,reviewed_pdf_pages=[431,432,439,440,441,442,443],
                     extraction_method='Manual bilingual transcription checked against rendered source pages; script regenerates normalized hashes and complete rows.',
                     ocr_corrections=['Physical p440 French short title OCR n°I corrected to visually printed n°1.', 'Line-wrap hyphenation removed; OCR noise not used as source spelling.'],
                     official_reprint_excerpt_sha256={k:hashlib.sha256(v.encode()).hexdigest() for k,v in excerpts.items()})
    output = ROOT/'data/m2/canadian-small.json'
    output.write_text(json.dumps(documents,ensure_ascii=False,indent=2)+'\n')
    print('Canadian small Acts:',[(d['schedule_item'],len(d['derived_provisions'])) for d in docs])


if __name__=='__main__':main()
