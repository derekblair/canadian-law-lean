#!/usr/bin/env python3
"""Extract, classify and resolve references from the pinned provision inventory.

Only standard-library code is used. Numbered references are parsed; descriptive
references and scope changes are explicitly annotated below. The emitted spans
are checked against the exact normalized local text stored in corpus.json.
"""

from collections import Counter
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
TOKEN = r"(?:\d+(?-i:[A-Z]*)(?:\.\d+)?(?:\([\da-z.]+\))*(?:[a-z]\))?|\([\da-z.]+\)|[a-z]\))"
CHAIN = TOKEN + r"(?:\s*(?:,\s*(?:(?:and|or|et|ou)\s+)?|\s+(?:and|or|to|à|et|ou)\s+)" + TOKEN + r")*"
ACT_NAMES = {
    "CA1867": [r"Constitution Act,?\s*1867", r"British North America Act,?\s*1867", r"Loi constitutionnelle de 1867"],
    "CA1982": [r"Constitution Act,?\s*1982", r"Loi constitutionnelle de 1982"],
    "CanadaAct1982": [r"Canada Act\s*1982", r"Loi de 1982 sur le Canada"],
}
ORDINALS = {"first": "1", "second": "2", "third": "3", "fourth": "4", "fifth": "5", "sixth": "6"}
FLAGS = re.I


def load_corpus():
    obj = json.loads((DATA / "corpus.json").read_text())
    if isinstance(obj, list):
        return obj
    return obj.get("provisions", obj.get("nodes", obj.get("corpus")))


def token_path(token):
    return re.findall(r"\d+[A-Z]*(?:\.\d+)?|[a-z](?=\))", token)


def chain_tokens(chain):
    """Expand only explicit numeric ranges, preserving qualified prefixes."""
    tokens = list(re.finditer(TOKEN, chain, FLAGS))
    result = []
    for index, token in enumerate(tokens):
        value = token.group()
        if index and re.search(r"\bto\b|à", chain[tokens[index - 1].end():token.start()], FLAGS):
            previous = result[-1]
            before, after = token_path(previous), token_path(value)
            if before and after and before[-1].isdigit() and after[-1].isdigit():
                prefix = before[:-1]
                # The second endpoint may abbreviate the section number.
                for number in range(int(before[-1]) + 1, int(after[-1])):
                    if previous.startswith("("):
                        result.append(f"({number})")
                    else:
                        result.append("".join([prefix[0]] + [f"({p})" for p in prefix[1:]] + [f"({number})"]) if prefix else str(number))
        result.append(value)
    return result


