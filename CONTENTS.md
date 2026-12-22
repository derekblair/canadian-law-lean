# M1 to M3 catalogue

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
| [FAULTS.md](FAULTS.md) | M1 to M3 findings with source and amendment provenance; the rule for M3 fault IDs and the map of those that moved. |
| [SEMANTIC-NOTES.md](SEMANTIC-NOTES.md) | Explicit modeling assumptions and source qualifications. |
| [paper/preprint.tex](paper/preprint.tex) | Editable preprint source. |
| [paper/preprint.pdf](paper/preprint.pdf) | Compiled preprint. |
| [verification/result.json](verification/result.json) | Final clean-build, axiom, count, reproducibility and PDF evidence. |

Generators live under [tools/](tools/). All extraction uses the pinned local
sources. M2 adds only source-closed scheduled enactments; pending identities remain inventory records.

## Scheduled-document modules and evidence

| Module or file | Contents |
|---|---|
| [ScheduledData](CanadianLaw/ScheduledData.lean) | 1,744 derived provision nodes for 29 closed additions. |
| [JoinedCorpus](CanadianLaw/JoinedCorpus.lean) | 2,633 nodes, M1 prefix preservation, qualified keys and recorded source hashes. |
| [ScheduleInventory](CanadianLaw/ScheduleInventory.lean) |All 30 frozen rows, 29 closed additions, none pending; the headline theorem `section52_ab_full_document_coverage` states rows 1–30 and an empty pending list. |
| [ScheduledParents](CanadianLaw/ScheduledParents.lean) |Proof-carrying parent identities, languages and Acts. |
| [JoinedUniqueness](CanadianLaw/JoinedUniqueness.lean) |Distinct language/key coordinates over the joined corpus. |
| [JoinedReferences](CanadianLaw/JoinedReferences.lean) | 1,715 checked edges and 355 typed external mentions; M1 references preserved separately. |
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
| [M2B-MENTION-REVIEW](M2B-MENTION-REVIEW.md) | Every one of the original 53 pending mentions, all resolved since the Manitoba closure. |
| [M2B-INTEGRATION-REVIEW](M2B-INTEGRATION-REVIEW.md) | Author-team source comparisons, code review and release evidence. |
| [Prairie review](M2B-PRAIRIES-SOURCE-REVIEW.md) | Alberta/Saskatchewan bilingual transcription and Manitoba residual gaps. |
| [Union-Order review](M2B-UNION-ORDERS-SOURCE-REVIEW.md) | Rupert's Land, British Columbia and PEI source chains. |
| [Boundary/resource/Newfoundland review](M2B-BOUNDARY-RESOURCES-NEWFOUNDLAND-SOURCE-REVIEW.md) | Complete schedules, current amendments, authority and territorial qualifications. |
| [Manitoba follow-up](data/m2b/manitoba-followup.md) | Sources obtained, qualified repeal problem and exact remaining links. |
| [M2b source decisions](data/m2b/) | Reproducible transcriptions, source decisions, acquisition and mention ledgers. |

The corpus and reference JSON filenames retain their M2 names because M2b extends
the same structural layer. There is no separate parallel formal corpus.

## Manitoba evidence (M2c–M2e)

| File | Contents |
|---|---|
| [M2C-SOURCE-REVIEW](M2C-SOURCE-REVIEW.md) | Revision, federal-modifier and provincial chains; the 1927 gap as it stood after M2c. |
| [M2C-PROVISION-INVENTORY](M2C-PROVISION-INVENTORY.md) | The 59 research coordinates and their M2c dispositions. |
| [M2C-MENTION-REVIEW](M2C-MENTION-REVIEW.md) | The 13 retained Manitoba-related mentions, all resolved after M2e. |
| [M2D-SOURCE-REVIEW](M2D-SOURCE-REVIEW.md) | The M2d acquisition search and its recorded blocker. |
| [M2E-SOURCE-REVIEW](M2E-SOURCE-REVIEW.md) | RSC 1906 c. 99 and the 1927 reprints: sources, transcription checks and the ss. 19–20 verdict. |
| [Continuity collation](data/m2e/continuity.md) | Section-by-section 1906 → 1927 comparison of c. 99/c. 124, with every difference classified. |
| [Manitoba decisions](data/m2e/manitoba-decisions.json) | Status principle, per-coordinate statuses and bases, the s. 1 splice and reviewed reference decisions. |
| [Manitoba package](data/m2e/manitoba.json) | The closed row-2 package emitted by `tools/m2e_manitoba.py`. |
| [Derived snapshot](sources/derived/m2b/ManitobaAct1870.md) | Every Manitoba node with its source, hash and status basis. |
| [M2e witnesses](data/m2e/text/) | Visual transcriptions of RSC 1906 c. 99, RSC 1927 c. 124 and 1877 c. 6 s. 1. |

