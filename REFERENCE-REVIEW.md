# Cross-reference extraction and review

Generated from the pinned local-text nodes in `data/corpus.json` by
`python3 tools/extract_references.py`. The extractor uses only the Python
standard library and performs no network requests.

| Measure | Count |
|---|---:|
| Provision/version nodes scanned | 889 |
| Internal reference occurrences | 358 |
| Internal occurrence-target pairs | 485 |
| Typed external reference occurrences | 277 |
| Unresolved internal targets | 0 |
| Unclassified subdivision-keyword candidates | 0 |
| Live-source/repealed-or-spent-target candidates | 9 |
| Bilingual keys with equal target sets | 228 |
| Bilingual keys with unequal target sets | 2 |

## Method and scope

Every occurrence records its source key, language, exact normalized-text
span and quotation. Internal references carry all target keys, the
target language, status and territorial qualification. External records
are typed (`statute`, `proclamation`, `scheduledDocument`,
`scheduledProvision`, `namedEnactment`, `constitutionalCollection`, or
`genericLegislation`); they are deliberately not corpus-resolution claims.

Numbered sections, subsections, paragraphs, classes and rules are parsed
in their Act and local subsection context. French forms such as `41d)`
and `23(1)a)` normalize to the same hierarchical keys as the English
forms. Section ranges include inserted labels: 16–20 includes 16.1.
Self-references to this Act, this Part, this section and this Charter
resolve to explicit group/provision nodes. Descriptive incorporation in
CA1867 ss. 87 and 90 resolves respectively to ss. 44–49 and 53–57.
The s. 91(29) exception reference resolves to s. 92(10)(a)–(c).
CA1867 s. 147 refers descriptively to s. 26 despite retaining historical
numbers; resolution does not certify that its numbers remain current.

Modernization-table references use the affected Act as their scope:
row 1 targets CA1867, while other rows refer to external scheduled
enactments. A section number in one of those other rows is never
silently resolved to the same number in CA1982. Canada Act Schedule B
aliases CA1982; Schedule A aliases the French Canada Act. Column
references resolve to the modernization schedule as a group; no
claim about a separately encoded table-column entity is made.

The review register scans every node for legislative-subdivision words
in both languages. Every residual match was inspected and either
captured or recorded as a specific exclusion, such as geographic
“Part”, articles of manufacture, “rule of law”, or an own heading.
The register includes empty-text container nodes. Ordinary pronominal
anaphora about people, events, or future instruments are not provision
citations. General legal terms and unnumbered within-sentence lists
are not silently interpreted as particular statutory provisions.

Extraction and linguistic scope assignment remain human-reviewed
modeling decisions. The kernel resolution theorem checks the recorded
references; it does not prove natural-language extraction completeness.
Zero residual keyword candidates is a reproducible review check, not
a theorem that no possible implicit semantic dependency exists.

## Bilingual differences retained

Literal reference occurrence counts are not generally equal: translated
sentences can repeat or elide a pointer while retaining its target set.
Even equality of target sets has the following exceptions, preserved
rather than repaired by adding a missing reference.

| Source key | English-only targets | French-only targets |
|---|---|---|
| `CanadaAct1982/3` | `CA1982/act` |  |
| `CA1982/43` |  | `CA1982/43` |

Canada Act s. 3 explicitly mentions Schedule B in English; its French
sentence mentions Schedule A but not B. CA1982 s. 43 adds the explicit
self-reference “Le présent article” in French. These are textual
reference-graph differences, not conclusions of legal inconsistency.

## Status findings

See `data/reference-faults.json` for every live-source citation of a
repealed/spent target. Some are intentional repeal instructions
(CA1982 s. 54 and modernization row 1). They are fault candidates,
not automatically drafting mistakes. All recorded citations of spent
schedules remain visible even when the citing source is also spent.
The Quebec restriction on CA1982 s. 23(1)(a) travels with the target
as a territorial qualification; it is not misreported as nationwide
non-commencement.
