# DONE — canadian-law-m3t5

**M3 tranche 5, Criminal Code (R.S.C. 1985, c. C-46), Parts IX to XIII
(ss. 321–467.2): PARTIAL, on the library-wide gate alone.**
The tranche is complete and every other bar item holds. The library-wide
clean-slate release gate (`python3 tools/verify.py`) was not run: it rebuilds the
M2 layer, which does not fit this lane's memory limit (handoff note 1). In its
place the whole Criminal Code layer was built from nothing and its axioms audited.

Branch: `criminal-code-tranche5`. Draft PR: https://github.com/derekblair/canadian-law-lean/pull/13.
Not merged.

This is the work of one lane in a fresh worktree of `main` at `7bd87e9`
(tranches 1 to 4 and the settlement of F1 to F3 merged). Nothing was inherited:
no WIP, no build product.

## Bar

| Bar item | Result |
|---|---|
| Scope | **One tranche: tranche 5**, Parts IX, X, XI, XII, XII.1, XII.2 and XIII, sections 321 to 467.2, the fifth tranche of `data/m3/tranches.json`. Tranche 6 is not in this branch. |
| Nodes | 1,546 English + 1,520 French = 3,066 new nodes in 221 section nodes per language (77, 62, 28, 15, 2, 25 and 12 by Part; 18 repealed). Joined catalogue through tranche 5: **13,151 nodes**. |
| Bilingual structure | 1,517 pairs; 29 English-only keys and 3 French-only keys (paragraphs, subparagraphs and continued text that one version sets apart; three repealed definitions of subsection 462.3(1)). |
| Citations | 599 English and 556 French occurrences: 1,550 internal edges (801 / 749), 330 promoted forward edges of tranches 1–4 (68 / 64 / 156 / 42 by source tranche; 165 / 165 by language), 54 forward edges (27 / 27) into tranches 6–11, 62 external (31 / 31), **2 unresolved** (1 / 1). |
| Repealed targets | 1 edge per language: subsection 429(2) cites a range that spans the repealed section 444. |
| Definition graph | 846 term nodes joined (150 new: 75 English and 75 French, all defined in tranche 5). 3,316 use sites: 3,302 by scope, 3 mention, 10 pointer, 1 external. Findings: 1,408 ungoverned uses of 55 terms, 3 ambiguous, 2 resolved to a repealed definition, 11 conditional, 14 self-uses, 2 defined-but-unused, 0 unmatched pointers, 24 surfaces defined only for other Parts (322 occurrences), 4 English and 2 French definition sites with no term node of the other language. |
| Lean layer | `CanadianLaw/CriminalCode/Tranche5/`, namespace `CanadianLaw.CriminalCode.Tranche5`, 10 files. **Every module of the Criminal Code layer (51, umbrellas included) was compiled from nothing in this worktree, in this lane, with the full kernel check: `lake clean`, then `lake build CanadianLaw.CriminalCode`, "Build completed successfully (55 jobs)", exit 0, no `sorry`**, at `936c4bc` (`verification/tranche5-build.log`). 4,829 new named theorems; `Audit.lean` and `theorems.json` cover **16,608**. |
| sorry / admit / native_decide | **0 / 0 / 0** in all 108 Lean files (the gate's scan, run by its own `main()`). |
| Axioms | Criminal Code layer audited: **15,909 named theorems in 37 modules** (609, 3,100, 2,777, 4,594 and 4,829 by tranche), each a subset of `propext`, `Classical.choice` and `Quot.sound`: 6,665 on none, 4,696 on `propext`, 1,386 on `propext` and `Quot.sound`, 3,162 on all three (`verification/tranche5-axioms.log`). **Standard axioms only.** The 699 M1–M2e theorems were not audited in this lane; no M1–M2e source changed. |
| Governance (F2) | `every_use_governed_or_reported` holds with no exception in tranche 5. It would be false of a pointer or mention use without a term node. The three exceptions of tranche 4 stay named by id. |
| Fault IDs (F1) | No released ID moved, none is missing. New findings on released tranches are numbered after tranche 5's own. |
| Regeneration | **PASS**: the gate's pre-Lean stage (`tools/verify.py`'s own `main()`, stopped at its first `lake` command) leaves a clean export of `936c4bc` byte-identical, under `PYTHONHASHSEED` 0–7 for the six M3 generators and the gate's five post-steps, and 100–103 for the whole stage (`verification/tranche5-regeneration-seeds.log`). |
| Fault catalogue | Tranche 5 adds **110 findings, M3-F309–M3-F418**, and three on tranches 2 and 4, **M3-F419–M3-F421**; catalogue total **483** = 62 (M1–M2e) + 421 (M3). |
| Paper | 21 pages (tranche 4: 18), built and inspected page by page (`verification/pdf-review.md`). SHA-256 `b678b37e7fbe80e856f3cf34d4a3434ad67f930a2af21cca20521a77d6b3ad6c`. |
| Clean-slate library build and gate | **NOT RUN in this lane.** `verification/result.json`, `axioms.log`, `build.log` and `paper-build.log` are those of the last gate run, at `1608bbe` (11,555 theorems). They say nothing of this head. |

