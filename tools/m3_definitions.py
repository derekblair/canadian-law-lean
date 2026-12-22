#!/usr/bin/env python3
"""The definition graph of the pinned Criminal Code, offline, tranche by tranche.

Inputs: the pinned XML (whole-Code text, both languages) and the census, the
tranche plan and the nodes of each built tranche (m3_tranches). Output:
data/m3/definitions.json for tranche 1 and data/m3/tranche<n>/definitions.json
for tranche n >= 2. Tranche 1's graph is the base; tranche n's file records
only its new term nodes and surface forms (ids continue the joined lists),
its use sites and its findings, so every earlier certificate stays valid.

index     Every definition site in the whole Code, in both languages. A site is a
          Definition element, or an in-text definition marked by the source's own
          defined-term markup ("For the purposes of this Act, counsel includes …")
          or, where it adopts another definition, by its reference markup ("In this
          section, computer data has the same meaning as in subsection 342.1(2)").
          Each site carries the scope its text states: the citations of its lead-in
          ("In this Act", "The following definitions apply in this Part", "For the
          purposes of this section and sections 27.1, 76 and 77"), except those of an
          opening exception clause ("Subject to subsection (3), consent means …",
          "Sous réserve du paragraphe (3), …"), which qualify the definition and do
          not say where it applies; and the purpose clause that follows the
          definiendum ("consent means, for the purposes of sections 271, 272 and
          273, …"). The shared citation grammar parses that scope into roots: the
          Act, a Part, or census units.

terms     Term nodes. These are the terms defined in the built tranches. They
          also include later-tranche terms that reach built text: by stated
          scope (subsection 467.1(1) applies "in this Act"), by incorporation
          ("has the same meaning as in subsection 83.01(1)"), or by an explicit
          pointer ("a judge as defined in section 493"). Incorporation links say
          which term node a definition adopts.

uses      Every occurrence, in the English text of a tranche-n provision, of a
          term-node surface form. Each is resolved:
            mention  the term named inside a definition citation ("paragraph (a)
                     of the definition Attorney General in section 2");
            pointer  a term followed by an explicit pointer ("public officer
                     within the meaning of subsection 25.1(1)"). It resolves to the
                     term nodes the pointed unit defines, or is external;
            scope    otherwise. It resolves to the term nodes whose stated scope
                     contains the site, and a narrower scope displaces an Act-wide
                     one. No covering scope leaves the use ungoverned.
          Several governing term nodes with different meanings make a use
          ambiguous. That is reported, not decided. The rule reads the scope a
          definition states, not its status: a definition printed as repealed
          still has a term node, and the uses it is given are listed.

elsewhere Occurrences, in tranche-n text, of terms the Code defines only for
          later tranches. These are the used-but-undefined findings.

Matching is textual. A term node's surface forms are the term as printed, the
regular plural of its head noun, and the reviewed grammatical forms in FORMS
(Interpretation Act, s. 33(3)). A capitalized form of a lower-case term counts
only at the start of a sentence. Some text is not searched:
  - marginal notes, which form no part of the enactment (Interpretation Act, s. 14);
  - headings and titles;
  - the definiendum at its own definition site;
  - other-language equivalents and named statutes;
  - self-references ("this Act");
  - anaphoric instrument phrases ("of that Act");
  - full treaty titles ("Convention for the Suppression of Unlawful Acts …").
Whether an occurrence carries the defined sense ("unless the context otherwise
requires") is interpretation and is not decided. Use sites are located in the
English working text. French term nodes are built in parallel, and French
incorporations are checked against the English ones.
"""
from collections import Counter, defaultdict
import json
import re

from m3_citations import EXTERNAL_ANAPHOR, SELF_PATTERN, CodeIndex, parse
from m3_extract import LANGUAGES, REFERENCE_LEAD, definition_keys, definition_record, \
    in_text_terms as _in_text_terms, units, unit_text
from m3_tranches import BUILT, data_dir, nodes as tranche_nodes
from m3_xml import ACT, ROOT, body_items, label_component, load, own_text

