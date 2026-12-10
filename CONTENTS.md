# M1, M2, M2b and M3 catalogue

| Module | Contents |
|---|---|
| [Provision](CanadianLaw/Provision.lean) | Act/language identity, local text, source hashes, hierarchy, statuses and Quebec commencement qualification. |
| [Constitution1867](CanadianLaw/Constitution1867.lean) | 429 English nodes, including all 155 sections and six schedules. |
| [Constitution1982](CanadianLaw/Constitution1982.lean) | 224 nodes per language, including 65 sections and the modernization schedule. |
| [CanadaAct1982](CanadianLaw/CanadaAct1982.lean) | Six nodes per language, including all four sections. |
| [Corpus](CanadianLaw/Corpus.lean) | Complete 889-node catalogue, exact size and Act-qualified-key check. |
| [Uniqueness](CanadianLaw/Uniqueness.lean) | Kernel proof that all 889 language/key coordinates are distinct, using finite separating certificates and proved merge/permutation lemmas. |
| [Charter](CanadianLaw/Charter.lean) | Part I view, 35 sections per language and territorial commencement rule. |
| [Reference](CanadianLaw/Reference.lean) | Proof-carrying internal references and typed external mentions. |
| [References](CanadianLaw/References.lean) | 485 checked target links in generated chunks and 277 external mentions. |
| [Correspondence](CanadianLaw/Correspondence.lean) | 230-pair bijection; numbering, hierarchy and status equality; exact two-exception reference comparison. |
| [Semantics](CanadianLaw/Semantics.lean) | 40 theorems covering the specified powers, Charter, amendments, time rules and legislative arithmetic. |
| [SemanticBridge](CanadianLaw/SemanticBridge.lean) | Seven completeness/source-status bridges from semantic enumerations to the entire pinned corpus. |
| [Audit](CanadianLaw/Audit.lean) | Explicit axiom readout for every public named theorem, generated from the module declarations. |

## Source and review artefacts

| File | Purpose |
|---|---|
| [PIN-MANIFEST.md](PIN-MANIFEST.md) | Frozen scope, toolchain, normalization convention and exact count tables. |
| [sources/MANIFEST.json](sources/MANIFEST.json) | Original URLs, retrieval timestamps and byte hashes for every downloaded file. |
| [PDF-INVENTORY.md](PDF-INVENTORY.md) | Independent official PDF section extraction and HTML comparison. |
| [data/corpus.json](data/corpus.json) | Reproducible normalized provision data and status provenance. |
| [data/references.json](data/references.json) | Exact occurrence spans, resolved target metadata, typed external mentions and per-node review register. |
| [REFERENCE-REVIEW.md](REFERENCE-REVIEW.md) | Extraction grammar, manual classifications, completeness boundary and bilingual exceptions. |
| [FAULTS.md](FAULTS.md) | M1, M2, M2b and M3 findings with source and amendment provenance. |
| [SEMANTIC-NOTES.md](SEMANTIC-NOTES.md) | Explicit modeling assumptions and source qualifications. |
| [paper/preprint.tex](paper/preprint.tex) | Editable preprint source. |
| [paper/preprint.pdf](paper/preprint.pdf) | Compiled preprint. |
| [verification/result.json](verification/result.json) | Final clean-build, axiom, count, reproducibility and PDF evidence. |

Generators live under [tools/](tools/). All extraction uses the pinned local
sources. M2 adds only source-closed scheduled enactments; pending identities remain inventory records.

## Scheduled-document modules and evidence

| Module or file | Contents |
|---|---|
| [ScheduledData](CanadianLaw/ScheduledData.lean) | 1,624 derived provision nodes for 28 closed additions. |
| [JoinedCorpus](CanadianLaw/JoinedCorpus.lean) | 2,513 nodes, M1 prefix preservation, qualified keys and recorded source hashes. |
| [ScheduleInventory](CanadianLaw/ScheduleInventory.lean) |All 30 frozen rows, 28 closed additions, Manitoba pending; literal closed/pending row lists in the headline coverage theorem. |
| [ScheduledParents](CanadianLaw/ScheduledParents.lean) |Proof-carrying parent identities, languages and Acts. |
| [JoinedUniqueness](CanadianLaw/JoinedUniqueness.lean) |Distinct language/key coordinates over the joined corpus. |
| [JoinedReferences](CanadianLaw/JoinedReferences.lean) | 1,651 checked edges and 367 typed external/pending mentions; M1 references preserved separately. |
| [ScheduledSemantics](CanadianLaw/ScheduledSemantics.lean) |Source-linked retirement boundary and historical 1975 Senate arithmetic. |
| [PIN-MANIFEST-M2.md](PIN-MANIFEST-M2.md) |Full schedule inventory, per-document language/status counts, amendment chains and pending links. |
| [M2-SOURCE-REVIEW.md](M2-SOURCE-REVIEW.md) |Historical M2 source/subset review and explicit legal trust boundary; M2b review is separate below. |
| [data/m2-corpus.json](data/m2-corpus.json) |Derived nodes and additional source/quotation-scope metadata. |
| [data/m2-references.json](data/m2-references.json) |Joined occurrence spans, source contexts, target statuses and retained external reasons. |
| [M2-FAULT-DETAILS.md](M2-FAULT-DETAILS.md) |All marked-target reference observations and finite numbering/hierarchy checks. |