class Extractor:
    def __init__(self, corpus):
        self.corpus = corpus
        self.lookup = {(n["language"], n["key"]): n for n in corpus}
        self.internal = []
        self.external = []
        self.review = []
        self.unresolved = []

    def target_language(self, key, language):
        return "en" if key.startswith("CA1867/") else language

    def emit(self, node, match, form, targets=None, external_kind=None, label=None, target_versions=None):
        entry = {
            "source_key": node["key"], "language": node["language"],
            "quote": match.group(), "start": match.start(), "end": match.end(),
            "form": form,
        }
        if targets is not None:
            targets = list(dict.fromkeys(targets))
            statuses = []
            languages = []
            qualifications = []
            for target in targets:
                language = target_versions[len(languages)] if target_versions else self.target_language(target, node["language"])
                found = self.lookup.get((language, target))
                if found is None:
                    self.unresolved.append({**entry, "target": target})
                    statuses.append("MISSING")
                else:
                    statuses.append(found["status"])
                qualifications.append(found.get('territorialQualification', '') if found else '')
                languages.append(language)
            entry.update(target_keys=targets, target_statuses=statuses, target_languages=languages, target_territorial_qualifications=qualifications)
            self.internal.append(entry)
        else:
            entry.update(kind=external_kind, target_label=label or match.group())
            self.external.append(entry)
        for position in range(match.start(), match.end()):
            self.used[position] = True

    def matches(self, pattern):
        for match in re.finditer(pattern, self.text, FLAGS):
            if not any(self.used[match.start():match.end()]):
                yield match

    def internal_pattern(self, node, pattern, targets, form="annotated"):
        for match in self.matches(pattern):
            self.emit(node, match, form, targets)

    def ignore_pattern(self, pattern, reason):
        for match in self.matches(pattern):
            self.exclusions.append({'start': match.start(), 'end': match.end(), 'quote': match.group(), 'reason': reason})
            for i in range(match.start(), match.end()): self.used[i] = True

    def external_pattern(self, node, pattern, kind="statute", label=None):
        for match in self.matches(pattern):
            self.emit(node, match, "external", external_kind=kind, label=label)

    def section_path(self, node):
        path = node["path"]
        return path[:1]

    def numbered_targets(self, node, unit, chain, act=None, section=None):
        act = act or node["act"]
        result = []
        tokens = chain_tokens(chain)
        explicit_prefix = token_path(tokens[0])[:-1] if len(token_path(tokens[0])) > 1 and not tokens[0].startswith('(') else None
        for token in tokens:
            path = token_path(token)
            if token.startswith("(") or re.fullmatch(r"[a-z]\)", token):
                if section:
                    parent = [section]
                elif explicit_prefix:
                    parent = explicit_prefix
                elif unit in {"paragraph", "paragraphs", "alinéa", "alinéas"}:
                    parent = node["path"][:2] if len(node["path"]) > 1 and node["path"][1].replace(".", "").isdigit() else node["path"][:1]
                else:
                    parent = [section] if section else node["path"][:1]
                path = parent + path
            elif unit in {"class", "classes"}:
                path = [section or node["path"][0]] + path
            elif unit in {"rule", "rules", "règle", "règles"}:
                path = ["51", "1"] + path
            result.append(act + "/" + "/".join(path))
        # A range of sections includes intervening inserted labels (16.1).
        range_match = re.fullmatch(r"(\d+)\s+(?:to|à)\s+(\d+)", chain, FLAGS)
        if range_match and unit in {'section', 'sections', 'article', 'articles'}:
            lower, upper = (int(x) for x in range_match.groups())
            result = [n['key'] for n in self.corpus if n['act'] == act and n['language'] == self.target_language(act+'/',node['language']) and n['kind'] == 'section' and re.fullmatch(r'\d+(?:\.\d+)?',n['path'][0]) and lower <= float(n['path'][0]) <= upper]
        return result

    def contextual_scope(self, node):
        """Schedule replacement language belongs to the affected enactment."""
        path = node["path"]
        if node["act"] == "CA1982" and len(path) > 1 and path[0] == "schedule":
            return "CA1867" if path[1] == "1" else "external"
        return node["act"]

    def extract_node(self, node):
        self.text = node.get("text", "")
        self.used = [False] * len(self.text)
        self.exclusions = []
        base_internal, base_external = len(self.internal), len(self.external)
        key, path, act = node["key"], node["path"], node["act"]
        context = self.contextual_scope(node)
        # Labels identify their own provisions; they are not cross-references.
        if node['kind'] == 'act':
            self.review.append({'key': key, 'language': node['language'], 'text_sha256': node.get('sha256',''), 'internal_occurrences': 0, 'external_occurrences': 0, 'unclassified_candidates': [], 'classification': 'act title'})
            return
        if node['kind'] == 'part':
            label = re.match(r'(?:PARTIE|PART)\s+[IVX]+(?:\.[I1])?', self.text, FLAGS)
            if label:
                self.ignore_pattern(re.escape(label.group()), 'Own Part label, not a cross-reference.')
        if node['kind'] == 'schedule':
            self.ignore_pattern(r'^(?:THE (?:FIRST|SECOND|THIRD|FOURTH|FIFTH|SIXTH) SCHEDULE|Schedule|Annexe)', 'Own schedule label, not a cross-reference.')
        if context == 'external' and node['kind'] == 'item' and ' | ' in self.text:
            title = self.text.split(' | ')[0]
            self.external_pattern(node, re.escape(title), 'scheduledDocument')
            new_title = self.text.split(' | ')[-1]
            if new_title:
                self.external_pattern(node, re.escape(new_title), 'scheduledDocument')
        # Specific external references precede generic numbered references.
        external_patterns = [
            (r"Schedule A\.? to Chapter One of the Consolidated Statutes of Canada", "statute"),
            (r"Chapter Two of the Consolidated Statutes of Canada", "statute"),
            (r"Chapter Seventy-five of the Consolidated Statutes for Lower Canada", "statute"),
            (r"the Act of the Province of Canada of the Twenty-third Year of the Queen, Chapter One", "statute"),
            (r"schedule to chapter Y-2 of the Revised Statutes of Canada, 1985", "statute"),
            (r"section 2 of chapter N-27 of the Revised Statutes of Canada, 1985", "statute"),
            (r"section (?:77|3) of chapter 28 of the Statutes of Canada, 1993", "statute"),
            (r"Chapter Fifteen of Title Three of the Revised Statutes of New Brunswick", "statute"),
            (r"Royal Proclamation of October 7, 1763", "proclamation"),
            (r"Proclamation royale du 7 octobre 1763", "proclamation"),
            (r"Constitution Amendment Proclamation,?\s*1983", "proclamation"),
            (r"Proclamation de 1983 modifiant la Constitution", "proclamation"),
            (r"Constitution Acts? 1867 to 1975 \(No\. 2\)", "scheduledDocuments"),
            (r"Lois constitutionnelles de 1867 à 1975 \(n[o°] 2\)", "scheduledDocuments"),
            (r"Constitution Acts,? 1867 to 1982", "constitutionalCollection"),
            (r"Lois constitutionnelles de 1867 à 1982", "constitutionalCollection"),
            (r"Constitution of Canada|Constitution du Canada", "constitutionalCollection"),
        ]
        for pattern, kind in external_patterns:
            self.external_pattern(node, pattern, kind)

        # Descriptive legal cross-references, reviewed against the local text.
        special = {
            "CA1867/87": [(r"the Provisions relating to the Election of a Speaker originally and on Vacancies, the Duties of the Speaker, the Absence of the Speaker, the Quorum, and the Mode of voting|those Provisions", [f"CA1867/{n}" for n in range(44, 50)])],
            "CA1867/90": [(r"the Provisions relating to Appropriation and Tax Bills, the Recommendation of Money Votes, the Assent to Bills, the Disallowance of Acts, and the Signification of Pleasure on Bills reserved|those Provisions", [f"CA1867/{n}" for n in range(53, 58)])],
            "CA1867/91": [(r"Class of Matters of a local or private Nature comprised in the Enumeration of the Classes of Subjects by this Act assigned exclusively to the Legislatures of the Provinces", ["CA1867/92/16"]), (r"Classes of Subjects by this Act assigned exclusively to the Legislatures of the Provinces",["CA1867/92"]), (r"Classes of Subjects next hereinafter enumerated|Classes of Subjects enumerated in this Section",["CA1867/91"])],
            "CA1867/91/29": [(r"Classes of Subjects as are expressly excepted in the Enumeration of the Classes of Subjects by this Act assigned exclusively to the Legislatures of the Provinces", ["CA1867/92/10/a", "CA1867/92/10/b", "CA1867/92/10/c"])],
            "CA1867/92": [(r"Classes of Subjects next hereinafter enumerated", ["CA1867/92"])],
            "CA1867/92/10": [(r"following Classes", ["CA1867/92/10/a", "CA1867/92/10/b", "CA1867/92/10/c"])],
            "CA1867/92/15": [(r"Classes of Subjects enumerated in this Section", ["CA1867/92"])],
            "CA1867/130": [(r"Classes of Subjects by this Act assigned exclusively to the Legislatures of the Provinces", ["CA1867/92"])],
            "CA1867/128": [(r"the same Schedule", ["CA1867/schedule/5"])],
            "CA1867/40/1": [(r"that Schedule", ["CA1867/schedule/1"])],
            "CA1867/92A/3": [(r"that subsection", ["CA1867/92A/2"])],
            "CA1867/147": [(r"Provisions of this Act for the Appointment of Three or Six additional Senators under the Direction of the Queen", ["CA1867/26"])],
            "CanadaAct1982/1": [(r"that Act", ["CA1982/act"])],
            "CA1982/48": [(r"cette partie", ["CA1982/part/V"])],
            "CA1982/49": [(r"cette partie", ["CA1982/part/V"])],
        }
        for pattern, targets in special.get(key, []):
            self.internal_pattern(node, pattern, targets, "descriptive")
        if key == 'CanadaAct1982/1' and node['language'] == 'fr':
            self.internal_pattern(node, r'ses dispositions', ['CA1982/act'], 'descriptive')
        if key == 'CanadaAct1982/preamble':
            self.internal_pattern(node, r'provisions hereinafter set forth|dispositions énoncées ci-après', [f'CanadaAct1982/{n}' for n in range(1,5)], 'enumeration')
        if key in {'CA1867/31','CA1867/93','CA1982/2','CA1982/41','CA1982/42/1'}:
            children = [n['key'] for n in self.corpus if n['language'] == node['language'] and n.get('parent') == key]
            if children:
                self.internal_pattern(node, r'following (?:Cases|Provisions|fundamental freedoms|matters)|libertés fondamentales suivantes|questions suivantes', children, 'enumeration')
        if key in {'CA1982/53/1','CA1982/53/2'}:
            self.internal_pattern(node, r'(?:Column|colonne)\s+[IV]+(?:\s+thereof)?', ['CA1982/schedule'], 'scheduleColumn')

        # Named foreign Act qualification on numbered references.
        for target_act, patterns in ACT_NAMES.items():
            names = "(?:" + "|".join(patterns) + ")"
            compound = rf"(?:Class|catégorie|paragraphe)\s+(?P<class>{TOKEN})\s+(?:of\s+section|de\s+l[’']article)\s+(?P<section>{TOKEN})\s+(?:of\s+the|de\s+la)\s+{names}"
            for match in self.matches(compound):
                self.emit(node, match, "classOfSection", [f'{target_act}/{match["section"]}/{match["class"]}'])
            qualified = rf"(?P<unit>sections?|subsections?|paragraphs?|articles?|paragraphes?|alinéas?)\s+(?P<chain>{CHAIN})\s+(?:of\s+the|de\s+la)\s+{names}"
            for match in self.matches(qualified):
                self.emit(node, match, "qualifiedNumber", self.numbered_targets(node, match["unit"].lower(), match["chain"], target_act))

        # In the modernization table, references are to the affected Act.
        numbered = rf"\b(?P<unit>sections?|subsections?|paragraphs?|class(?:es)?|rules?|articles?|paragraphes?|alinéas?|règles?)\s+(?P<chain>{CHAIN})"
        reverse = rf"(?P<unit>Paragraphs?|Class(?:es)?|catégories?)\s+(?P<chain>{CHAIN})\s+(?:of\s+section|de\s+l[’']article)\s+(?P<section>{TOKEN})"
        for match in self.matches(reverse):
            if context == "external":
                self.emit(node, match, "scheduledReference", external_kind="scheduledProvision")
            else:
                unit = match['unit'].lower()
                if unit.startswith('catégorie'): unit = 'class'
                self.emit(node, match, "reverseNumber", self.numbered_targets(node, unit, match["chain"], context, match["section"]))
        for match in self.matches(numbered):
            if context == "external":
                self.emit(node, match, "scheduledReference", external_kind="scheduledProvision")
            else:
                self.emit(node, match, "number", self.numbered_targets(node, match["unit"].lower(), match["chain"], context))

        for ordinal, number in ORDINALS.items():
            self.internal_pattern(node, rf"\b(?:the\s+)?{ordinal}\s+Schedule(?:\s+to\s+this\s+Act)?", [f"CA1867/schedule/{number}"], "schedule")
        if act == "CanadaAct1982":
            for label, target in [("B", "CA1982/act"), ("A", "CanadaAct1982/act")]:
                for match in self.matches(rf"\b(?:Schedule|annexe)\s+{label}(?:\s+(?:to this Act|de la présente loi))?"):
                    self.emit(node, match, "scheduleAlias", [target], target_versions=['fr'] if label == 'A' else None)
        for match in self.matches(r"\b(?:Part|partie)\s+([IVX]+(?:\.[I1])?)\b"):
            if context == "external":
                self.emit(node, match, "scheduledReference", external_kind="scheduledProvision")
            else:
                part = match[1].upper().replace("IV.I", "IV.1")
                self.emit(node, match, "part", [context + "/part/" + part])

        for target_act, patterns in ACT_NAMES.items():
            for pattern in patterns:
                self.internal_pattern(node, pattern, [target_act + "/act"], "namedAct")
        charter_patterns = [r"\b(?:this|the) Charter\b", r"Canadian Charter of Rights and Freedoms", r"(?:la\s+)?(?:présente\s+)?[Cc]harte(?: canadienne des droits et libertés)?"]
        for pattern in charter_patterns:
            self.internal_pattern(node, pattern, ["CA1982/part/I"], "charter")

        # Contextual references are resolved in their legal quotation scope.
        context_patterns = [
            (r"\bthis\s+Act\b|\b(?:la\s+)?présente\s+loi\b", "act", ["act"]),
            (r"\bthis\s+Part\b|\b(?:la\s+)?présente\s+partie\b", "part", ["part", str(node.get("part", ""))]),
            (r"\bthis\s+section\b|\b(?:le\s+)?présent\s+article\b", "section", path[:1]),
            (r"\bthis\s+subsection\b|\b(?:le\s+)?présent\s+paragraphe\b", "subsection", path[:2]),
        ]
        for pattern, form, target_path in context_patterns:
            for match in self.matches(pattern):
                if context == "external":
                    self.emit(node, match, "scheduledContext", external_kind="scheduledProvision")
                else:
                    self.emit(node, match, form, [context + "/" + "/".join(target_path)])
        if act == "CA1982":
            for match in self.matches(r"\bthe\s+schedule\b|\bl[’']annexe\b"):
                self.emit(node, match, "schedule", ["CA1982/schedule"])
        if act == "CA1867":
            self.internal_pattern(node, r"\b(?:these|following)\s+rules\b", ["CA1867/51/1"], "rules")
            if path[:1] == ["schedule"]:
                self.internal_pattern(node, r"\bthis\s+Schedule\b", ["CA1867/schedule/" + path[1]], "schedule")
        if context == 'external':
            self.external_pattern(node, rf'\bs\.\s*{TOKEN}', 'scheduledProvision')
            self.external_pattern(node, r'\bthe Act\b|\bla loi\b|\bl[’\']acte\b', 'scheduledDocument')

        # Exact titles are supplied by the source's <cite> markup where present.
        for citation in node.get("citations", []):
            if isinstance(citation, dict):
                citation = citation.get("text", "")
            if citation:
                self.external_pattern(node, re.escape(citation), "namedEnactment")

        # Reviewed generic legal-document references do not identify a single
        # enactment and deliberately remain typed external sets.
        generic = [
            r"\b(?:any|an|the|all|such)\s+Acts?\s+of\s+(?:the\s+)?(?:Parliament|Legislature)[^,;:.]*",
            r"\b(?:Acts|Statutes|Laws)\s+of\s+(?:the\s+)?(?:Parliament|Legislature)[^,;:.]*",
            r"\b(?:any|all)\s+(?:Law|Laws|Statute|Statutes|Ordinance|Ordinances)\b",
            r"\b(?:Acts and orders|Act or order)\b",
        ]
        for pattern in generic:
            self.external_pattern(node, pattern, "genericLegislation")

        # The following homonyms were inspected in their complete local text.
        # Each exclusion records its span and justification in the review data.
        spatial = {
            'CA1867/preamble','CA1867/6','CA1867/14','CA1867/40/1',
            'CA1867/53','CA1867/54','CA1867/92A/2','CA1867/92A/4',
            'CA1867/132','CA1867/144','CA1867/schedule/1/u4',
            'CA1867/schedule/1/u18','CA1867/schedule/5/u5','CanadaAct1982/2',
        }
        if key in spatial or key.startswith('CA1867/schedule/1/'):
            self.ignore_pattern(r'\bparts?\b', 'Ordinary geographic, property, quantity or membership sense, not a legislative subdivision.')
        if key == 'CA1867/121':
            self.ignore_pattern(r'\bArticles\b', 'Goods/articles of growth, produce or manufacture, not legislative articles.')
        if key == 'CA1867/23/1' or key == 'CA1867/93/1':
            self.ignore_pattern(r'\bClass\b', 'Class of persons, not a numbered legislative class.')
        if key == 'CA1867/51/1':
            self.ignore_pattern(r'Rules$', 'Source subheading label for the rules, already represented by the subsection.')
        if key == 'CA1867/51/1.1':
            self.ignore_pattern(r'\brules\b', 'Descriptive qualifier of the separately captured subsection (1) reference.')
        if key in {'CA1982/preamble','CA1982/1','CA1982/52/1'}:
            self.ignore_pattern(r'rule of law|règle de droit', 'Rule of law/general legal rule, not a numbered rule reference.')
        if key == 'CA1982/11/h' and node['language'] == 'fr':
            self.ignore_pattern(r'\bpart\b', 'French paired expression d’une part / d’autre part, not a Part reference.')

        candidates = list(re.finditer(r"\b(?:sections?|subsections?|paragraphs?|class(?:es)?|catégories?|schedules?|parts?|articles?|paragraphes?|alinéas?|annexes?|rules?|règles?)\b", self.text, FLAGS))
        unmatched = []
        for candidate in candidates:
            if not any(self.used[candidate.start():candidate.end()]):
                unmatched.append({"start": candidate.start(), "word": candidate.group(), "context": self.text[max(0,candidate.start()-45):candidate.end()+100]})
        self.review.append({
            "key": key, "language": node["language"], "text_sha256": node.get("sha256", ""),
            "internal_occurrences": len(self.internal) - base_internal,
            "external_occurrences": len(self.external) - base_external,
            "unclassified_candidates": unmatched,
            "reviewed_exclusions": self.exclusions,
        })

    def run(self):
        for node in self.corpus:
            self.extract_node(node)
        for prefix, records in [("I", self.internal), ("E", self.external)]:
            records.sort(key=lambda r: (r["language"], r["source_key"], r["start"], r["end"]))
            for i, record in enumerate(records, 1):
                record["id"] = f"{prefix}{i:04}"
                source = self.lookup[record['language'],record['source_key']]
                assert source['text'][record['start']:record['end']] == record['quote'], record
        faults = []
        for reference in self.internal:
            source = self.lookup[reference["language"], reference["source_key"]]
            for target, status in zip(reference["target_keys"], reference["target_statuses"]):
                if source["status"] == "inForce" and status in {"repealed", "spent"}:
                    faults.append({"reference": reference["id"], "source_key": source["key"], "language": source["language"], "target_key": target, "target_status": status})
        result = {"internal": self.internal, "external": self.external, "review": self.review, "unresolved": self.unresolved, "status_fault_candidates": faults}
        targets = {}
        for node in self.corpus:
            if node['act'] != 'CA1867':
                targets.setdefault(node['key'], {'en': set(), 'fr': set()})
        for reference in self.internal:
            if reference['source_key'] in targets:
                targets[reference['source_key']][reference['language']].update(reference['target_keys'])
        differences = []
        for key, languages in targets.items():
            if languages['en'] != languages['fr']:
                differences.append({'source_key': key, 'en_only': sorted(languages['en'] - languages['fr']), 'fr_only': sorted(languages['fr'] - languages['en'])})
        result['bilingual_target_differences'] = differences
        (DATA / "references.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
        (DATA / "reference-faults.json").write_text(json.dumps(faults, ensure_ascii=False, indent=2) + "\n")
        (DATA / 'reference-correspondence.json').write_text(json.dumps({'matching_keys': sorted(key for key, values in targets.items() if values['en'] == values['fr']), 'differences': differences}, ensure_ascii=False, indent=2) + '\n')
        unclassified = sum(len(r['unclassified_candidates']) for r in self.review)
        lines = [
            '# Cross-reference extraction and review', '',
            'Generated from the pinned local-text nodes in `data/corpus.json` by',
            '`python3 tools/extract_references.py`. The extractor uses only the Python',
            'standard library and performs no network requests.', '',
            '| Measure | Count |', '|---|---:|',
            f'| Provision/version nodes scanned | {len(self.corpus)} |',
            f'| Internal reference occurrences | {len(self.internal)} |',
            f'| Internal occurrence-target pairs | {sum(len(r["target_keys"]) for r in self.internal)} |',
            f'| Typed external reference occurrences | {len(self.external)} |',
            f'| Unresolved internal targets | {len(self.unresolved)} |',
            f'| Unclassified subdivision-keyword candidates | {unclassified} |',
            f'| Live-source/repealed-or-spent-target candidates | {len(faults)} |',
            f'| Bilingual keys with equal target sets | {len(targets)-len(differences)} |',
            f'| Bilingual keys with unequal target sets | {len(differences)} |', '',
            '## Method and scope', '',
            'Every occurrence records its source key, language, exact normalized-text',
            'span and quotation. Internal references carry all target keys, the',
            'target language, status and territorial qualification. External records',
            'are typed (`statute`, `proclamation`, `scheduledDocument`,',
            '`scheduledProvision`, `namedEnactment`, `constitutionalCollection`, or',
            '`genericLegislation`); they are deliberately not corpus-resolution claims.', '',
            'Numbered sections, subsections, paragraphs, classes and rules are parsed',
            'in their Act and local subsection context. French forms such as `41d)`',
            'and `23(1)a)` normalize to the same hierarchical keys as the English',
            'forms. Section ranges include inserted labels: 16–20 includes 16.1.',
            'Self-references to this Act, this Part, this section and this Charter',
            'resolve to explicit group/provision nodes. Descriptive incorporation in',
            'CA1867 ss. 87 and 90 resolves respectively to ss. 44–49 and 53–57.',
            'The s. 91(29) exception reference resolves to s. 92(10)(a)–(c).',
            'CA1867 s. 147 refers descriptively to s. 26 despite retaining historical',
            'numbers; resolution does not certify that its numbers remain current.', '',
            'Modernization-table references use the affected Act as their scope:',
            'row 1 targets CA1867, while other rows refer to external scheduled',
            'enactments. A section number in one of those other rows is never',
            'silently resolved to the same number in CA1982. Canada Act Schedule B',
            'aliases CA1982; Schedule A aliases the French Canada Act. Column',
            'references resolve to the modernization schedule as a group; no',
            'claim about a separately encoded table-column entity is made.', '',
            'The review register scans every node for legislative-subdivision words',
            'in both languages. Every residual match was inspected and either',
            'captured or recorded as a specific exclusion, such as geographic',
            '“Part”, articles of manufacture, “rule of law”, or an own heading.',
            'The register includes empty-text container nodes. Ordinary pronominal',
            'anaphora about people, events, or future instruments are not provision',
            'citations. General legal terms and unnumbered within-sentence lists',
            'are not silently interpreted as particular statutory provisions.', '',
            'Extraction and linguistic scope assignment remain human-reviewed',
            'modeling decisions. The kernel resolution theorem checks the recorded',
            'references; it does not prove natural-language extraction completeness.',
            'Zero residual keyword candidates is a reproducible review check, not',
            'a theorem that no possible implicit semantic dependency exists.', '',
            '## Bilingual differences retained', '',
            'Literal reference occurrence counts are not generally equal: translated',
            'sentences can repeat or elide a pointer while retaining its target set.',
            'Even equality of target sets has the following exceptions, preserved',
            'rather than repaired by adding a missing reference.', '',
            '| Source key | English-only targets | French-only targets |',
            '|---|---|---|',
        ]
        for difference in differences:
            lines.append(f'| `{difference["source_key"]}` | '+', '.join('`'+t+'`' for t in difference['en_only'])+' | '+', '.join('`'+t+'`' for t in difference['fr_only'])+' |')
        lines += ['',
            'Canada Act s. 3 explicitly mentions Schedule B in English; its French',
            'sentence mentions Schedule A but not B. CA1982 s. 43 adds the explicit',
            'self-reference “Le présent article” in French. These are textual',
            'reference-graph differences, not conclusions of legal inconsistency.', '',
            '## Status findings', '',
            'See `data/reference-faults.json` for every live-source citation of a',
            'repealed/spent target. Some are intentional repeal instructions',
            '(CA1982 s. 54 and modernization row 1). They are fault candidates,',
            'not automatically drafting mistakes. All recorded citations of spent',
            'schedules remain visible even when the citing source is also spent.',
            'The Quebec restriction on CA1982 s. 23(1)(a) travels with the target',
            'as a territorial qualification; it is not misreported as nationwide',
            'non-commencement.', '',
        ]
        (ROOT/'REFERENCE-REVIEW.md').write_text('\n'.join(lines))
        print(json.dumps({"internal_occurrences": len(self.internal), "internal_targets": sum(len(r["target_keys"]) for r in self.internal), "external_occurrences": len(self.external), "unresolved": len(self.unresolved), "unclassified_candidates": sum(len(r["unclassified_candidates"]) for r in self.review), "fault_candidates": len(faults)}, indent=2))
        assert not self.unresolved, 'Unresolved internal reference targets require review.'
        assert not unclassified, 'Unclassified subdivision-keyword candidates require review.'


if __name__ == "__main__":
    Extractor(load_corpus()).run()