## M3 tranche 1: Criminal Code, Part I

| Module or file | Contents |
|---|---|
| [CriminalCode](CanadianLaw/CriminalCode.lean) | Generated umbrella importing every M3 module. |
| [CriminalCode/Support](CanadianLaw/CriminalCode/Support.lean) | Hand-written census, tranche, citation-edge and forward-edge vocabulary and checks. |
| [CriminalCode/DefinitionGraph](CanadianLaw/CriminalCode/DefinitionGraph.lean) | Hand-written term-node, scope and use-site vocabulary, the resolution rule the kernel recomputes, and the predicates of the finding lists. |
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
| [data/m3/](data/m3/) | Census, tranche plan, nodes, references (`references.json`), definition graph (`definitions.json`) and the register of fault IDs (`fault-ids.json`). |
| [paper/m3-statistics.tex](paper/m3-statistics.tex) | Generated counts printed by the preprint's M3 section. |

The M3 generators are `tools/m3_*.py` (snapshot, extraction, manifest, citations,
references, definitions, Lean rendering, faults, fault IDs and report), sharing
`tools/lean_render.py` with the M2 generator.

## M3 tranche 2: Criminal Code, Parts II, II.1, III and IV

A layer over the joined catalogue: tranche 1's nodes keep their positions and
every tranche-1 certificate is reused. The tranche join model is
`tools/m3_tranches.py`; the tranche's data is in `data/m3/tranche2/`.

| Module or file | Contents |
|---|---|
| [CriminalCode/Tranche2](CanadianLaw/CriminalCode/Tranche2.lean) | Generated umbrella importing every tranche-2 module. |
| [CriminalCode/Tranche2/Support](CanadianLaw/CriminalCode/Tranche2/Support.lean) | Hand-written chunk-composition lemmas (`all_of_take_drop`, `tail_split`), `UnresolvedCitation`, `unusedNewTerms`, and the block-access lemmas. |
| [CriminalCode/Tranche2/Data](CanadianLaw/CriminalCode/Tranche2/Data.lean) | 1,640 English and 1,549 French tranche-2 `Provision` nodes. |
| [CriminalCode/Tranche2/Corpus](CanadianLaw/CriminalCode/Tranche2/Corpus.lean) | Joined catalogue of 4,578 nodes, kept as blocks of 64 with `joined_get`; scope, keys, sources, statuses, exact repealed list, kind lists. |
| [CriminalCode/Tranche2/Uniqueness](CanadianLaw/CriminalCode/Tranche2/Uniqueness.lean) | No language/key collision in the joined catalogue. |
| [CriminalCode/Tranche2/Parents](CanadianLaw/CriminalCode/Tranche2/Parents.lean) | Every joined node's parent resolves; the roots are tranche 1's. |
| [CriminalCode/Tranche2/Bilingual](CanadianLaw/CriminalCode/Tranche2/Bilingual.lean) | Pair completeness, the involution of the pairing and the exact one-language lists. |
| [CriminalCode/Tranche2/Census](CanadianLaw/CriminalCode/Tranche2/Census.lean) | The new section nodes are exactly the census sections of the four Parts. |
| [CriminalCode/Tranche2/References](CanadianLaw/CriminalCode/Tranche2/References.lean) | 2,038 internal `ResolvedReference`s, 154 promoted edges, 616 forward edges, 175 external and 1 unresolved citation, with the exact repealed-target lists (regenerated with tranche 3). |
| [CriminalCode/Tranche2/Definitions](CanadianLaw/CriminalCode/Tranche2/Definitions.lean) | Term sites through tranche 2, 3,216 checked use sites, and the exact tranche-2 finding lists (regenerated with tranche 3; its term node of subsection 136(2) states the scope of section 136 from tranche 4; "passport", subsection 57(5), is a term node from tranche 5). |
| [MILESTONE-26.md](MILESTONE-26.md) | Repairs to the predecessor's layer, the build constraints, what is verified and what is not. |
| [DONE-canadian-law-m3t2.md](DONE-canadian-law-m3t2.md) | The tranche's DONE token: PARTIAL, with the open bar item. |
| [REVIEW-criminal-code-tranche2.md](REVIEW-criminal-code-tranche2.md) | Crossed review of draft PR #8: every claim checked first-hand; verdict FAIL on one open item (the gate has not completed; `verification/result.json` is tranche 1's). |