DATA = ROOT / 'data' / 'm3'
OWN = {'en': 'DefinedTermEn', 'fr': 'DefinedTermFr'}
# An explicit pointer after a term: "a judge as defined in section 493".
POINTER = re.compile(r',? (?:as defined in|within the meaning of|as those terms are defined in) ')
# A definition adopting another's meaning ("has the same meaning as in subsection 467.1(1)").
SAME_MEANING = re.compile(r'\b(?:has|have) the same meanings? as (in )?')
# A treaty named by its full title, up to "done at" / "signed at".
TITLE = re.compile(r'\b(?:Convention|Protocol|Agreement|Treaty|Covenant)\s+(?:for|on|against|among|between|'
                   r'concerning|relating)\b.*?(?=, (?:done|signed|adopted|concluded|opened for signature) at\b)')
UNSEARCHED_KINDS = {'act', 'part', 'heading'}
UNSEARCHED_KEYS = {f'{ACT}/longTitle'}

# Reviewed grammatical forms beyond the term and its regular plural (Interpretation
# Act s. 33(3): other grammatical forms of a defined word have corresponding
# meanings), keyed by (definition site, term). "everyone" is the closed spelling of
# "every one", whose definition itself extends to "similar expressions". The verb
# counsel of s. 22(3) takes verb forms; the noun counsel of s. 2 does not.
FORMS = {
    ('2/def/every-one', 'every one'): ['everyone'],
    ('2/def/steal', 'steal'): ['steals', 'stealing', 'stole', 'stolen'],
    ('22/3', 'counsel'): ['counsels', 'counselled', 'counselling'],
}
# Terms whose regular plural is not a form of the defined word (mass nouns, verbs,
# proper names and adjectival phrases).
NO_PLURAL = {'every one', 'person', 'owner', 'Canadian Forces', 'public stores', 'associated personnel',
             'United Nations personnel', 'military', 'military law', 'steal', 'counsel', 'environment',
             'extreme intoxication', 'bodily harm', 'nuclear material', 'radioactive material',
             'mental disorder', 'unfit to stand trial', 'space flight', 'flight', 'writing', 'day', 'night',
             'cattle', 'Lunar Gateway', 'Space Station', 'Convention', 'Agreement', 'property', 'ammunition',
             'prohibited ammunition', 'Her Majesty', 'Attorney General of Canada'}
IRREGULAR = {'person': 'persons', 'child': 'children', 'Attorney General': 'Attorneys General'}
# Definitions that apply only under a stated condition, which is interpretation and
# is not evaluated: a use these alone govern is reported as conditional.
CONDITIONS = {('2.1', term): 'when used in relation to those words and expressions'
              for term in ('authorization', 'licence', 'registration certificate')}


def load_json(name):
    return json.loads((DATA / name).read_text())


# --- surface forms -------------------------------------------------------------

def plural(term):
    if term in IRREGULAR:
        return IRREGULAR[term]
    words = term.split(' ')
    head = words.index('of') - 1 if 'of' in words[1:] else len(words) - 1
    word = words[head]
    if re.search(r'(?:s|x|z|ch|sh)$', word):
        words[head] = word + 'es'
    elif re.search(r'[^aeiou]y$', word):
        words[head] = word[:-1] + 'ies'
    else:
        words[head] = word + 's'
    return ' '.join(words)


def surfaces(term, site_path):
    """{surface: counts only sentence-initially?} for one term node."""
    forms = {term}
    if term not in NO_PLURAL:
        forms.add(plural(term))
    forms.update(FORMS.get((site_path, term), []))
    out = {form: False for form in forms}
    for form in forms:
        if form[0].islower():
            out[form[0].upper() + form[1:]] = True
    return out


class Matcher:
    """Longest-first, non-overlapping occurrences of surface forms."""

    def __init__(self, forms):
        self.forms = forms                               # surface -> sentence-initial only?
        alternatives = sorted(forms, key=len, reverse=True)
        self.pattern = re.compile(r'(?<![\w’\'-])(?:' + '|'.join(map(re.escape, alternatives)) + r')(?![\w-])')

    def find(self, text, excluded):
        for m in self.pattern.finditer(text):
            if any(m.start() < b and a < m.end() for a, b in excluded):
                continue
            if self.forms[m.group()] and m.start() and not re.search(r'[.?!:]\s+$', text[:m.start()]):
                continue
            yield m.start(), m.end(), m.group()


# --- whole-Code definition index -----------------------------------------------

