#!/usr/bin/env python3
"""Audit references in closed M2 nodes against the joined M1/closed-M2 corpus.

The M1 parser supplies common syntax. Reviewed exceptional scopes are handled
before it; exact quotations and offsets always refer to the unmodified node.
Historical source material in provenance is not scanned as current text.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import re

from extract_references import Extractor, ACT_NAMES
from scheduled_packages import load_packages
from m2b_reference_rules import rules as followup_rules, exclusions as followup_exclusions

ROOT = Path(__file__).resolve().parents[1]
CLOSED_ACTS = set()


class ScheduledExtractor(Extractor):
    """Use a retained authoritative witness; never manufacture a French version."""
    def target_language(self, key, language):
        preferred = super().target_language(key, language)
        return preferred if (preferred, key) in self.lookup else 'en'

# Explicit reviewed names. A missing scheduled document is typed pending,
# never promoted to an internal resolution merely because its title is known.
for year in [1871, 1886, 1907, 1915, 1940, 1960, 1964, 1965, 1974]:
    ACT_NAMES[f"CA{year}"] = [rf"Constitution Act,?\s*{year}", rf"Loi constitutionnelle de {year}"]
ACT_NAMES.update({
    "ParliamentCanadaAct1875": [r"Parliament of Canada Act,?\s*1875"],
    "StatuteWestminster1931": [r"Statute of Westminster,?\s*1931"],
    "CA1975No1": [r"Constitution Act\s*\(No\. 1\),?\s*1975", r"Loi constitutionnelle n° 1 de 1975"],
    "CA1975No2": [r"Constitution Act\s*\(No\. 2\),?\s*1975", r"Loi constitutionnelle n° 2 de 1975"],
    "BNA1952": [r"British North America Act,?\s*1952", r"Acte de l[’']Amérique du Nord britannique,?\s*1952"],
})


def patterns(node):
    """(regex, targets-or-None, classification, reason), before generic parsing."""
    key = node["key"]
    rules = []
    def inside(pattern, targets, why="Reviewed historical wording and local context."):
        rules.append((pattern, targets, "annotated", why))
    def outside(pattern, kind, why):
        rules.append((pattern, None, kind, why))
    def scheduled(pattern, acts, why):
        if all(act in CLOSED_ACTS for act in acts):
            inside(pattern, [act + '/act' for act in acts], why)
        else:
            missing = ', '.join(act for act in acts if act not in CLOSED_ACTS)
            outside(pattern, 'pendingScheduledDocuments' if len(acts) > 1 else 'pendingScheduledDocument',
                    why + ' Unclosed document identities: ' + missing + '; see current inventory missing_links.')
    if key == "CA1871/5":
        outside(r"An Act for the temporary government of Rupert's Land and the North Western Territory when united with Canada", "outOfScopeStatute", "Canadian1869 temporary-government Act, not a scheduled M2 document.")
        scheduled(r"Manitoba Act, 1870", ['ManitobaAct1870'], 'Named Manitoba founding Act, schedule row 2.')
    if key == "CA1871/6":
        inside(r"(?:the )?third section of this Act", ["CA1871/3"])
        scheduled(r"the last-mentioned Act of the said Parliament", ['ManitobaAct1870'], 'The second Act named in CA1871s5 is ManitobaAct1870.')
    if key.startswith("ParliamentCanadaAct1875/"):
        inside(r"section eighteen of the Constitution Act, 1867", ["CA1867/18"])
        if key.endswith("/preamble"):
            inside(r"this Act", ["CA1867/act"], "Inside recital quoting original CA1867s18; 'this Act' is CA1867.")
            inside(r"the said section", ["CA1867/18"])
        if key.endswith("/1"):
            inside(r"that section|the following section|the section so repealed", ["CA1867/18"])
        if key.endswith("/2"):
            outside(r'The Act of the Parliament of Canada passed in the thirty-first year.*?either House of Parliament,"', "outOfScopeStatute", "Oaths-to-witnesses Act,31Vict.c24(Canada); outside frozen constitutional schedule.")
    if key == "CA1886/2":
        inside(r"the last-mentioned Act", ["CA1867/act"])
    if key == "CA1907/preamble":
        inside(r"the schedule to this Act", ["CA1907/schedule"])
    if key == "CA1907/1/5":
        inside(r"section one hundred and eighteen of the Constitution Act, 1867", ["CA1867/118"])
    if key == "CA1907/1/3":
        scheduled(r"the Acts establishing those provinces", ['ManitobaAct1870', 'SaskatchewanAct1905', 'AlbertaAct1905'],
                  'Context names Manitoba, Saskatchewan and Alberta; the reference is to all three founding Acts.')
    if key in {"CA1907/schedule", "CA1907/schedule/conclusion"}:
        inside(r"section 118", ["CA1867/118"], "Schedule address explicitly identifies CA1867; section118 is repealed in joined corpus.")
    if key == "CA1907/schedule/conclusion":
        inside(r"the said Act", ["CA1867/act"])
    if key in {"CA1915/act", "CA1960/act", "CA1964/act"}:
        inside(r"Constitution Act, 1867", ["CA1867/act"], "Act's descriptive long title cross-refers to CA1867; own short-title label is excluded.")
    word_sections = {
        "CA1915/1/1/i": ("twenty-one", "21"),
        "CA1915/1/1/ii": ("twenty-two", "22"),
        "CA1915/1/1/iii": ("twenty-six", "26"),
        "CA1915/1/1/vi": ("one hundred and forty-seven", "147"),
        "CA1915/2": ("fifty-one", "51"),
        "CA1940/1": ("ninety-one", "91"),
        "CA1940/act": ("ninety-one", "91"),
        "CA1960/1": ("ninety-nine", "99"),
    }
    if key in word_sections:
        words, number = word_sections[key]
        inside(r"section " + words + r"(?: of the (?:Constitution Act, 1867|said Act))?", ["CA1867/" + number])
    if key.startswith("CA1915/"):
        inside(r"the said Act\b", ["CA1867/act"], "CA1915 operative reference to the named CA1867, distinct from 'this Act'.")
    if key == "CA1915/2":
        inside(r"the following section", ["CA1867/51A"], "The immediately following inserted section is expressly numbered51A.")
    if key == "CA1940/1":
        inside(r'item 2 "The regulation of trade and commerce"', ["CA1867/91/2"])
        inside(r"the following item", ["CA1867/91/2A"])
    if key == "StatuteWestminster1931/2/1":
        outside(r"the Colonial Laws Validity Act, 1865", "outOfScopeStatute", "UK1865c63, not a scheduled constitutional document.")
    if key == "StatuteWestminster1931/5":
        outside(r"sections seven hundred and thirty-five and seven hundred and thirty-six of the Merchant Shipping Act, 1894", "outOfScopeProvision", "UKMerchantShippingAct1894ss735–736; neither source Act nor target sections belong to this corpus.")
        inside(r"the foregoing provisions of this Act", [f"StatuteWestminster1931/{i}" for i in range(1,5)], "Ordered preceding sections1–4, including Canada-qualified repeal of4.")
    if key == "StatuteWestminster1931/6":
        outside(r"section four of the Colonial Courts of Admiralty Act, 1890", "outOfScopeProvision", "UKColonialCourtsOfAdmiraltyAct1890s4, outside schedule.")
        outside(r"section seven of that Act", "outOfScopeProvision", "Same1890Act,s7; 'that Act' is not Westminster.")
        inside(r"the foregoing provisions of this Act", [f"StatuteWestminster1931/{i}" for i in range(1,6)], "Ordered preceding sections1–5.")
        outside(r"any rules of Court", "genericLegislation", "Future or existing court rules generally; no numbered constitutional rule identified.")
    if key == "StatuteWestminster1931/2/2":
        outside(r"any order, rule or regulation|any such Act, order, rule or regulation", "genericLegislation", "Open class of UK orders,rules,regulations; no unique in-corpus instrument.")
    if key == "StatuteWestminster1931/7/2":
        inside(r"section two of this Act", ["StatuteWestminster1931/2"])
    if key == "StatuteWestminster1931/8":
        outside(r"the Constitution or the Constitution Act of the Commonwealth of Australia or the Constitution Act of the Dominion of New Zealand", "foreignConstitutionalDocuments", "Australian and NewZealand constitutional instruments, outside Canadian schedule.")
    if key == "StatuteWestminster1931/9/3":
        inside(r"section four", ["StatuteWestminster1931/4"], "Australian application refers to same section; joined target status is qualified Canada-only repeal, not an assertion of Australian repeal.")
    if key == "StatuteWestminster1931/10/1":
        inside(r"sections two, three, four, five and six|the said sections", [f"StatuteWestminster1931/{i}" for i in range(2,7)])
        inside(r"the following sections of this Act", [f"StatuteWestminster1931/{i}" for i in range(2,7)])
        inside(r"that section|any section of this Act", [f"StatuteWestminster1931/{i}" for i in range(2,7)], "Conditional possible-referent set: the section individually adopted must be one of2–6; no assertion all are adopted.")
    if key == "StatuteWestminster1931/10/2":
        inside(r"any section referred to", [f"StatuteWestminster1931/{i}" for i in range(2,7)], "Conditional possible-referent set imported from subsection10(1), not an assertion all are adopted.")
    if key == "StatuteWestminster1931/11":
        outside(r"the Interpretation Act, 1889", "outOfScopeStatute", "UKInterpretationAct1889, outside schedule.")
    if key == "CA1975No1/2/quoted/51/2":
        outside(r"the schedule to chapter Y-2 of the Revised Statutes of Canada, 1970", "historicalOutOfScopeProvision", "Historic1970YukonAct schedule, not current1985chapter or scheduled constitutional document.")
        outside(r"section 2 of chapter N-22 of the Revised Statutes of Canada, 1970", "historicalOutOfScopeProvision", "Historic1970NorthwestTerritoriesActs2; not currentM1N-27reference.")
        outside(r"l’annexe du chapitre Y-2 et l’article 2 du chapitre N-22 des Statuts revisés du Canada de 1970", "historicalOutOfScopeProvisions", "French combined reference to historical1970YukonAct schedule and NorthwestTerritoriesActs2.")
    if key == "CA1975No2/2":
        outside(r"section 28 of the Interpretation Act|l’article 28 de la Loi d’interprétation", "historicalOutOfScopeProvision", "InterpretationAct as referred to by1975enactment, outside constitutional schedule; do not misresolve section28 inside CA1975No2.")
    if key == "CA1975No2/1":
        inside(r"that Act|cette loi", ["CA1867/act"])
    if key == "AdjacentTerritoriesOrder1880/preamble/2":
        outside(r"all needful rules and regulations", "genericLegislation", "Prospective legislative rules and regulations, not individually identifiable constitutional provisions.")
    # New source packages can carry explicit reviewed reference decisions next
    # to the exact text. The common extractor still validates every span/target.
    for rule in node.get('reference_rules', []):
        assert rule.get('reason'), ('Reference decision lacks basis', key)
        rules.append((rule['pattern'], rule.get('targets'), rule.get('kind', 'annotated'), rule['reason']))
    return rules + followup_rules(node, CLOSED_ACTS)


SPATIAL_PART = {
    "CA1871/2", "CA1886/preamble", "CA1886/1", "CA1907/schedule/D",
    "StatuteWestminster1931/preamble", "StatuteWestminster1931/2/2",
    "StatuteWestminster1931/10/1", "StatuteWestminster1931/11",
    "AdjacentTerritoriesOrder1880/preamble/1", "AdjacentTerritoriesOrder1880/operative",
}


def main():
    global CLOSED_ACTS
    base = json.loads((ROOT / "data/corpus.json").read_text())
    docs = [d for d in load_packages().values() if d['closure_state'] == 'closed']
    CLOSED_ACTS = {d['act'] for d in docs}
    new = [n for d in docs for n in d["derived_provisions"]]
    lookup = {(n["language"],n["key"]):n for n in base + new}
    internal, external, review, unresolved = [], [], [], []
    for node in new:
        value = node["text"]
        occupied = [False] * len(value)
        exclusions = []
        before_i, before_e = len(internal), len(external)
        for pattern, targets, kind, reason in patterns(node):
            for match in re.finditer(pattern, value, re.I):
                if any(occupied[match.start():match.end()]):
                    continue
                record = {"source_key":node["key"],"language":node["language"],"source_language":node["language"],"quote":match.group(),"start":match.start(),"end":match.end(),"form":kind,"review_reason":reason}
                if targets is None:
                    record.update(kind=kind,target_label=match.group(),unresolved_reason=reason)
                    external.append(record)
                else:
                    langs = [node['language'] if not t.startswith('CA1867/') and (node['language'], t) in lookup else 'en' for t in targets]
                    found = [lookup.get((l,t)) for l,t in zip(langs,targets)]
                    assert all(found), (node["key"],targets)
                    record.update(target_keys=targets,target_languages=langs,target_statuses=[n["status"] for n in found],target_territorial_qualifications=[n.get("territorialQualification","") for n in found])
                    if any(language != node['language'] for language in langs):
                        record['authority_note'] = 'Explicit target-language fallback to the retained English witness; no authoritative French counterpart is asserted.'
                    if reason.startswith("Conditional"):
                        record["form"] = "conditionalSet"
                        record["target_set_semantics"] = "Possible referents of the individually adopted section; not a claim that all targets were adopted."
                    internal.append(record)
                occupied[match.start():match.end()] = [True] * (match.end()-match.start())
        for rule in node.get('reference_exclusions', []) + followup_exclusions(node):
            assert rule.get('reason'), ('Reference exclusion lacks basis', node['key'])
            for match in re.finditer(rule['pattern'], value, re.I):
                if any(occupied[match.start():match.end()]):
                    continue
                exclusions.append(dict(start=match.start(), end=match.end(), quote=match.group(), reason=rule['reason']))
                occupied[match.start():match.end()] = [True] * (match.end()-match.start())
        if node["key"] in SPATIAL_PART:
            for match in re.finditer(r"\bpart\b",value,re.I):
                assert not any(occupied[match.start():match.end()])
                exclusions.append({"start":match.start(),"end":match.end(),"quote":match.group(),"reason":"Reviewed geographic inclusion or membership in a body of law; not a legislative Part."})
                occupied[match.start():match.end()] = [True] * (match.end()-match.start())
        segments = node.get("reference_segments") or [{"text":value,"reference_scope":node.get("reference_scope",node["act"]),"reference_path":node.get("reference_path",node["path"])}]
        segment_reviews = []
        offset = 0
        for segment in segments:
            chunk = segment["text"]
            assert value[offset:offset+len(chunk)] == chunk
            masked = "".join(" " if occupied[offset+i] else c for i,c in enumerate(chunk))
            scoped = dict(node,act=segment["reference_scope"],path=segment["reference_path"],text=masked)
            parser = ScheduledExtractor(base + new)
            parser.extract_node(scoped)
            for kind, output in [("internal",parser.internal),("external",parser.external)]:
                for record in output:
                    record["start"] += offset;record["end"] += offset
                    record["source_language"] = record["language"]
                    record["scope_act"] = scoped["act"]
                    record["scope_path"] = scoped["path"]
                    if kind == 'internal' and any(l != node['language'] for l in record['target_languages']):
                        record['authority_note'] = 'Explicit target-language fallback to the retained English witness; no authoritative French counterpart is asserted.'
                    if kind == "external":
                        record.setdefault("unresolved_reason", "Open class of legislation without a uniquely identified frozen-corpus provision; retained as typed generic legislation.")
                    assert record["quote"] == value[record["start"]:record["end"]]
                    (internal if kind=="internal" else external).append(record)
            for row in parser.review:
                for candidate in row.get("unclassified_candidates",[]):
                    candidate["start"] += offset
                for exclusion in row.get("reviewed_exclusions",[]):
                    exclusion["start"] += offset;exclusion["end"] += offset
                segment_reviews.append(row)
            for row in parser.unresolved:
                row["start"] += offset;row["end"] += offset
                unresolved.append(row)
            offset += len(chunk)
        assert offset == len(value)
        all_exclusions = exclusions + [c for r in segment_reviews for c in r.get('reviewed_exclusions', [])]
        candidates = [c for r in segment_reviews for c in r.get('unclassified_candidates', [])]
        covered = [(r['start'], r['end']) for r in internal[before_i:] + external[before_e:] + all_exclusions]
        # The M1 grammar does not treat named Terms or agreement clauses as
        # statutory subdivisions. Require an explicit disposition here too.
        for match in re.finditer(r'\b(?:Terms?|[Cc]lauses?)\b', value):
            if not any(start <= match.start() and match.end() <= end for start, end in covered):
                candidates.append(dict(start=match.start(), end=match.end(), quote=match.group(),
                                       reason='Unclassified Term/clause candidate in scheduled text.'))
        review.append({"key":node["key"],"language":node["language"],"text_sha256":sha256(value.encode()).hexdigest(),"internal_occurrences":len(internal)-before_i,"external_occurrences":len(external)-before_e,"unclassified_candidates":candidates,"scope_segments":segments if len(segments)>1 or node.get("reference_scope") else [],"reviewed_exclusions":all_exclusions})
    for prefix, records in [("M2I",internal),("M2E",external)]:
        records.sort(key=lambda r:(r["language"],r["source_key"],r["start"],r["end"]))
        for i, row in enumerate(records,1):
            row["id"] = f"{prefix}{i:04}"
            source = lookup[row["language"],row["source_key"]]
            assert source["text"][row["start"]:row["end"]] == row["quote"]
    faults = []
    for row in internal:
        for t,s,q in zip(row["target_keys"],row["target_statuses"],row["target_territorial_qualifications"]):
            if s in ["spent","repealed"]:
                faults.append({"reference":row["id"],"source_key":row["source_key"],"language":row["language"],"target_key":t,"target_status":s,"territorialQualification":q})
    result={"scope":"Closed M2 nodes only; M1 graph remains unchanged. Exact spans refer to current derived local text, not provenance quotations.","nodes_scanned":len(new),"internal":internal,"external":external,"review":review,"unresolved":unresolved,"status_fault_candidates":faults}
    diagnostics = ROOT / '.work/m2b-reference-diagnostics.json'
    diagnostics.parent.mkdir(exist_ok=True)
    diagnostics.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    assert not unresolved, unresolved
    assert not any(r["unclassified_candidates"] for r in review), [r for r in review if r["unclassified_candidates"]]
    (ROOT / "data/m2/new-references.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    note = f'''# M2 new-reference audit

`python tools/extract_m2_new_references.py` scans {len(new)} nodes from {len(docs)}
closed scheduled documents in the shared package registry. M1 extraction remains unchanged.
It records {len(internal)} internal occurrences, {sum(len(r["target_keys"]) for r in internal)}
occurrence-target pairs, {len(external)} typed external occurrences, zero missing
internal targets and zero unclassified subdivision-keyword candidates.

Each reference retains its exact normalized-text quotation and character span.
All internal targets are checked against the joined M1 and closed-M2 key/language
inventory, with actual status and territorial qualification attached. Hashes in
the review register identify the exact source nodes reviewed. The script is
offline and deterministic.

The M1 parser handles shared numeric, named-Act and local-reference syntax.
Reviewed rules handle words such as “section eighteen”, descriptive pointers,
historic external chapters, and the limited scope of inserted quotations.
The candidate audit additionally requires explicit dispositions for capitalized
Term/Terms and English/French clause tokens, including word-number lists and
reviewed anaphora. Own headings and generic clause descriptions are distinguished
from cross-references; zero candidates is still not an exhaustive-language proof.
CA1960's “subsection (2)” points to CA1867/99/2, and CA1965's corresponding
English/French quotation points to CA1867/29/2. Those references do not point
to similarly numbered provisions of their amending instruments. Act headings
are own labels; explicit cross-references in their descriptive long titles are
separately captured. Historical text stored only as provenance is not scanned.

The three formerly pending references in CA1871/5, CA1871/6 and CA1907/1/3
resolve only if all their target Acts are closed; otherwise they remain
explicit pending-document faults. `M2B-MENTION-REVIEW.md` accounts for these
and the fifty retained M1 schedule mentions. Other external types identify statutes
outside the frozen schedule, foreign constitutions, or open sets of legislation.
Historic references to RSC1970 chapters Y-2 and N-22 are not rewritten to the
modern chapters used elsewhere in M1.

Westminster10's “that section” and “any section” are recorded as conditional
possible-referent sets of sections2–6. The model does not assert that a particular
Dominion adopted every member. Geographic “part”, and generic rules/regulations,
were reviewed individually; exclusion spans and reasons remain in the register.

There are {len(faults)} status-fault candidate pairs in the current extraction.
Every pair is retained in the machine-readable status-fault register.
Westminster4's repeal
is expressly Canada-only; its Australian/other-Dominion references are not
mistaken for proof of repeal in those jurisdictions. These are structural review
candidates, not conclusions that the drafting is legally inconsistent.

The kernel can check the recorded graph. Extraction, reference scope and source
chain closure remain human-audited decisions. Zero residual keyword candidates
does not prove that natural-language interpretation has no additional implicit
dependencies.
'''
    (ROOT / "data/m2/new-reference-review.md").write_text(note)
    print(json.dumps({"nodes":len(new),"internal":len(internal),"targets":sum(len(r["target_keys"]) for r in internal),"external":len(external),"unresolved":len(unresolved),"unclassified":sum(len(r["unclassified_candidates"]) for r in review)},indent=2))


if __name__ == "__main__":main()