## M3 tranche 3: Criminal Code, Parts V, VI and VII

A layer over the joined catalogue of tranches 1 and 2, built like tranche 2
(`tools/m3_tranches.py`); the tranche's data is in `data/m3/tranche3/`. Building
it corrects two tranche-2 modules, which are regenerated with it: the citation
grammar reads historical glosses, list connectors and instruments introduced
by a parent unit, and the definition index reads the plural "have the same
meanings as".

| Module or file | Contents |
|---|---|
| [CriminalCode/Tranche3](CanadianLaw/CriminalCode/Tranche3.lean) | Generated umbrella importing every tranche-3 module. |
| [CriminalCode/Tranche3/Support](CanadianLaw/CriminalCode/Tranche3/Support.lean) | Hand-written: tranche 2's chunk-composition and block-access lemmas exported under the tranche-3 namespace; nothing is re-proved. |
| [CriminalCode/Tranche3/Data](CanadianLaw/CriminalCode/Tranche3/Data.lean) | 1,138 English and 1,135 French tranche-3 `Provision` nodes. |
| [CriminalCode/Tranche3/Corpus](CanadianLaw/CriminalCode/Tranche3/Corpus.lean) | Joined catalogue of 6,851 nodes, kept as blocks of 64 with `joined_get`; scope, keys, sources, statuses, exact repealed list, kind lists. |
| [CriminalCode/Tranche3/Uniqueness](CanadianLaw/CriminalCode/Tranche3/Uniqueness.lean) | No language/key collision in the joined catalogue; the certificate's joined lists are written in the balanced form its permutation theorem states. |
| [CriminalCode/Tranche3/Parents](CanadianLaw/CriminalCode/Tranche3/Parents.lean) | Every joined node's parent resolves; the roots are tranche 1's. |
| [CriminalCode/Tranche3/Bilingual](CanadianLaw/CriminalCode/Tranche3/Bilingual.lean) | Pair completeness, the involution of the pairing and the exact one-language lists (12 English-only, 9 French-only keys). |
| [CriminalCode/Tranche3/Census](CanadianLaw/CriminalCode/Tranche3/Census.lean) | The new section nodes are exactly the census sections of the three Parts. |
| [CriminalCode/Tranche3/References](CanadianLaw/CriminalCode/Tranche3/References.lean) | 1,290 internal `ResolvedReference`s, 26 promoted edges, 500 forward edges, 128 external and 8 unresolved citations, with the exact repealed-target lists. |
| [CriminalCode/Tranche3/Definitions](CanadianLaw/CriminalCode/Tranche3/Definitions.lean) | Term sites through tranche 3, 1,933 checked use sites, and the exact tranche-3 finding lists (its term node of subsection 153.1(2) states the scope of section 153.1 from tranche 4). |
| [tools/layer_audit.py](tools/layer_audit.py) | Axiom audit of one layer's named theorems, for a lane that cannot hold the whole library. |
| [MILESTONE-27.md](MILESTONE-27.md) | The audit of the preserved WIP, the two build repairs, what is verified and what is not. |
| [DONE-canadian-law-m3t3.md](DONE-canadian-law-m3t3.md) | The tranche's DONE token, with the open bar item. |
| [REVIEW-criminal-code-tranche3.md](REVIEW-criminal-code-tranche3.md) | Crossed review of draft PR #9: every claim checked first-hand; one gate-blocking generator defect fixed; verdict PARTIAL on one open item (the library-wide gate is stopped at `CanadianLaw.JoinedCorpus` in a 12 GiB lane as in a 4 GiB one; 6,712 of the 7,185 named theorems audited from a build from nothing; evidence in `verification/review3-*`). |