## M2b evidence

| File | Contents |
|---|---|
| [M2B-COVERAGE](M2B-COVERAGE.md) | All nine follow-up document verdicts, counts and exact coverage claim. |
| [M2B-MENTION-REVIEW](M2B-MENTION-REVIEW.md) | Every one of the original 53 pending mentions: 42 resolved, 11 individually fault-reported. |
| [M2B-INTEGRATION-REVIEW](M2B-INTEGRATION-REVIEW.md) | Author-team source comparisons, code review and release evidence. |
| [Prairie review](M2B-PRAIRIES-SOURCE-REVIEW.md) | Alberta/Saskatchewan bilingual transcription and Manitoba residual gaps. |
| [Union-Order review](M2B-UNION-ORDERS-SOURCE-REVIEW.md) | Rupert's Land, British Columbia and PEI source chains. |
| [Boundary/resource/Newfoundland review](M2B-BOUNDARY-RESOURCES-NEWFOUNDLAND-SOURCE-REVIEW.md) | Complete schedules, current amendments, authority and territorial qualifications. |
| [Manitoba follow-up](data/m2b/manitoba-followup.md) | Sources obtained, qualified repeal problem and exact remaining links. |
| [M2b source decisions](data/m2b/) | Reproducible transcriptions, source decisions, acquisition and mention ledgers. |

The corpus and reference JSON filenames retain their M2 names because M2b extends
the same structural layer. There is no separate parallel formal corpus.

## M3 tranche 1: Criminal Code, Part I

| Module or file | Contents |
|---|---|
| [CriminalCode](CanadianLaw/CriminalCode.lean) | Generated umbrella importing every M3 module. |
| [CriminalCode/Support](CanadianLaw/CriminalCode/Support.lean) | Hand-written census, tranche, citation-edge and forward-edge vocabulary and checks. |
| [CriminalCode/DefinitionGraph](CanadianLaw/CriminalCode/DefinitionGraph.lean) | Hand-written term-node, scope and use-site vocabulary, and the resolution rule the kernel recomputes. |
| [CriminalCode/Data](CanadianLaw/CriminalCode/Data.lean) | 708 English and 681 French tranche-1 `Provision` nodes. |
| [CriminalCode/Corpus](CanadianLaw/CriminalCode/Corpus.lean) | Corpus, sizes, tranche-1 scope, key qualification, source records and statuses. |
| [CriminalCode/Uniqueness](CanadianLaw/CriminalCode/Uniqueness.lean) | Fingerprint/permutation certificate: no language/key collision. |
| [CriminalCode/Parents](CanadianLaw/CriminalCode/Parents.lean) | Every parent resolves to an earlier node of the same language. |
| [CriminalCode/Bilingual](CanadianLaw/CriminalCode/Bilingual.lean) | Pair completeness with the exact English-only and French-only keys. |
| [CriminalCode/Census](CanadianLaw/CriminalCode/Census.lean) | Whole-Code section census in both languages, tranche map and tranche-1 coverage. |
| [CriminalCode/References](CanadianLaw/CriminalCode/References.lean) | 446 internal `ResolvedReference`s, 440 census-checked forward edges and 127 external citations. |
| [CriminalCode/Definitions](CanadianLaw/CriminalCode/Definitions.lean) | 311 term nodes with checked sites, 831 checked use sites and exact finding lists. |
| [PIN-MANIFEST-M3.md](PIN-MANIFEST-M3.md) | Snapshot, provision counts by Part and status, bilingual position and the whole-Code tranche map. |
| [sources/m3/criminal-code/MANIFEST.json](sources/m3/criminal-code/MANIFEST.json) | URLs, retrieval times and SHA-256 of the six pinned source files. |
| [data/m3/](data/m3/) | Census, tranche plan, nodes, references (`references.json`) and definition graph (`definitions.json`). |
| [paper/m3-statistics.tex](paper/m3-statistics.tex) | Generated counts printed by the preprint's M3 section. |

The M3 generators are `tools/m3_*.py` (snapshot, extraction, manifest, citations,
references, definitions, Lean rendering, faults and report), sharing
`tools/lean_render.py` with the M2 generator.

