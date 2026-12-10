"""Reviewed M2b reference scopes, separate from the shared syntax extractor.

These decisions are author-team source readings. Span and target checks remain in the
common pipeline; successful parsing does not prove the interpretation itself.
"""
from m2b_brn_reference_rules import rules as brn_rules, exclusions as brn_exclusions


def rules(node, closed):
    act, path = node['act'], node['path']
    result = []

    def inside(pattern, targets, reason):
        result.append((pattern, targets, 'annotated', reason))

    def outside(pattern, kind, reason):
        result.append((pattern, None, kind, reason))

    def scheduled(pattern, target, reason):
        if target.split('/')[0] in closed:
            inside(pattern, [target], reason)
        else:
            outside(pattern, 'pendingScheduledDocument', reason + ' Target source chain remains pending; see inventory.')

    if act == 'RupertLandOrder1870':
        if path == ['schedule', 'B', '2']:
            inside(r'Terms, as stated in the Letter from Sir Frederic Rogers of 9th March, 1869',
                   [act + '/schedule/B/1/terms'],
                   'Quoted heading identifies the repeated proposal terms; the official omission pointer refers to the complete earlier included block.')
        if path == ['2']:
            inside(r'the Schedule of the aforesaid Deed of Surrender', [act + '/schedule/C/table'],
                   'The trading-post/acreage table appended to the Deed, not ScheduleA orB of the Order.')
        if path == ['schedule', 'C', 'deed']:
            inside(r'the following Articles', [act + '/schedule/C/' + str(i) for i in range(1, 15)],
                   'Fourteen numbered surrender conditions immediately following the deed recitals.')
    if act == 'OntarioBoundaryAct1889':
        inside(r'the schedule to this Act', [act + '/schedule'], 'The address incorporated by the1889Act; not a later boundary-extension instrument.')

    if act in {'AlbertaAct1905', 'SaskatchewanAct1905'}:
        for name, pattern in [
            ('AlbertaAct1905', r'\bAlberta Act\b|Loi sur l[’\']Alberta'),
            ('SaskatchewanAct1905', r'\bSaskatchewan Act\b|Loi sur la Saskatchewan'),
        ]:
            if node['kind'] != 'act':
                scheduled(pattern, name + '/act', 'Named founding Act, with original enacted-language witnesses.')
        if path == ['3']:
            outside(r'Constitution Acts,? 1867 to 1886|Lois constitutionnelles de 1867 à 1886',
                    'constitutionalCollection', 'Collective statutory short title; not a citation to a single Act or a claim to enumerate every constitutional instrument in that period.')
        if path == ['5']:
            outside(r'chapter 60 of the statutes of 1903|chapitre 60 des statuts de 1903',
                    'historicalOutOfScopeProvision', 'Historical federal representation statute, 1903 c60; outside the frozen schedule.')
            outside(r'that part of the schedule to the said Act|la partie de l[’\']annexe de la dite loi',
                    'historicalOutOfScopeProvision', 'North-West electoral portion of the1903c60 schedule, not the founding Act electoral schedule.')
        if path == ['13']:
            inside(r'the schedule to this Act|l[’\']annexe (?:de|à) la présente loi', [act + '/schedule'],
                   'The founding Act expressly points to its own first-election schedule.')
        if path[:1] == ['17']:
            inside(r'(?:paragraph|alinéa)\s*\(?1\)?|(?:paragraph|paragraphe|alinéa)\s*\(?3\)?',
                   ['CA1867/93/' + ('1' if path[-1] == '1' else '3')],
                   'School-rights substitution/interpreting direction expressly identifies CA1867s93; the numbered paragraph is a host paragraph, not a founding Act section.')
            inside(r'(?:section|article) 93(?: (?:of the Constitution Act, 1867|de la Loi constitutionnelle de 1867))?',
                   ['CA1867/93'], 'Express CA1867s93 host provision; later shorthand retains the same referent.')
            if path == ['17', '1']:
                inside(r'the following paragraph|l[’\']alinéa suivant', [act + '/17/1'],
                       'The immediately following provincial replacement is contained in this source subsection; this edge does not assert identity with the general M1s93(1) wording.')
                outside(r'chapters 29 and 30 of the Ordinances of the North-west Territories, passed in the year 1901|chapitres 29 et 30 des ordonnances des territoires du Nord-\s*Ouest (?:rendues|passées) en l[’\']année 1901',
                        'historicalOutOfScopeProvisions', '1901territorial school ordinances, outside the constitutional schedule.')
                outside(r'the said ordinances|les dites ordonnances', 'historicalOutOfScopeProvisions',
                        'Same1901territorial school ordinances.')
            if path == ['17', '2']:
                outside(r'the said chapter 29|dit chapitre 29', 'historicalOutOfScopeProvision',
                        '1901territorial school ordinance chapter29, not a constitutional section.')
            if path == ['17', '3']:
                outside(r'(?:the said )?chapters 29 and 30|(?:dits )?chapitres 29 et 30',
                        'historicalOutOfScopeProvisions', 'Same1901territorial school ordinances defined in subsection17(1).')
        if path == ['21']:
            outside(r'The North-west Irrigation Act, 1898|Acte d[’\']irrigation du Nord-Ouest,? 1898',
                    'historicalOutOfScopeProvision', 'Historical1898federal irrigation enactment; not a scheduled Act.')
        if path == ['23']:
            scheduled(r'the conditions under which that company surrendered Rupert[’\']s Land to the Crown|les conditions sous lesquelles cette compagnie a rétrocédé la Terre de Rupert à la Couronne',
                      'RupertLandOrder1870/schedule/C', 'Descriptive incorporation of the Hudson Bay surrender conditions in the Deed; container reference, not a claim that every clause has present executory effect.')
        if path == ['24'] and node['status'] != 'repealed':
            outside(r'section 16 of the contract set forth in the schedule to chapter 1 of the statutes of 1881, being an Act respecting the Canadian Pacific Railway Company|l[’\']article 16 du contrat dont une traduction forme la «cédule» du chapitre 1\s*er des statuts de 1881, intitulé Acte concernant le chemin de fer Canadien du Pacifique',
                    'historicalOutOfScopeProvision', 'CPR1881contract section16 is outside this corpus; it must not resolve to founding Act section16.')
    return result + brn_rules(node, closed)


