"""Reviewed scope annotations for boundary/resource/Newfoundland texts.

Exact span matching and target existence are checked by the common extractor.
External references remain explicit external edges, never fabricated targets.
"""
import re


# Source-bounded citations, independently checked against every numbered
# Term/Terms occurrence in the retained Newfoundland text. The cross-Term
# paragraph 33(j) citation is handled first below so its narrower target wins.
NL_NUMBERED_TERM_REFERENCES = {
    ('term', '22', '6'): [
        (r'Terms eleven, twelve, thirteen and eighteen', (11, 12, 13, 18)),
    ],
    ('term', '24', '1'): [(r'Term twenty-five', (25,))],
    ('term', '25', '2'): [
        (r'Term thirty-one', (31,)),
        (r'Term thirty-three', (33,)),
    ],
    ('term', '27', '5'): [(r'Term twenty-six', (26,))],
    ('term', '33', 'j'): [(r'Term thirty-four', (34,))],
    ('term', '40'): [
        (r'Terms thirty-eight, forty-one, and forty-two', (38, 41, 42)),
    ],
}


def rules(node, closed):
    act,p,s=node['act'],node['path'],node['text']
    result=[]
    def inside(pattern,targets,reason):
        result.append((pattern,targets,'annotated',reason))
    def outside(pattern,reason,kind='historicalOutOfScopeProvision'):
        result.append((pattern,None,kind,reason))
    def named(pattern,target,reason):
        if target.split('/')[0] in closed or target.startswith(('CA1867/','CA1982/')): inside(pattern,[target],reason)
        else: outside(pattern,reason+' Source chain pending.','pendingScheduledDocument')
    if act not in {'OntarioBoundaryAct1889','CA1930','NewfoundlandAct1949'}: return result
    if act=='OntarioBoundaryAct1889':
        inside(r'the schedule to this Act',[act+'/schedule'],'The address attached to the1889Act.')
        outside(r'Act 23 Victoria, chapter 21','Province of Canada1860boundary-survey Act, outside the scheduled corpus.')
        return result
    inside(r'(?:the |l[’\'])?[Ss]chedule to this Act|annexe de la présente loi',[act+'/schedule'],'The schedule of this specific Imperial Act.')
    if act=='NewfoundlandAct1949':
        if p in [['longTitle'],['preamble'],['1'],['2'],['3','2'],['schedule','preamble']]:
            inside(r'Terms of Union(?: of Newfoundland with Canada)?|conditions de l[’\']union de Terre-Neuve au Canada',
                   [act+'/schedule'],
                   'Named reference to the enacted Terms of Union schedule, including references outside its numbered Terms.')
        if p==['schedule','preamble']:
            inside(r'the terms hereinafter set forth',[act+'/schedule'],
                   'The final agreed terms printed in this schedule, distinct from the earlier negotiation proposals described in the same preamble.')
        if p==['2']:
            inside(r'the preceding section',[act+'/1'],'Immediately preceding confirmation provision.')
            outside(r'section three thereof','Section3 of the NewfoundlandAct1933, external to this1949Act.')
        inside(r'(?:the |l[’\'])?annexe de la présente loi',[act+'/schedule'],'Structural French schedule container; only enacted French amendments are represented.')
        if p[:1]==['term']:
            term=p[1]
            if p==['term','6','1']: inside(r'the Schedule to these Terms',[act+'/electoralSchedule'],'Electoral schedule attached to the Terms, distinct from Act schedule container.')
            for word,num in [('one','1'),('two','2'),('three','3')]:
                inside(r'paragraph '+word+r'(?: of this Term)?',[act+'/term/'+term+'/'+num],'Paragraph of the current Term; scoped to that Term.')
            if 'this paragraph' in s:
                inside(r'this paragraph',[node['key']],'Current paragraph as printed in the Terms.')
            if p==['term','34']: inside(r'paragraph \(j\) of Term thirty-three',[act+'/term/33/j'],'Explicit cross-Term paragraph reference.')
            if p==['term','6','2']:
                inside(r'the foregoing',[node['key']],
                       'The preceding writ-issuance and poll-date powers within this same paragraph qualify the application of by-election laws.')
            if p==['term','24','2','a']:
                inside(r'the foregoing restriction',[node['key']],
                       'The preceding eight-year withdrawal restriction within this same paragraph.')
            if p==['term','34','d']:
                inside(r'the foregoing provisions',[act+'/term/34/'+x for x in ['a','b','c']],
                       'The three preceding building-allocation paragraphs of Term 34; not earlier Terms or the entire Act.')
            for pattern,numbers in NL_NUMBERED_TERM_REFERENCES.get(tuple(p), []):
                inside(pattern,[act+'/term/'+str(number) for number in numbers],
                       'Explicit numbered Newfoundland Terms within the Terms of Union schedule; not sections of the enclosing Act.')
            if p==['term','17','1']:
                inside(r'section ninety-three of the Constitution Act, 1867|(?:l[’\'])?article quatre-vingt-treize de la Loi constitutionnelle de 1867',['CA1867/93'],'Education Term replaces the application of CA1867s93 in this province.')
            if p==['term','38','f']: outside(r'sections six, seven, and eight of The Veterans Rehabilitation Act','Historical federal veterans statute, not Newfoundland Terms6–8.')
        if p[:1]==['electoralSchedule']:
            inside(r'this Schedule',[act+'/electoralSchedule'],'The electoral schedule itself.')
        outside(r'Constitution Acts,? 1867 to 1940','Collective short title, not one provision or a complete present-day constitutional inventory.','constitutionalCollection')
        outside(r'(?:Part IV of (?:The |the )?)?(?:The |the )?(?:Dominion Elections Act, 1938|List of Electors Act, 1947|Election Act, 1913|Loan Act, 1933|War Veterans Allowance Act, 1946|Veterans[’\'] Land Act, 1942|Unemployment Insurance Act, 1940|Veterans[’\'] Business and Professional Loans Act|Veterans Insurance Act|War Service Grants Act, 1944|Veterans Rehabilitation Act|Family Allowances Act, 1944|Canada Shipping Act, 1934|National Housing Act, 1944|National Physical Fitness Act|Old Age Pensions Act|Merchant Seamen Compensation Act|Newfoundland Act, 1933)','Named historical statute outside the frozen constitutional corpus; not the Newfoundland Act1949 itself.')
        outside(r'all orders, rules, and regulations|such orders, rules, or regulations','Unspecified subordinate legislation continued conditionally by the Terms.','genericLegislation')
        outside(r'classes of subjects','Generic classes of provincial legislative competence, not an explicit numbered reference.','genericConstitutionalCompetence')
        outside(r'Act 22 George V, Chapter 7.*','Historical Newfoundland electoral-district statute and its cited predecessor; neither is in this corpus.')
        if p[:1]==['term']:
            inside(r'\bthis Term\b|la présente clause',[act+'/term/'+p[1]],'Current numbered Term, not an Act section.')
            inside(r'\b(?:these Terms|Terms of Union)\b',[act+'/schedule'],'The whole Terms of Union schedule.')
        return result
    # Natural-resource agreements are independent numbered scopes within CA1930.
    if p[:1]!=['schedule'] or len(p)<2: return result
    agreement=p[1]; pref=act+'/schedule/'+agreement
    top=len(p)==3 and re.fullmatch(r'\d+[A-Za-z]?',p[2])
    curr=p[2] if top else None
    if curr is not None and curr=={'1':'24','2':'24','3':'26','4':'26'}.get(agreement):
        preceding=[str(i) for i in range(1,int(curr))]
        # Retained current insertions are part of the preceding provisions too.
        if agreement=='2': preceding.insert(preceding.index('20'),'19a')
        if agreement=='3': preceding.insert(preceding.index('21'),'20A')
        inside(r'the foregoing provisions of this agreement|les dispositions précédentes de la présente convention',
               [pref+'/'+number for number in preceding],
               'All preceding numbered provisions of this same resource agreement, including the retained Alberta 19a or Saskatchewan 20A insertion where applicable.')
    if (agreement,curr) in {('3','17'),('4','20')}:
        park_end={'3':17,'4':20}[agreement]
        inside(r'the foregoing provisions of this agreement on the subject of parks|les dispositions précédentes de la présente convention au sujet des parcs',
               [pref+'/'+str(i) for i in range(14,park_end)],
               'Only the preceding national-park provisions: Saskatchewan 14–16 or British Columbia 14–19; not every earlier resource paragraph.')
    if p==['schedule','1','subschedule','1','unnumbered','5','1','unnumbered','3']:
        inside(r'either \(1\) or \(2\) above|paragraphes \(1\) ou \(2\)',[pref+'/subschedule/1/unnumbered/5/1/unnumbered/2/'+x for x in ['1','2']],'Two immediately preceding alternatives in the1922WinnipegRiveragreement; not the1930Manitoba/Albertagreementcontainers.')
    if agreement in {'1','2','3'}:
        if curr=='5':
            outside(r'clause three of the said agreement|clause trois de ladite convention',
                    'Clause 3 of the Crown–Hudson’s Bay Company agreement of 23 December 1924, approved by Order in Council P.C. 2158 of 19 December 1924; outside this corpus, not paragraph 3 of the 1930 resource agreement.')
        named(r'section one hundred and nine of the British North America Act, 1867|(?:l[’\'])?article cent neuf de l[’\']Acte de l[’\']Amérique (?:britannique du Nord|du Nord britannique),? 1867','CA1867/109','Express constitutional Crown-property clause.')
        named(r'the tenth head of section ninety-two of the British North America Act, 1867|la dixième catégorie mentionnée dans l[’\']article quatre-vingt-douze de l[’\']Acte de l[’\']Amérique (?:britannique du Nord|du Nord britannique),? 1867','CA1867/92/10','Express local-works head of legislative authority, including its federal exceptions.')
        outside(r'sections twenty-two and twenty-three of (?:The |the )?Act to amend and consolidate the several Acts respecting Public Lands|articles vingt-deux et vingt-trois de l[’\']Acte à l[’\']effet d[’\']amender et refondre les divers actes concernant les terres (?:de la Puissance|fédérales)','Historical1879Dominion public-lands enactment, not agreement paragraphs22–23.')
        outside(r'section (?:37|thirty-seven) of the Dominion Lands Act|(?:l[’\'])?article trente-sept de la Loi des terres fédérales','Dominion Lands Act RSC1927c113s37; source of school lands, outside the scheduled corpus.')
        outside(r'section four of the Dominion Water Power Act|(?:l[’\'])?article quatre de la Loi des forces hydrauliques du Canada','RSC1927c210s4 is an external water-power statute.')
        indian={'1':'12','2':'11','3':'11'}[agreement]
        if curr==indian:
            outside(r'paragraphs? one to six inclusive and of paragraphs? eight|paragraphes un [aà] six inclusivement et du paragraphe huit','Canada–Ontario agreement of 24 March 1924, confirmed by 14–15 George V, chapter 48; its paragraphs 1–6 and 8 are outside this corpus, not paragraphs of this 1930 agreement.')
            outside(r'(?:the )?said paragraphs|(?:les )?dispositions desdits paragraphes','The same external 24 March 1924 Canada–Ontario agreement paragraphs 1–6 and 8, confirmed by 14–15 George V, chapter 48.')
            inside(r'the last preceding clause|la clause précédente',[pref+'/'+str(int(indian)-1)],'The immediately preceding Indian-reserve paragraph of this 1930 agreement: Manitoba 11, Alberta 10 or Saskatchewan 10; distinct from the incorporated external 1924 agreement.')
        if curr:
            inside(r'this paragraph|présent alinéa',[node['key']],'Self-reference to the present numbered agreement paragraph.')
        if agreement=='1':
            named(r'section thirty of the Manitoba Act|(?:l[’\'])?article trente de (?:l[’\']Acte|la Loi) du Manitoba','ManitobaAct1870/30','Historical recital quotes ManitobaAct s30; target status must come from a source-closed provision, never from the recital alone.')
            outside(r'section five of the statute two George the Fifth chapter thirty-two|(?:l[’\'])?article cinq du statut deux George V,? chapitre trente-deux','Manitoba Boundaries Extension Act1912c32s5, outside scheduled corpus.')
            if curr=='8': inside(r'the schedule hereto|l[’\']annexe (?:ci-jointe|des présentes|aux présentes)',[pref+'/subschedule/1'],'Attached1922Canada-Ontario-Manitoba Winnipeg River agreement.')
            if curr=='15': outside(r'the schedule to the Dominion Forest Reserves and Parks Act|l[’\']annexe de la Loi des réserves forestières et des parcs fédéraux','External forest-reserves/parks enactment schedule.')
        else:
            founding={'2':'AlbertaAct1905','3':'SaskatchewanAct1905'}[agreement]
            if p[2:] == ['unnumbered','7'] and agreement=='2' or p[2:] == ['unnumbered','8'] and agreement=='3':
                named(r'this Act|la présente loi',founding+'/act','Within the quoted foundingActsection21: thisAct refers to that foundingAct, not CA1930.')
                outside(r'any Act of the Parliament of Canada with respect to road allowances and roads or trails in force immediately before the coming into force of','Open class of road statutes referred to in the quoted foundingAct; following thisAct separately points to the foundingAct.','genericLegislation')
            name={'2':r'(?:The |the )?Alberta Act|l[’\']Acte de l[’\']Alberta','3':r'(?:the )?Saskatchewan Act|l[’\']Acte de la Saskatchewan'}[agreement]
            named(r'(?:subsection one of section twenty of (?:The |the )?'+('A[l]?berta' if agreement=='2' else 'Saskatchewan')+r' Act|(?:le )?premier paragraphe de l[’\']article vingt de l[’\']Acte de '+('l[’\']A[l]?berta' if agreement=='2' else 'la Saskatchewan')+')',founding+'/20/1','Founding Act subsidy replaced by this resource agreement.')
            named(r'(?:section twenty-one of (?:The |the )?'+('A[l]?berta' if agreement=='2' else 'Saskatchewan')+r' Act|(?:l[’\'])?article vingt et un de l[’\']Acte de '+('l[’\']A[l]?berta' if agreement=='2' else 'la Saskatchewan')+')',founding+'/21','Founding Act Crown-resource reservation qualified by CA1930agreement.')
            if agreement=='3':
                named(r'the said section of the Saskatchewan Act|ledit article de l[’\']Acte de la Saskatchewan',founding+'/21','Anaphoric recital refers back to foundingActs21, not CA1930s21.')
                outside(r'section fifty-five of the Supreme Court Act|(?:l[’\'])?article cinquante-cinq de la Loi de la Cour suprême','Historical RSC1927SupremeCourt reference jurisdiction, external statute.')
                outside(r'certain sections of the Saskatchewan Act and the Dominion Lands Acts|certains articles de la Loi de la Saskatchewan et la Loi des terres fédérales','Unspecified sections in a reservation of rights; no exact numbered target is supplied.','genericLegislation')
            if agreement=='2' and curr=='14': inside(r'the schedule hereto|the said schedule|l[’\']annexe (?:ci-jointe|des présentes|aux présentes)|ladite annexe',[pref+'/subschedule/1'],'Attached Alberta parks list.')
        if curr in {'14','15'}: inside(r'paragraph three of this agreement|(?:du )?troisième paragraphe de la présente convention',[pref+'/3'],'Current agreement paragraph3; no cross-province scope.')
        if curr=='22' and agreement=='2': inside(r'paragraph twenty hereof|paragraphe vingt des présentes',[pref+'/20'],'SameAlbertagreement financial paragraph20.')
        if curr=='24' and agreement=='3':
            inside(r'the last preceding paragraph|paragraphe précédent',[pref+'/23'],'Immediately preceding SupremeCourt reference paragraph.')
            inside(r'paragraph twenty-one hereof|paragraphe vingt et un des présentes',[pref+'/21'],'SameSaskatchewanagreement financial paragraph21.')
        outside(r'Part (?:I|One) of the Inquiries Act|Partie I de la Loi des enquêtes','Historical federal Inquiries Act PartI, outside constitutional corpus.')
    if agreement=='4':
        named(r'paragraph eleven of the Terms of Union(?: aforesaid)?|paragraphe onze des Conditions de l[’\']Union(?: susdites)?','BritishColumbiaTerms1871/11','BritishColumbia1871Term11 railway/annualpayment provision; distinct from1930paragraph11.')
        if curr in {'9','11'}:
            inside(r'the foregoing paragraphs of this agreement|paragraphes précédents de la présente convention',[pref+'/'+str(i) for i in range(1,int(curr))],'All earlier numbered paragraphs in the sameBCagreement.')
        if curr=='9':
            inside(r'this clause|la présente clause',[node['key']],
                   'Self-reference to British Columbia agreement paragraph 9, which reserves the wharves and adjacent lands.')
        if curr=='14':
            inside(r'the foregoing clauses of this agreement|clauses ci-dessus de la présente convention',
                   [pref+'/'+str(i) for i in range(1,14)],
                   'British Columbia agreement paragraphs 1–13; paragraph 14 qualifies their effect concerning national-park lands.')
        if curr=='19': inside(r'paragraphs one to five of this agreement|paragraphes un à cinq de la présente convention',[pref+'/'+str(i) for i in range(1,6)],'ExplicitBCparagraph1–5 range.')
        inside(r'Schedule One to this agreement|première annexe de la présente convention',[pref+'/subschedule/1'],'BCattachedwharflocations table.')
        inside(r'Schedule Two to this agreement|deuxième annexe de la présente convention',[pref+'/subschedule/2'],'BCattachednationalparks descriptions.')
    if curr=='6' and agreement in {'1','2','3'}:
        outside(r'articles vingt-deux et vingt-trois','Historical1879publiclandsActsections22–23, not agreement paragraphs.')
    outside(r'Part (?:I|One) of the Inquiries Act|Partie I de la Loi des enquêtes','Historical federal Inquiries Act PartI, outside constitutional corpus.')
    # Named external Acts in the source XML remain out of corpus. More specific
    # numbered references above win before these title-only patterns.
    outside(r'(?:The |the )?(?:North[-Ww]est Irrigation Act,? 1898|Irrigation Act|Dominion Water Power Act|Dominion Lands Acts?|Dominion Forest Reserves and Parks Act|Supreme Court Act|Inquiries Act|Lac Seul Conservation Act|Lake of the Woods Regulation Act)|(?:l[’\'])?(?:Acte d[’\']irrigation du Nord-Ouest,? 1898|Loi (?:des terres fédérales|des forces hydrauliques du Canada|des réserves forestières et des parcs fédéraux|de la Cour suprême|des enquêtes))','Named federal resource/administration enactment outside the frozen scheduled corpus.')
    return result