## M3 tranche 4: Criminal Code, Parts VIII and VIII.1

A layer over the joined catalogue of tranches 1 to 3, built like tranches 2
and 3 (`tools/m3_tranches.py`); the tranche's data is in `data/m3/tranche4/`.
Building it corrects the stated scope of three term nodes of tranches 2 and
3, whose modules are regenerated with it: the definition index no longer
reads the citations of an opening exception clause ("Subject to subsection
(3), consent means …") as a definition's scope, and reads the purpose clause
that follows the definiendum ("for the purposes of sections 271, 272 and
273").

| Module or file | Contents |
|---|---|
| [CriminalCode/Tranche4](CanadianLaw/CriminalCode/Tranche4.lean) | Generated umbrella importing every tranche-4 module. |
| [CriminalCode/Tranche4/Support](CanadianLaw/CriminalCode/Tranche4/Support.lean) | Hand-written: tranche 2's chunk-composition and block-access lemmas exported under the tranche-4 namespace; nothing is re-proved. |
| [CriminalCode/Tranche4/Data](CanadianLaw/CriminalCode/Tranche4/Data.lean) | 1,618 English and 1,616 French tranche-4 `Provision` nodes. |
| [CriminalCode/Tranche4/Corpus](CanadianLaw/CriminalCode/Tranche4/Corpus.lean) | Joined catalogue of 10,085 nodes, kept as blocks of 64 with `joined_get`; scope, keys, sources, statuses, exact repealed list, kind lists. |
| [CriminalCode/Tranche4/Uniqueness](CanadianLaw/CriminalCode/Tranche4/Uniqueness.lean) | No language/key collision in the joined catalogue; the certificate's joined lists are written in the balanced form its permutation theorem states. |
| [CriminalCode/Tranche4/Parents](CanadianLaw/CriminalCode/Tranche4/Parents.lean) | Every joined node's parent resolves; the roots are tranche 1's. |
| [CriminalCode/Tranche4/Bilingual](CanadianLaw/CriminalCode/Tranche4/Bilingual.lean) | Pair completeness, the involution of the pairing and the exact one-language lists (5 English-only, 3 French-only keys). |
| [CriminalCode/Tranche4/Census](CanadianLaw/CriminalCode/Tranche4/Census.lean) | The new section nodes are exactly the census sections of the two Parts. |
| [CriminalCode/Tranche4/References](CanadianLaw/CriminalCode/Tranche4/References.lean) | 2,237 internal `ResolvedReference`s, 354 promoted edges, 152 forward edges, 2 external and 2 unresolved citations, with the exact repealed-target lists. |
| [CriminalCode/Tranche4/Definitions](CanadianLaw/CriminalCode/Tranche4/Definitions.lean) | Term sites through tranche 4, 3,345 checked use sites, and the exact tranche-4 finding lists (from tranche 5, "document", subsection 241.4(4), is a term node and the uses that resolve to a repealed definition are listed). |
| [MILESTONE-28.md](MILESTONE-28.md) | The scope rule and what it corrects, the build in the lane, what is verified and what is not, and the corrections after the crossed review (F1 to F3). |
| [DONE-canadian-law-m3t4.md](DONE-canadian-law-m3t4.md) | The tranche's DONE token: PASS, by the gate of record (exit status not recorded, inferred). |
| [REVIEW-criminal-code-tranche4.md](REVIEW-criminal-code-tranche4.md) | Crossed review of draft PR #11: every claim checked first-hand; three non-blocking findings (fault IDs renumbered, one vacuous statement, three record sentences), settled after the merge; verdict PASS. The one item it left open, the library-wide gate, is closed by a run of the unmodified gate at `02aa374` on bakkie, started by the coordinator outside any lane: 98 modules, 11,555 named theorems, every expected value; its exit status was not recorded and is inferred from its output. The review's own evidence is in `verification/review4-*`. |
| [verification/tranche4-gate-bakkie.log](verification/tranche4-gate-bakkie.log) | The gate of record for tranche 4: how it was started, its output, the checks made of it, and the task and memory measurements that show why a 12 GiB, 256-task lane cannot hold the gate. |
| [verification/f1f3-settlement.log](verification/f1f3-settlement.log) | The checks behind the settlement of F1 to F3: the fault-ID rule under change, the generator's new check on mutated data, the bounded build, the Lean proofs that the old statement was vacuous and the new one is not, and the axiom audit. |
| [verification/f1f3-gate-bakkie.log](verification/f1f3-gate-bakkie.log) | The library-wide gate at `9b12883`, the head that settles F1 to F3, in a 12 GiB, 256-task lane: exit 1, at two modules the lane cannot hold. What was built and checked, what remains and the command for it, and a change that should let such a lane hold the gate. |

## M3 tranche 5: Criminal Code, Parts IX to XIII

A layer over the joined catalogue of tranches 1 to 4, built like tranches 2
to 4 (`tools/m3_tranches.py`); the tranche's data is in `data/m3/tranche5/`.
Building it corrects the definition index, which now reads a definition that
the source marks as a reference ("In this section, computer data has the same
meaning as in subsection 342.1(2)"), and the `Definitions` modules of tranches
2 to 4 are regenerated with it.

| Module or file | Contents |
|---|---|
| [CriminalCode/Tranche5](CanadianLaw/CriminalCode/Tranche5.lean) | Generated umbrella importing every tranche-5 module. |
| [CriminalCode/Tranche5/Support](CanadianLaw/CriminalCode/Tranche5/Support.lean) | Hand-written: tranche 2's chunk-composition and block-access lemmas exported under the tranche-5 namespace; nothing is re-proved. |
| [CriminalCode/Tranche5/Data](CanadianLaw/CriminalCode/Tranche5/Data.lean) | 1,546 English and 1,520 French tranche-5 `Provision` nodes. |
| [CriminalCode/Tranche5/Corpus](CanadianLaw/CriminalCode/Tranche5/Corpus.lean) | Joined catalogue of 13,151 nodes, kept as blocks of 64 with `joined_get`; scope, keys, sources, statuses, exact repealed list, kind lists. |
| [CriminalCode/Tranche5/Uniqueness](CanadianLaw/CriminalCode/Tranche5/Uniqueness.lean) | No language/key collision in the joined catalogue; the certificate's joined lists are written in the balanced form its permutation theorem states. |
| [CriminalCode/Tranche5/Parents](CanadianLaw/CriminalCode/Tranche5/Parents.lean) | Every joined node's parent resolves; the roots are tranche 1's. |
| [CriminalCode/Tranche5/Bilingual](CanadianLaw/CriminalCode/Tranche5/Bilingual.lean) | Pair completeness, the involution of the pairing and the exact one-language lists (29 English-only, 3 French-only keys). |
| [CriminalCode/Tranche5/Census](CanadianLaw/CriminalCode/Tranche5/Census.lean) | The new section nodes are exactly the census sections of the seven Parts. |
| [CriminalCode/Tranche5/References](CanadianLaw/CriminalCode/Tranche5/References.lean) | 1,550 internal `ResolvedReference`s, 330 promoted edges, 54 forward edges, 62 external and 2 unresolved citations, with the exact repealed-target lists. |
| [CriminalCode/Tranche5/Definitions](CanadianLaw/CriminalCode/Tranche5/Definitions.lean) | Term sites through tranche 5, 3,316 checked use sites, and the exact tranche-5 finding lists. |
| [MILESTONE-29.md](MILESTONE-29.md) | The definition index and what its correction changes in tranches 2 to 4, the uses that resolve to a repealed definition, the build in the lane, and what is verified and what is not. |
| [DONE-canadian-law-m3t5.md](DONE-canadian-law-m3t5.md) | The tranche's DONE token: PARTIAL, on the library-wide gate alone. |
| [verification/tranche5-build.log](verification/tranche5-build.log), [tranche5-axioms.log](verification/tranche5-axioms.log), [tranche5-regeneration-seeds.log](verification/tranche5-regeneration-seeds.log) | The lane's evidence: the clean build of the Criminal Code layer, its axiom audit, and the regeneration under twelve hash seeds. |