def exclusions(node):
    act = node['act']
    path = node['path']
    result = brn_exclusions(node)
    if node['kind'] == 'act' and act in {'BritishColumbiaTerms1871', 'PrinceEdwardIslandTerms1873'}:
        result.append(dict(pattern=r'\bTerms\b', reason='Own Act title, not a separate cross-reference.'))
    if act == 'StatuteWestminster1931' and path == ['6']:
        result.append(dict(pattern=r'a suspending clause', reason='Generic description of a legislative suspension mechanism, not an identified provision reference.'))
    if act == 'CA1930' and node['kind'] == 'heading':
        result.append(dict(pattern=r'^Financial Terms$', reason='Own printed subject heading, not a reference to numbered Terms.'))
    if act == 'RupertLandOrder1870':
        if path == ['schedule', 'B', '1', 'terms']:
            result.append(dict(pattern=r'^Terms', reason='Own printed heading of this included proposal-terms block.'))
        if path in [['preamble', 'surrender'], ['schedule', 'C', 'deed'], ['schedule', 'C', 'execution']]:
            result.append(dict(pattern=r'\bparts\b', reason='Geographic parts of British North America in the surrender description.'))
        if path == ['schedule', 'C', 'table']:
            result.append(dict(pattern=r'^THE SCHEDULE ABOVE REFERRED TO', reason='Printed heading identifying this table itself, not a further cross-reference.'))
    if act == 'BritishColumbiaTerms1871':
        if path == ['10']:
            result.append(dict(pattern=r'\bparts\b', reason='Unnumbered portions ofCA1867 excluded by applicability, not a named legislative Part.'))
        if path == ['12']:
            result.append(dict(pattern=r'\bclass\b', reason='First-class graving dock is a quality description, not a numbered statutory class.'))
    if act == 'OntarioBoundaryAct1889' and path == ['schedule', '2']:
        result.append(dict(pattern=r'\bpart\b', reason='Geographic river/bay portion in the boundary description.'))
    if act == 'PrinceEdwardIslandTerms1873' and path == ['schedule', 'terms', '14']:
        result.append(dict(pattern=r'\bparts\b', reason='Unnumbered portions ofCA1867 qualified by province applicability, not a named legislative Part.'))
    if act not in {'AlbertaAct1905', 'SaskatchewanAct1905'}:
        return result
    if path in [['preamble'], ['6', '1'], ['16', '2'], ['16', '4', 'b']]:
        result.append(dict(pattern=r'\bpart\b', reason='Reviewed geographic, fractional or quantitative use of part; not a legislative Part.'))
    if path[:1] == ['17']:
        result.append(dict(pattern=r'\bclass\b', reason='Class of persons or schools in the school-rights clause; not an enumerated legislative class.'))
    if path == ['schedule']:
        result.append(dict(pattern=r'\bparts\b', reason='Geographic parts and portions of the province in the electoral-schedule introduction.'))
    return result