def code_units(root, language, keys):
    for division, item in body_items(root):
        if item.tag != 'Section':
            continue
        label = label_component(item.findtext('Label'))
        text, spans = own_text(item)
        yield {'section': label, 'division': division, 'path': label, 'kind': 'section',
               'parent': '', 'text': text, 'spans': spans, 'element': item}
        for element, kind, path, parent in units(item, [label], keys):
            if kind == 'transparent':
                continue
            text, spans = unit_text(element, kind)
            yield {'section': label, 'division': division, 'path': '/'.join(path), 'kind': kind,
                   'parent': '/'.join(parent), 'text': text, 'spans': spans, 'element': element}


# An opening exception clause of a definition's lead-in: "Subject to subsection (3), …",
# "Notwithstanding the definition evidence in section 118, …", "Sous réserve du paragraphe (3), …".
# Its citations exclude or qualify; they do not state where the definition applies. The clause ends at
# the first comma outside parentheses ("Subject to subsection (2), for the purposes of sections 830
# to 838, appeal court means …": the second citation states the scope).
EXCEPTION_OPENER = {
    'en': re.compile(r'\s*(?:Subject to|Notwithstanding|Despite|Except (?:as|where|that))\b'),
    'fr': re.compile(r'\s*(?:Sous réserve\b|Nonobstant\b|Malgré\b|Sauf\b|Hormis\b)'),
}
# A purpose clause directly after the definiendum, with or without a linking verb: "consent means,
# for the purposes of sections 271, 272 and 273, …"; "evidence, for the purposes of this section,
# does not include …". It states the scope where the lead-in states none.
PURPOSE_CLAUSE = {
    'en': re.compile(r'\s*(?:means|includes?|has the same meanings? as)?\s*,?\s*for the purposes? of '),
    'fr': re.compile(r'\s*(?:s’entend(?:ent)?|consiste(?:nt)?|vise(?:nt)?|désigne(?:nt)?|comprend(?:ent)?)?\s*,?\s*'
                     r'pour l’application (?:de la |de l’|d’|des |du |de |à l’|aux |au )?'),
}


def exception_clause_end(lead, language):
    """Where the opening exception clause of a definition's lead-in ends; 0 when the lead-in opens otherwise."""
    if not EXCEPTION_OPENER[language].match(lead):
        return 0
    depth = 0
    for offset, char in enumerate(lead):
        if char == '(':
            depth += 1
        elif char == ')':
            depth -= 1
        elif char == ',' and depth <= 0:
            return offset + 1
    return len(lead)


def scope_roots(text, spans, language, path, index, skip=0):
    """Scope roots of the citations in `text`; those starting before `skip` (an exception clause) do not count."""
    roots = []
    for citation in parse(text, spans, language, f'{ACT}/{path}'):
        if citation.start < skip:
            continue
        for target in index.resolve(citation, path):
            if target['scope'] not in ('internal', 'forward'):
                continue
            root = ['act', ''] if target['kind'] == 'act' else \
                ['part', target['address']] if target['kind'] == 'part' else ['unit', target['address']]
            if root not in roots:
                roots.append(root)
    return roots


def in_text_terms(u, language):
    """Own-language defined-term spans of a non-Definition unit that define (not cite) a term."""
    return _in_text_terms(u['text'], u['spans'], language)


def definition_index(root, language, keys, index):
    table = {u['path']: u for u in code_units(root, language, keys)}
    sites = []
    for u in table.values():
        if u['kind'] == 'definition':
            record = definition_record(u['element'], language)
            lead = table[u['parent']]
            terms, equivalents, form = record['terms'], record['equivalents'], 'definition'
            lead_text, lead_spans, lead_path = lead['text'], lead['spans'], lead['path']
            definienda = [(s['start'], s['end']) for s in u['spans'] if s['tag'] == OWN[language]
                          and s['text'] in terms and not REFERENCE_LEAD[language].search(u['text'][:s['start']])]
        elif u['kind'] in ('continued', 'unnumbered') or not in_text_terms(u, language):
            continue
        else:
            spans = in_text_terms(u, language)
            terms = [s['text'] for s in spans]
            other = 'DefinedTermFr' if language == 'en' else 'DefinedTermEn'
            equivalents = [s['text'] for s in u['spans'] if s['tag'] == other]
            first = spans[0]['start']
            lead_text, lead_path, form = u['text'][:first], u['path'], 'in-text'
            lead_spans = [s for s in u['spans'] if s['end'] <= first]
            definienda = [(s['start'], s['end']) for s in spans]
        status = index.units.get(u['path'], {'status': 'inForce'})['status']
        scope = scope_roots(lead_text, lead_spans, language, lead_path, index,
                            skip=exception_clause_end(lead_text, language))
        # the purpose clause after the definienda, when the text opens with one
        after = PURPOSE_CLAUSE[language].match(u['text'], definienda[-1][1])
        if after:
            rest = u['text'][after.end():]
            rest_spans = [{**s, 'start': s['start'] - after.end(), 'end': s['end'] - after.end()}
                          for s in u['spans'] if s['start'] >= after.end()]
            for citation in parse(rest, rest_spans, language, f'{ACT}/{u["path"]}'):
                if citation.start:
                    break                # the clause's citations are the first thing after the phrase
                for target in index.resolve(citation, u['path']):
                    if target['scope'] not in ('internal', 'forward'):
                        continue
                    root = ['act', ''] if target['kind'] == 'act' else \
                        ['part', target['address']] if target['kind'] == 'part' else ['unit', target['address']]
                    if root not in scope:
                        scope.append(root)
        sites.append({'language': language, 'section': u['section'], 'division': u['division'],
                      'tranche': index.tranche[u['division']], 'path': u['path'], 'key': f'{ACT}/{u["path"]}',
                      'form': form, 'terms': terms, 'equivalents': equivalents, 'status': status,
                      'lead': lead_text, 'scope': scope, 'definienda': definienda})
    return sites, table