The 110 findings: 55 used-but-undefined terms, 22 sections whose versions cite
different targets, 20 bilingual structure asymmetries, 3 homonyms, 1 unresolved
citation, 1 citation of repealed text, 1 citation-placement table and 7
definition-graph catalogue entries.

## Tranches 2 to 4 are corrected by this branch

The definition index had missed the definitions that the source marks as
references: "In this section, computer data has the same meaning as in subsection
342.1(2)" (subsection 430(8)). It now reads them (`tools/m3_extract.py`), which
adds 13 sites to the index of the whole Code and changes none.

- Tranche 2 gains "passport" (57(5)): 447 joined term nodes (was 445), 3,216 use
  sites (3,206), 357 ungoverned uses (356). M3-F419.
- Tranche 4 gains "document" (241.4(4), with section 321's definition, which it
  adopts): 696 (690), 3,345 (3,328), 1,158 (1,142). M3-F420.
- Tranche 3 changes only in its joined term nodes, 567 (565).
- **No use that was resolved before is resolved differently.**

Uses that resolve to a definition the consolidation prints as repealed are now
listed exactly (`repealed_uses_exact`): 42 in tranche 4 (M3-F421) and 2 in tranche
5 (M3-F415). **The resolution rule is unchanged.** `DefinitionGraph.lean` gains one
predicate.

`Tranche2/Definitions.lean`, `Tranche3/Definitions.lean` and
`Tranche4/Definitions.lean` are regenerated and rebuilt. Tranche 1's
`Uniqueness.lean` gains an elaboration option and no change of statement.

## Statements are faithful

- The unresolved citation, "paragraph 462.43(a)" in paragraph 462.33(10)(a), is
  recorded in both languages with its reason and never given a witness, though the
  only paragraph (a) of that section is easy to guess (M3-F309).
- The range of subsection 429(2) keeps its edge to the repealed section 444, with
  the target status recorded (M3-F310).
- The ambiguous uses are reported, not decided: "counsel" in section 464 is the
  verb (M3-F411), "property" in subsection 430(4.1) has two local definitions
  (M3-F413), and "designated substance offence" has one in force and one repealed
  (M3-F412).
- Three repealed definitions of subsection 462.3(1) stand in one language only. The
  source offers no pairing, and nothing was paired by hand.
- Three template sentences of the fault generator were untrue of this tranche.
  They are now computed from the data or guarded by the text they describe.

## Handoff notes

1. **The release gate needs a run outside this lane.** `tools/verify.py` rebuilds the
   whole library from nothing, and `CanadianLaw.JoinedCorpus` needs more memory than
   12 GiB (`verification/f1f3-gate-bakkie.log`: stopped at 9.2 GiB resident and 2.9
   GiB swapped, still growing). The other module that failed in that run,
   `CriminalCode.Uniqueness`, met the task cap; it no longer does
   (`MILESTONE-29.md`, "Build"). `tools/verify.py` is unchanged.
2. **A question for the owner of the resolution rule:** should it read a
   definition's status? It would leave all 42 uses of tranche 4 and one of tranche 5
   without a governing definition. Nothing here depends on the answer.
3. **`Parents.lean` wants block access before tranche 6.** It took 889 s at 13,151
   nodes, against 542 s at 10,085: each chunk certificate evaluates the joined list
   from its head. It is not changed here, because that alters the shape of a proof and
   nothing is wrong.
4. **What the generator does not assert before the kernel sees it:** the
   incorporation links and the one-language site lists. For tranche 5 they were
   recomputed in Python first, and all were right.
5. **No coordinator report was filed.** `~/projects/fleet-harness/reports/` does not
   exist as this lane sees the disk. This token and the PR carry the findings.

## Milestones and head

- `8f101ef`: the data layer and the generated Lean layer of tranche 5; the corrected
  definition index; the new exact list; faults, statistics and paper text.
- `18cc34f`: the paper PDF, built and inspected.
- `936c4bc`: a comment in `Tranche5/Support.lean`. **The clean build, the axiom audit
  and the regeneration sweep are of this head.**
- Then Milestone 29, with the evidence files and this token. It changes records only.

Evidence: `verification/tranche5-build.log`, `tranche5-axioms.log`,
`tranche5-regeneration-seeds.log`, `pdf-review.md`, `pdf-review.json` and
`pdfinfo.log`.