def exclusions(node):
    if node['act'] not in {'OntarioBoundaryAct1889','CA1930','NewfoundlandAct1949'}: return []
    # Formal PartI/IV references have already been consumed by exact rules.
    # Lowercase remaining uses were read in context: land portions, agreements'
    # parties, fractions, or taking property; none is a named legislative Part.
    result=[]
    if node['kind'] in {'heading','schedule'} and re.search(r'\bterms?\b',node['text'],re.I):
        result.append({'pattern':r'\bTerms?\b','reason':'Printed heading of this provision or schedule itself; not a cross-reference to another Term.'})
    if node['act']=='NewfoundlandAct1949' and node['path']==['schedule','preamble']:
        result.append({'pattern':r'a statement of terms|the proposed terms|the final terms and arrangements',
                       'reason':'Historical description of pre-Union negotiations, without identifying a provision in the enacted schedule; the final terms hereinafter set forth are separately resolved.'})
    if node['act']=='NewfoundlandAct1949' and node['path']==['term','24','2']:
        result.append({'pattern':r'the following conditions',
                       'reason':'Structural introduction of the immediately nested paragraphs 24(2)(a)–(c), already represented by parent-child relations; not a separate cross-reference occurrence.'})
    if node['kind']=='schedule':
        result.append({'pattern':r'^(?:PREMIÈRE|DEUXIÈME) ANNEXE','reason':'Printed label of the current subschedule itself, not a cross-reference.'})
    if node['act']=='CA1930' and node['path'] in [['schedule','4','unnumbered','4'],['schedule','4','unnumbered','7']]:
        result.append({'pattern':r'of the (?:First|Second) Part','reason':'Party designation in the agreement preamble, not a legislative Part.'})
    return result+[{'pattern':r'(?-i:\bpart(?:s)?\b)','reason':'Reviewed ordinary geographic, fractional, or party-of-agreement use; not a named legislative Part.'}]