def covers(scope, path, division):
    for kind, value in scope:
        if kind == 'act' or (kind == 'part' and value == division) or \
                (kind == 'unit' and (path == value or path.startswith(value + '/'))):
            return True
    return False


def is_local(scope):
    return bool(scope) and all(kind != 'act' for kind, _ in scope)


def definition_site(address):
    """The definition a unit address lies in ('2/def/x/a' -> '2/def/x'), or None."""
    parts = address.split('/')
    return '/'.join(parts[:parts.index('def') + 2]) if 'def' in parts else None


def under(path, container):
    return path == container or path.startswith(container + '/')


# --- regions not searched ------------------------------------------------------

def unsearched(text, spans, citations, definienda):
    regions = [(s['start'], s['end']) for s in spans if s['tag'] in ('XRefExternal', 'DefinedTermFr')]
    regions += definienda
    regions += [(m.start(), m.end()) for m in TITLE.finditer(text)]
    for c in citations:
        if c.level == 'self':
            regions.append((c.start, c.end))
        elif c.external == '':
            regions += [(m.start(), m.end()) for m in EXTERNAL_ANAPHOR['en'].finditer(text, c.start, c.end)]
    return regions


def light_regions(text, spans, definienda):
    """The same exclusions for whole-Code counting, with self-references found by pattern."""
    regions = [(s['start'], s['end']) for s in spans if s['tag'] in ('XRefExternal', 'DefinedTermFr')]
    regions += definienda + [(m.start(), m.end()) for m in TITLE.finditer(text)]
    regions += [(m.start(), m.end()) for m in SELF_PATTERN['en'].finditer(text)]
    regions += [(m.start(), m.end()) for m in EXTERNAL_ANAPHOR['en'].finditer(text)]
    return regions


# --- the graph -------------------------------------------------------------------

