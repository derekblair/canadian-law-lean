# DONE — canadian-law-m3t1

**M3 tranche 1, Criminal Code (R.S.C. 1985, c. C-46) snapshot, pin and Part I: PASS.**
All five frozen deliverables are done:
1. the bilingual source pin and the whole-Code tranche map;
2. the Part I provision nodes;
3. the s. 2 definition graph;
4. the cross-references;
5. the preprint's M3 section.

The branch includes main through `c708185` (M2e), merged at `bb57727`.

**Bar: PASS.**
- Clean-slate `lake build`: exit 0.
- `sorry` / `admit` / `native_decide`: 0 / 0 / 0.
- Every named theorem's axioms are a subset of `propext`, `Classical.choice` and `Quot.sound`.

**Release gate on the merged tree: PASS.** `python3 tools/verify.py` exited 0
(18 min 57 s; verified 2026-12-10T10:11:18Z).

| Required result | Verified value |
|---|---|
| Clean-slate build | `lake clean`, then `lake build`: exit 0, 70 jobs |
| Toolchain | Lean 4.35.0 (`eb6cafb7`), core and Std only; no Mathlib, packages or installs |
| sorry / admit / native_decide | 0 / 0 / 0. Counted by the gate, and by a separate scan of every `.lean` file with strings and comments stripped. |
| Axiom audit | All 1,308 named theorems (699 M1–M2e + 609 M3) depend only on a subset of the three. Main's `section52_ab_full_document_coverage` uses exactly the three. Of the 609 M3 theorems: 298 use no axiom, 42 use `propext`, 7 use `propext` and `Quot.sound`, and 262 use all three. |
| Source pin | 6 Justice Laws files: EN/FR XML, full text and index. Each has its URL, retrieval time (2026-12-10 UTC) and SHA-256. The consolidation is current to 2026-07-18. The sources manifest now verifies 410 files. |
| Whole-Code census | 1,696 sections per language: 1,568 in force, 127 repealed, 1 placeholder. 43 divisions in 11 tranches. |
| Part I nodes | 708 English + 681 French = 1,389 nodes across 60 sections (short title, interpretation, Part I). 679 bilingual pairs, with exactly 29 English-only and 2 French-only keys. |
| Citation occurrences | 307 English and 306 French; 0 unresolved |
| Internal references | 446 kernel-checked `ResolvedReference`s, 223 per language; every target is in force |
| Forward references | 440 typed edges, 220 per language, into tranches 2–11, each checked against the census. One per language, 3.01(2)(d) to 718.3(8), targets repealed text (M3-F006). |
| External citations | 127: 64 English, 63 French |
| Definition sites indexed | 518 per language, Code-wide, each with its parsed stated scope. Five have none (see handoff note 1). |
| Term nodes | 311 in total. 151 English: 127 defined in Part I, and 24 later-Part nodes (2 by Act-wide stated scope, 20 by incorporation, 2 by explicit pointer). 160 French: 136 + 24. |
| Part I use sites | 831 English, broken down below. 36 self-uses are flagged; 0 pointers are unmatched. |
| Defined but unused | 42 Part I definitions are unused in Part I. "Her Majesty's Forces" is used nowhere in the Code. |
| Used but undefined | 72 terms the Code defines only for other Parts, with 637 occurrences in Part I |
| Fault catalogue | 34 M3 findings, M3-F001–M3-F034, broken down below. Catalogue total 96 = 62 for M1–M2e + 34 for M3. |
| PDF | Compiled with the existing Tectonic, cache-only. 11 pages, every page rendered at 110 DPI and inspected (`verification/pdf-review.md`). SHA-256 `cb8075a1dbd12b490731bcee38c30c01bb87ec59eb9e7ed0874976a1bc4c6eb6`. |
| Reproducibility | PASS in the gate on the merged tree |

The 831 Part I use sites:
- 806 resolve to one meaning;
- 16 are ungoverned (4 terms);
- 5 are conditional (s. 2.1);
- 3 are ambiguous ("counsel");
- 1 is external.

The 34 M3 findings:
- 5 pin and markup;
- 1 repealed target;
- 3 bilingual citation;
- 13 unit-structure;
- 12 definition-graph.

## Headline theorems

Every name below is in `CanadianLaw.CriminalCode`.