class Graph:
    def __init__(self, nodes, census, plan):
        roots = {language: load(language) for language in LANGUAGES}
        keys = definition_keys(roots)
        self.code = {language: CodeIndex(census['languages'][language], plan, language) for language in LANGUAGES}
        self.index, self.tables = {}, {}
        for language in LANGUAGES:
            self.index[language], self.tables[language] = definition_index(
                roots[language], language, keys, self.code[language])
        self.sites = {(s['language'], s['path']): s for language in LANGUAGES for s in self.index[language]}
        self.nodes = [n for n in nodes if n['language'] == 'en' and n['kind'] not in UNSEARCHED_KINDS
                      and n['key'] not in UNSEARCHED_KEYS]
        # every English surface the Code defines, with the (site, term) pairs defining it
        self.defining = defaultdict(set)
        forms = {}
        for site in self.index['en']:
            for term in site['terms']:
                for surface, initial in surfaces(term, site['path']).items():
                    self.defining[surface].add((site['path'], term))
                    forms[surface] = forms.get(surface, True) and initial
        self.matcher = Matcher(forms)
        self.citations = {n['key']: parse(n['text'], n['spans'], 'en', n['key']) for n in self.nodes}

    @staticmethod
    def path(node):
        return node['key'][len(ACT) + 1:]

    def resolve(self, citation, node):
        return self.code['en'].resolve(citation, self.path(node))

    def sites_defining(self, container, term, language='en'):
        return [s for s in self.index[language] if under(s['path'], container) and term in s['terms']]

    def pointers(self, node):
        """(start, end, kind, targets) for definition citations and term pointers."""
        out = []
        for c in self.citations[node['key']]:
            if c.definition:
                out.append((c.start, c.end, 'mention', self.resolve(c, node)))
        for m in POINTER.finditer(node['text']):
            c = next((c for c in self.citations[node['key']] if c.start == m.end()), None)
            if c is not None:
                out.append((m.start(), c.end, 'pointer', self.resolve(c, node)))
        return out

    def pointed_sites(self, targets, term):
        """English definition-site paths that a pointer's targets give for `term`:
        the definition the cited unit lies in, or a definition at or under it
        (the same containment rule as DefinitionGraph.lean's pointedGoverning)."""
        paths = []
        for t in targets:
            if t['scope'] not in ('internal', 'forward'):
                continue
            address = t['address']
            for s in self.index['en']:
                if term in s['terms'] and (under(s['path'], address) or under(address, s['path'])) \
                        and s['path'] not in paths:
                    paths.append(s['path'])
        return paths

    def base(self, surface):
        """The defined terms a surface is a form of, in a fixed order."""
        return sorted({term for _, term in self.defining[surface]})

    def occurrences(self, node):
        site = self.sites.get(('en', self.path(node)))
        regions = unsearched(node['text'], node['spans'], self.citations[node['key']],
                             site['definienda'] if site else [])
        return list(self.matcher.find(node['text'], regions))

    def clauses(self, site):
        """The adoption clauses of an English definition, in order: each 'has the same meaning as'
        clause (164.1(10) has two), with what it adopts and the definienda it governs. Empty when
        the definition states its own meaning."""
        unit = self.tables['en'][site['path']]
        out = []
        for m in SAME_MEANING.finditer(unit['text']):
            adoption = self.adoption(site, m)
            if adoption:
                out.append({'start': m.start(), 'adoption': adoption,
                            'subjects': self.adoption_subjects(site, m.start()) or site['terms']})
        return out

    def adoption(self, site, m):
        """What one adoption clause adopts: ('code', containers, None), ('alias', paths, term)
        or ('external', [], instrument); None when the clause adopts nothing the graph records."""
        unit = self.tables['en'][site['path']]
        if not m.group(1):
            ref = next((s for s in unit['spans'] if s['start'] == m.end() and s['tag'] == 'DefinitionRef'), None)
            if ref is None:
                return None
            container = site['path'].rsplit('/def/', 1)[0]
            return ('alias', [s['path'] for s in self.sites_defining(container, ref['text'])], ref['text'])
        c = next((c for c in parse(unit['text'], unit['spans'], 'en', site['key']) if c.start == m.end()), None)
        if c is None:
            return None
        targets = self.code['en'].resolve(c, site['path'])
        if any(t['scope'] == 'external' for t in targets):
            return ('external', [], targets[0]['instrument'])
        return ('code', [t['address'] for t in targets if t['scope'] in ('internal', 'forward')], None)

    def adoption_subjects(self, site, start=None):
        """The definienda that are subjects of an adoption clause, walked backwards from the
        clause at `start` (the first clause by default) over separator text. Empty when the
        subject list carries intervening text (s. 2.1's condition); the caller then treats
        every term of the site as a subject."""
        unit = self.tables['en'][site['path']]
        if start is None:
            m = SAME_MEANING.search(unit['text'])
            if not m:
                return []
            start = m.start()
        spans = sorted((s for s in unit['spans'] if s['tag'] == OWN['en'] and s['end'] <= start),
                       key=lambda s: s['start'])
        covered, position = [], start
        for s in reversed(spans):
            gap = unit['text'][s['end']:position]
            if not re.fullmatch(r'[\s,]*(?:(?:and|or|et|ou)[\s,]*)?', gap):
                break
            covered.append(s['text'])
            position = s['start']
        return covered

    def french_confirms(self, site, containers):
        """Does the French text of the same site cite the same containers?"""
        unit = self.tables['fr'].get(site['path'])
        if unit is None:
            return False
        targets = [t['address'] for c in parse(unit['text'], unit['spans'], 'fr', site['key'])
                   for t in self.code['fr'].resolve(c, site['path']) if t['scope'] in ('internal', 'forward')]
        return all(any(under(a, container) or under(container, a) for a in targets) for container in containers)


def incorporated_paths(g, kind, containers, wanted):
    return containers if kind == 'alias' else [s['path'] for c in containers for s in g.sites_defining(c, wanted)]


def build(nodes, census, plan, number=1, base=None):
    """The graph of tranche `number`. `base` (tranche n >= 2) is the joined
    graph through n-1: its terms and surface table are a prefix of this one's."""
    g = Graph(nodes, census, plan)
    tranche_of = g.code['en'].tranche

    # 1. which definition sites become term nodes, and why -----------------------
    chosen, reasons = [], {}

    def choose(path, reason):
        if path not in reasons:
            chosen.append(path)
            reasons[path] = reason

    for site in g.index['en']:
        if site['tranche'] == number:
            choose(site['path'], f'located in tranche {number}')
    for site in g.index['fr']:
        if site['tranche'] == number:
            choose(site['path'], f'located in tranche {number} (French only)')
    for site in g.index['en']:
        if site['tranche'] != number and any(
                kind == 'act' or (kind == 'part' and tranche_of.get(value) is not None
                                  and tranche_of.get(value) <= number) or
                (kind == 'unit' and tranche_of[g.code['en'].units[value]['division']] <= number)
                for kind, value in site['scope']):
            choose(site['path'], f'stated scope reaches tranche {number}')
    incorporations = {}                # site path -> its adoption clauses
    for site in g.index['en']:
        if site['tranche'] != number:
            continue
        clauses = g.clauses(site)
        if clauses:
            incorporations[site['path']] = clauses
            # Only the terms an adoption clause governs adopt its meaning
            # (98(2): "break has the same meaning as in section 321, and place
            # means …" — place states its own meaning).
            for clause in clauses:
                kind, containers, alias = clause['adoption']
                for term in clause['subjects']:
                    for target in incorporated_paths(g, kind, containers, alias or term):
                        choose(target, f'incorporated by {site["key"]}')
    for node in g.nodes:
        occurrences = g.occurrences(node)
        for (a, b, kind, targets) in g.pointers(node):
            for start, end, surface in occurrences:
                inside = a <= start and end <= b
                before = end <= a and not node['text'][end:a].strip(' ,')
                if (kind == 'mention' and inside) or (kind == 'pointer' and before):
                    for term in g.base(surface):
                        for path in g.pointed_sites(targets, term):
                            choose(path, f'explicitly cited from {node["key"]}')

    # 2. term nodes, English then French --------------------------------------------
    terms, by_site = [], defaultdict(list)
    base_keys = set()
    if base is not None:
        terms = list(base['terms'])
        base_keys = {(t['language'], t['site_path'], t['term']) for t in terms}
        for t in terms:
            by_site[(t['language'], t['site_path'])].append(t)
    for language in LANGUAGES:
        for path in chosen:
            site = g.sites.get((language, path))
            if site is None:
                continue
            for term in site['terms']:
                if (language, path, term) in base_keys:
                    continue
                t = {'id': len(terms), 'language': language, 'term': term, 'site': site['key'], 'site_path': path,
                     'form': site['form'], 'status': site['status'], 'scope': site['scope'],
                     'tranche': site['tranche'], 'division': site['division'], 'section': site['section'],
                     'reason': reasons[path], 'equivalents': site['equivalents'],
                     'surfaces': sorted(surfaces(term, path)) if language == 'en' else [],
                     'condition': CONDITIONS.get((path, term)) if language == 'en' else None,
                     'incorporates': None, 'incorporates_external': None}
                assert t['condition'] is None or t['condition'] in g.tables['en'][path]['text'], (path, term)
                terms.append(t)
                by_site[(language, path)].append(t)
    for path, clauses in incorporations.items():
        for clause in clauses:
            kind, containers, alias = clause['adoption']
            for t in by_site[('en', path)]:
                if t['term'] not in clause['subjects']:
                    continue
                if kind == 'external':
                    t['incorporates_external'] = alias
                    continue
                wanted = alias or t['term']
                found = [u for p in incorporated_paths(g, kind, containers, wanted) for u in by_site[('en', p)]
                         if u['term'] == wanted]
                assert len(found) == 1, (path, t['term'], found)
                t['incorporates'] = found[0]['id']
    by_surface = defaultdict(list)
    for t in terms:
        for s in t['surfaces']:
            by_surface[s].append(t)

    def meaning(i):
        return terms[i]['incorporates'] if terms[i]['incorporates'] is not None else i

    # 3. use sites -------------------------------------------------------------------
    uses, elsewhere = [], []
    for node in g.nodes:
        path, division = g.path(node), node['part']
        pointers = g.pointers(node)
        for start, end, surface in g.occurrences(node):
            candidates = by_surface.get(surface, [])
            if not candidates:
                elsewhere.append({'source_key': node['key'], 'start': start, 'end': end, 'quote': surface,
                                  'defined_at': sorted(p for p, _ in g.defining[surface])})
                continue
            mode, governing, pointer, target = 'scope', None, None, []
            for (a, b, kind, targets) in pointers:
                inside = a <= start and end <= b
                before = end <= a and not node['text'][end:a].strip(' ,')
                if not ((kind == 'mention' and inside) or (kind == 'pointer' and before)):
                    continue
                pointer = node['text'][a:b].lstrip(', ')
                if any(t['scope'] == 'external' for t in targets):
                    mode, governing, target = 'external', [], [targets[0].get('instrument')]
                else:
                    sites = {p for term in g.base(surface) for p in g.pointed_sites(targets, term)}
                    mode, governing = kind, [t['id'] for t in candidates if t['site_path'] in sites]
                    target = [t['address'] for t in targets if t['scope'] in ('internal', 'forward')]
                break
            if governing is None:
                covering = [t for t in candidates if covers(t['scope'], path, division)]
                narrow = [t for t in covering if is_local(t['scope'])]
                governing = [t['id'] for t in (narrow or covering)]
            uses.append({'id': len(uses), 'source_key': node['key'], 'path': path, 'division': division,
                         'start': start, 'end': end, 'quote': surface, 'mode': mode, 'governing': governing,
                         'pointer': pointer, 'pointer_target': target,
                         'self_use': any(under(path, terms[i]['site_path']) for i in governing),
                         'conditional': bool(governing) and all(terms[i]['condition'] for i in governing),
                         'ambiguous': len({meaning(i) for i in governing}) > 1})
    return g, terms, uses, elsewhere, incorporations