| Theorem | Statement | Axioms |
|---|---|---|
| `corpus_sizes` | 708 English, 681 French, 1,389 nodes | none |
| `tranche_one_scope` | every node lies in a tranche-1 division | none |
| `source_records` | every node names its language's pinned XML and has a text hash | none |
| `no_coordinate_collisions` | the language/key coordinates are distinct | all three |
| `every_parent_resolves` | every parent is a node of the corpus | `propext`, `Quot.sound` |
| `bilingual_pair_completeness` | every node has a partner of the same shape, or is a listed one-language key | `propext`, `Quot.sound` |
| `pair_counts` | 679 pairs, 29 English-only, 2 French-only | none |
| `census_labels_unique` | the census section labels are distinct | all three |
| `internal_reference_count` | 446 internal references | `propext`, `Quot.sound` |
| `every_internal_reference_resolves` | each resolves to a node with the recorded key, language and status | `propext`, `Quot.sound` |
| `internal_targets_in_force` | no internal citation targets repealed text | none |
| `forward_edges_target_later_tranches` | each forward edge's division is in its recorded tranche, and that tranche is later than 1 | `propext`, `Quot.sound` |
| `forward_repealed_targets_exact` | the repealed forward targets are exactly 3.01(2)(d) to 718.3(8), English and French | none |
| `term_sites_checked` | every term node's site is checked against the corpus or the census | `propext` |
| `uses_checked` | every use's governing term nodes equal the resolution rule's recomputation | `propext` |
| `ungoverned_uses_exact`, `ambiguous_uses_exact`, `conditional_uses_exact`, `defined_but_unused_exact` | the exact finding lists | none or `propext` |
| `incorporations_checked` | every incorporation link is checked | `propext` |

## Statements are faithful

Four natural targets are false. In each case the theorem states what is true,
with the exceptions listed exactly, and FAULTS.md reports them:
- Not every Part I use falls within a definition's stated scope: 16 do not.
- Not every governed use has one meaning: 3 are homonym-ambiguous, and 5 depend on the s. 2.1 condition, which is not evaluated.
- English and French are not parallel node for node: 29 keys are English-only and 2 are French-only.
- Not every citation targets in-force text: one per language targets the repealed 718.3(8).

No target was weakened silently. The kernel checks structure, references, the
stated resolution rule and arithmetic. Extracting the text and finding
occurrences are reproducible external steps (`tools/m3_*.py`). Interpretation
remains human.

## Handoff notes

1. **For later tranches (not in this tranche's catalogue).** Five definition sites
   have lead-ins that the scope grammar does not parse. They carry no scope and are
   not term nodes. I read each lead-in: none is Act-wide, so none can govern a
   Part I use.
   - EN 207(4.01) (Part VII, tranche 3): the English reads "In paragraph 4(c)",
     the French "À l'alinéa (4)c)". The English citation form is irregular and is
     a catalogue candidate for tranche 3.
   - FR 361(1) (Part IX, tranche 5): the French lead-in "L'expression …" states no
     scope; the English lead-in parses.
   - FR 487.055(3) (Part XV, tranche 6): the French has no lead-in; the English
     parses.
   - EN and FR 829(2) (Part XXVII, tranche 11): the lead-in states a condition
     (appeals in Nunavut), not a scope.
2. **Merged with main, as the coordinator directed.** Main `c708185` (PR #6,
   M2e) was merged at `bb57727`. Every conflict kept both lanes' content, and the
   preprint's section 5 heading now reads "full document coverage".
   `MILESTONE-24.md` lists each resolution. A full regeneration changed only the
   five expected generated files. Every M2-generated Lean file stayed
   byte-identical to main's.
3. **Titles for the coordinator.** Three pieces of text predate M3 and describe
   only the constitutional corpus:
   - the README title, "Canadian constitutional law in Lean 4";
   - the preprint's title, "A Structural Formalization of Canada's Constitution
     Acts in Lean 4";
   - the preprint abstract's first sentence ("a bounded constitutional corpus").

   Retitling is an editorial call, so they are left unchanged.
4. `BLOCKED.md` is the M2d record, now marked resolved by M2e. This lane is not
   blocked and does not change it.
5. The brief said there is no `gh` on this machine. There is, and it is
   authenticated. At the user's request this lane opened PR #7 itself, ready for
   review like PRs #1–#6 rather than as a draft.

## Milestones and head

- 22 (`9e4eafc`; first pushed as 19): snapshot and pin.
- 23 (`a011db5`; first pushed as 20): Part I nodes, references, definition
  graph, faults and paper.
- `cb6a9ab`: pre-merge release-gate evidence (69 jobs, 1,289 theorems),
  superseded by milestone 24.
- `bb57727`: merge of main (M2e).
- 24 (`918a2f1`): release-gate evidence on the merged tree.

Evidence files: `verification/result.json`, `build.log`, `axioms.log`,
`paper-build.log`, `pdfinfo.log`, and `pdf-review.md` / `pdf-review.json`.

Branch: `canadian-law-m3t1`. PR: https://github.com/derekblair/canadian-law-lean/pull/7.
Branch head when the evidence and verification were sealed:
**`918a2f1534f39b846ac43281e91ffe8b7df4e9dc`**.
This DONE token is committed afterwards as paperwork only. It changes no
verified formal data, source bytes or PDF. The final chat handoff reports the
resulting branch head.