# --- findings ------------------------------------------------------------------

def code_counts(g, english_terms):
    """Occurrences of each term node's surfaces, anywhere in the Code and within its scope."""
    anywhere, in_scope = Counter(), Counter()
    by_surface = defaultdict(list)
    for t in english_terms:
        for s in t['surfaces']:
            by_surface[s].append(t)
    for unit in g.tables['en'].values():
        site = g.sites.get(('en', unit['path']))
        regions = light_regions(unit['text'], unit['spans'], site['definienda'] if site else [])
        for start, end, surface in g.matcher.find(unit['text'], regions):
            for t in by_surface.get(surface, []):
                anywhere[t['id']] += 1
                if covers(t['scope'], unit['path'], unit['division']):
                    in_scope[t['id']] += 1
    return anywhere, in_scope


def findings(g, terms, uses, elsewhere, incorporations, number=1, first=0):
    """The finding lists of tranche `number`, whose new term nodes start at id `first`."""
    english = [t for t in terms if t['language'] == 'en']
    used = Counter(i for u in uses for i in u['governing'])
    anywhere, in_scope = code_counts(g, english)
    unused = [{'id': t['id'], 'term': t['term'], 'site': t['site'], 'scope': t['scope'], 'status': t['status'],
               'code_occurrences': anywhere[t['id']], 'code_occurrences_in_scope': in_scope[t['id']]}
              for t in english if t['tranche'] == number and not used[t['id']]]
    by_surface = defaultdict(list)
    for e in elsewhere:
        by_surface[e['quote']].append(e)
    undefined = [{'surface': surface, 'occurrences': [[e['source_key'], e['start']] for e in items],
                  'defined_at': [{'site': f'{ACT}/{p}', 'division': g.sites[('en', p)]['division'],
                                  'scope': g.sites[('en', p)]['scope']} for p in items[0]['defined_at']]}
                 for surface, items in sorted(by_surface.items())]
    act_wide = defaultdict(list)
    for t in english:
        if any(kind == 'act' for kind, _ in t['scope']):
            act_wide[t['term']].append(t)
    # a pair is reported once, by the tranche that adds its second term node
    doubles = [{'term': term, 'sites': [t['site'] for t in ts],
                'consistent': len({t['incorporates'] if t['incorporates'] is not None else t['id'] for t in ts}) == 1}
               for term, ts in sorted(act_wide.items()) if len(ts) > 1 and any(t['id'] >= first for t in ts)]
    incorporated = []
    for path, clauses in sorted(incorporations.items()):
        site = g.sites[('en', path)]
        for clause in clauses:
            kind, containers, alias = clause['adoption']
            incorporated.append({'site': site['key'], 'kind': kind, 'containers': containers, 'alias': alias,
                                 'terms': clause['subjects'],
                                 'french_confirms': g.french_confirms(site, containers) if kind == 'code' else None})
    count = Counter((t['language'], t['site_path']) for t in terms if t['tranche'] == number)
    bilingual = [{'site': f'{ACT}/{path}',
                  'english': [t['term'] for t in terms if t['language'] == 'en' and t['site_path'] == path],
                  'french': [t['term'] for t in terms if t['language'] == 'fr' and t['site_path'] == path]}
                 for path in sorted({p for _, p in count}) if count[('en', path)] != count[('fr', path)]]
    return {'defined_but_unused': unused, 'used_but_undefined': undefined,
            'ungoverned_uses': [u['id'] for u in uses if u['mode'] == 'scope' and not u['governing']],
            'conditional_uses': [u['id'] for u in uses if u['conditional']],
            'repealed_uses': [u['id'] for u in uses if any(terms[i]['status'] == 'repealed' for i in u['governing'])],
            'unmatched_pointers': [u['id'] for u in uses if u['mode'] in ('pointer', 'mention') and not u['governing']],
            'ambiguous_uses': [u['id'] for u in uses if u['ambiguous']],
            'self_uses': [u['id'] for u in uses if u['self_use']],
            'double_act_wide': doubles, 'incorporations': incorporated, 'bilingual_term_counts': bilingual}


def main():
    census, plan = load_json('census.json'), load_json('tranches.json')
    base = None
    for number in BUILT:
        nodes = tranche_nodes(number)
        g, terms, uses, elsewhere, incorporations = build(nodes, census, plan, number, base)
        first = len(base['terms']) if base else 0
        found = findings(g, terms, uses, elsewhere, incorporations, number, first)
        surface_table = sorted({s for t in terms for s in t['surfaces']})
        counts = {'term_nodes': dict(sorted(Counter(f'{t["language"]}-tranche-{t["tranche"]}'
                                                    for t in terms[first:]).items())),
                  'uses': len(uses), 'modes': dict(sorted(Counter(u['mode'] for u in uses).items())),
                  'elsewhere': len(elsewhere)}
        if number == 1:
            index = {language: [{k: v for k, v in s.items() if k != 'definienda'} for s in g.index[language]]
                     for language in LANGUAGES}
            counts = {'index_sites': {l: len(index[l]) for l in LANGUAGES},
                      'unscoped_index_sites': {l: sum(not s['scope'] for s in index[l]) for l in index},
                      **counts}
            out = {'counts': counts, 'surfaces': surface_table, 'terms': terms,
                   'uses': uses, 'elsewhere': elsewhere, 'findings': found, 'index': index}
        else:
            new_terms = terms[first:]
            new_surfaces = sorted(set(surface_table) - set(base['surfaces']))
            out = {'counts': counts, 'base_terms': first, 'base_surfaces': len(base['surfaces']),
                   'surfaces': new_surfaces, 'terms': new_terms,
                   'uses': uses, 'elsewhere': elsewhere, 'findings': found}
        (data_dir(number) / 'definitions.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
        base = {'terms': terms, 'surfaces': surface_table}
        print(f'Tranche-{number} definition graph: term nodes {counts["term_nodes"]}; '
              f'{counts["uses"]} uses {counts["modes"]}; {len(found["ungoverned_uses"])} ungoverned, '
              f'{len(found["ambiguous_uses"])} ambiguous, {len(found["unmatched_pointers"])} unmatched pointers, '
              f'{len(found["self_uses"])} self-uses; {len(found["defined_but_unused"])} defined-but-unused; '
              f'{len(found["used_but_undefined"])} terms defined only elsewhere ({counts["elsewhere"]} occurrences).')


if __name__ == '__main__':
    main()
