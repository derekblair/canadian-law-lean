# Milestone 28 — M3 tranche 4: Parts VIII and VIII.1

**Status: the tranche-4 Lean layer builds from nothing in this lane with the
full kernel check (no `sorry`), the named theorems of the whole Criminal Code
layer pass the axiom audit by the gate's own rule, the tranche-4 faults
block, the statistics and the paper section are generated, and the paper is
built and inspected. The library-wide release gate was not completed in this
lane. A run of the unmodified gate on bakkie closed it on 2026-12-22, its exit
status unrecorded and inferred from its output (last section), so the tranche
ends PASS.**

This milestone is the work of one lane in a fresh worktree of `main` at
`e932a0c`. Nothing was inherited: no WIP, no build product.

## Scope

Tranche 4 is the tranche plan's fourth tranche: Part VIII (offences against
the person and reputation) and Part VIII.1 (conveyances), sections 214 to
320.4. It is one tranche; tranche 5 (Parts IX to XIII) is not in this branch.

| | |
|---|---|
| Nodes | 1,618 English + 1,616 French = 3,234, in 246 section nodes per language (44 repealed) |
| Joined catalogue | 10,085 nodes |
| Pairing | 1,613 pairs; 5 English-only and 3 French-only keys |
| Citations | 699 / 681 occurrences: 2,237 internal (1,129 / 1,108), 354 promoted (175 / 179), 152 forward (76 / 76), 2 external, 2 unresolved |
| Definition graph | 690 term nodes (63 new English: 62 defined in tranche 4, 1 later-tranche); 3,328 use sites |
| Lean layer | `CanadianLaw/CriminalCode/Tranche4/`, 10 files, 4,370 named theorems |
| Findings | M3-F236–M3-F308 (73); catalogue 370 = 62 + 308 |

## The data layer

The pipeline of tranches 1 to 3 generated the tranche's data unchanged:
`m3_extract.py`, `m3_manifest.py`, `m3_references.py`,
`m3_definitions.py`. Two checks were made on the result, beyond the
generators' own assertions:

- **Citation recall against the source's own markup.** Every `XRefInternal`
  and `XRefExternal` span of the tranche-4 nodes (both languages) lies inside
  a parsed citation occurrence, and no head word followed by a number
  ("section 271", "paragraphe (2)") lies outside one. The three
  `DefinitionRef` spans outside an occurrence are the "as defined in"
  construction, whose citation is recorded as a numbered citation.
- **The 22 sections whose versions cite different targets** were read in
  both languages: each is a difference of drafting (the French "Les motifs de
  la décision" where the English says "The reasons provided under subsection
  (4)"; the English "under subsection (1)" where the French has none), not a
  gap of the grammar.

## The scope rule, and what it corrects

Tranche 3's record left a candidate: the definition index took every citation
of a definition's lead-in as its stated scope, so a lead-in opening with an
exception stated the wrong scope. Tranche 4 meets the worst case of it.
Subsection 273.1(1) reads "Subject to subsection (2) and subsection 265(3),
consent means, for the purposes of sections 271, 272 and 273, the voluntary
agreement …": the index gave "consent" the scope of subsections 273.1(2) and
265(3) — the two provisions it is subject to — and none of sections 271 to
273, where it applies.

The rule, in `tools/m3_definitions.py`, is the same for both languages:

- the citations of an opening exception clause of a lead-in ("Subject to …",
  "Notwithstanding …", "Despite …", "Sous réserve de …", "Nonobstant …",
  "Malgré …") are not the scope; the clause ends at the first comma outside
  parentheses ("Subject to subsection (2), for the purposes of sections 830
  to 838, appeal court means …" keeps the second citation);
- a purpose clause directly after the definiendum ("means, for the purposes
  of …", ", for the purposes of …", "consiste, pour l'application de …")
  states the scope.

It changes four index sites in the whole Code and no other: `136/2`
(tranche 2), `153.1/2` (tranche 3), `273.1/1` (tranche 4) and `829/1`
(tranche 11). Each now carries the scope its text states: section 136,
section 153.1, sections 271, 272 and 273, and sections 830 to 838.

Three consequences a reader of the counts should know:

- **Subsection 273.1(1) governs no use.** "Consent" does not occur in
  sections 271 to 273; the word occurs elsewhere (section 265, subsection
  273.2(a)(iii) in this tranche, later Parts), outside the stated scope. The
  term node is a defined-but-unused entry (M3-F268), which it should be: the
  kernel now states the scope the text states. Before the rule the node
  "governed" the uses in subsections 273.1(2) and 265(3).
- **Tranche 2 gains eleven ambiguous uses of "evidence".** Subsection 136(2)
  ("evidence, for the purposes of this section, does not include evidence
  that is not material") is indexed as an in-text definition — the grammar
  reads the "include" of "does not include" — and now states the scope of
  section 136, where the Part IV definition of section 118 also reaches. Both
  scopes are local, the stated rule ranks nothing between two local scopes,
  and the eleven uses in section 136 resolve to both term nodes (M3-F155,
  new). The subsection carves immaterial evidence out of the Part IV meaning;
  the catalogue says so and decides nothing.
- **Tranche 3 loses five ungoverned uses of "consent"**: the five in section
  153.1, which the definition of subsection 153.1(2) now reaches.

No term node was added, removed or renumbered (80 fault IDs were: see the last
section, item 1); only the `scope` of term nodes 371 and 450 changed. `Tranche2/Definitions.lean` and
`Tranche3/Definitions.lean` are regenerated and rebuilt with tranche 4. Of
tranche 1, only `data/m3/definitions.json` changes: its whole-Code index gives
the four sites their stated scopes, and three used-but-undefined records
("consent", "evidence", "evidences") repeat them. Its counts, terms and uses,
the other tranche-1 data, the Lean modules and the FAULTS block are unchanged.

| | Before (tranche 3's release) | Now |
|---|---|---|
| Tranche 2: ambiguous uses | 2 | 13 (2 "counsel", 11 "evidence") |
| Tranche 2: self-uses | 28 | 29 |
| Tranche 2: defined-but-unused | 6 | 5 |
| Tranche 2 findings | M3-F035–F158 (124) | M3-F035–F159 (125) |
| Tranche 3: ungoverned uses | 512 | 507 |
| Tranche 3 findings | M3-F159–F234 | M3-F160–F235 |

## Build

The lane allows 12 GiB and throttles at 9 GiB. Lake itself drives, one job
and one thread, the full kernel check of every module, no skip list, no
sysroot of the lane, a watchdog at 10,500 MB (`verification/tranche4-build.log`).
Every module of the Criminal Code layer was compiled from nothing in this
worktree in this lane.

| Module (tranche 4 unless named) | Time |
|---|---|
| `CriminalCode.Bilingual` (tranche 1) | 98 s, 6.3 GB at peak |
| `Tranche2.Bilingual`, `Tranche2.Definitions` (regenerated) | 422 s, 242 s |
| `Tranche3.Parents`, `Tranche3.Definitions` (regenerated) | 436 s, 255 s |
| `Tranche4.Corpus` | 209 s |
| `Tranche4.Parents` | 886 s |
| `Tranche4.Uniqueness` | 130 s |
| `Tranche4.Bilingual` | 229 s |
| `Tranche4.References` | 48 s |
| `Tranche4.Definitions` | 505 s |

`lake build CanadianLaw.CriminalCode`: "Build completed successfully (45
jobs)", exit 0. No run met the watchdog, the throttle or the OOM counter.

**One statement was refuted by the kernel and replaced.** The first compile
of `Tranche4/Definitions.lean` failed at 383 s: `every_use_governed_or_reported`
— every use is governed, external or ungoverned, the statement of tranches 1
to 3 — is false for tranche 4. Three uses are followed by a pointer to a unit
that defines the term nowhere ("a legal duty within the meaning of subsection
(1)", 215(2); "the victim, within the meaning of section 279.04", 231(5.1)(b)
and 236(2)(b)): they resolve to no term node and are neither scope-resolved
nor external. No earlier tranche had one. From tranche 4 on the module
defines `unmatchedPointer`, states the exact list (`unmatched_uses_exact`,
chunked like the other finding certificates) and extends the claim to those
uses, by id since the crossed review (last section, item 2). The claim of
tranches 2 and 3 keeps its form; their `Definitions` modules are regenerated for
the scope rule, not for this. The finding is M3-F305.

**Scaling, for the lanes that build tranches 5 to 11.** `Parents.lean` is
quadratic in the joined catalogue: 177 s at 4,578 nodes, 436 s at 6,851, 886
s at 10,085, because each chunk certificate evaluates the joined list from
its head. The edge and use certificates reach a node by block arithmetic and
do not: `References.lean` took 48 s. At the size of the last tranches
`Parents.lean` alone would take hours. The certificate wants the same block
access (`joined_get`) before tranche 6 is built; it is recorded here, not
made (a change to the statement's proof shape belongs to a tranche that needs
it, and nothing in this tranche is wrong).

## What the layer proves

Every statement is tranche 3's, over the joined catalogue of 10,085 nodes,
plus the unmatched-pointer certificate.

| Theorem | Statement |
|---|---|
| `corpus_sizes` | 1,618 English, 1,616 French, 3,234 tranche-4, 10,085 joined nodes |
| `tranche_four_scope` | every new node lies in Part VIII or VIII.1, or is a Part heading |
| `all_keys_qualified`, `single_act`, `source_records`, `consolidation_statuses_only` | the standing certificates, extended to the joined catalogue |
| `repealed_exact` | the repealed nodes of the joined catalogue, exactly |
| `no_coordinate_collisions` | no two joined nodes share a (language, key) coordinate |
| `every_parent_resolves`, `roots_exact` | every joined node is a root or names its parent in the catalogue; the roots are tranche 1's |
| `bilingual_pair_completeness` | 1,613 pairs; 5 English-only keys, 3 French-only keys |
| `partners_inverse`, `one_language_lists_exact`, `one_language_nodes_unmatched` | the pairing is an involution; the exception lists are exact and genuinely unmatched |
| `tranche_four_sections_complete` | the new section nodes are exactly the census sections of Parts VIII and VIII.1 |
| `internal_edges_checked`, `internal_reference_count` | 2,237 internal edges as `ResolvedReference` values over the joined catalogue |
| `promoted_edges_checked`, `promoted_occurrences_exact` | 354 of the forward edges of tranches 1 to 3 (124, 46, 184), now resolved, keeping their ids |
| `forward_edges_checked`, `forward_edges_unbuilt` | 152 typed forward edges into tranches 5–11 |
| `internal_repealed_targets_exact`, `forward_repealed_targets_exact` | the 6 internal and 4 forward edges into repealed text, exactly |
| `unresolved_sources_checked`, `unresolved_count` | the two unresolved citations, recorded with their reason and never given a witness |
| `term_sites_checked` | all 690 term nodes' sites, against the joined catalogue |
| `uses_checked` | the governing term nodes of all 3,328 use sites, recomputed by the kernel |
| `ungoverned_uses_exact`, `ambiguous_uses_exact`, `conditional_uses_exact`, `self_uses_exact`, `unmatched_uses_exact`, `defined_but_unused_exact` | the tranche-4 finding lists |
| `english_only_sites_exact`, `french_only_sites_exact` | the definition sites with a term node in one language only |

The layer has 4,370 named theorems, 88 of them whole-list statements; the
rest are the chunk certificates they compose.

## Faults

Tranche 4 adds **73 findings, M3-F236–M3-F308**: 33 used-but-undefined
terms (1,142 ungoverned uses), 22 sections whose versions cite different
targets, 6 bilingual structure asymmetries, 2 citations of repealed text,
2 homonyms ("counsel", 10 uses; "guardian", 7: section 214 defines it for
Part VIII and subsection 280(2) again for sections 280 to 283), 1 unresolved
citation (paragraph 286.1(3)(b) cites subsection 212(4)), 1 unmatched-pointer
finding (3 uses), 1 citation-placement table and 5 definition-graph
catalogue entries. The catalogue totals 370 = 62 (M1–M2e) + 308 (M3).

Three things a reader of the list should know:

- The six one-language definition keys of section 214 (M3-F262–F265) are
  the same three repealed definitions in the two versions — aircraft,
  operate, vessel; aéronef, bateau, conduire — which one repeal citation
  (2018, c. 21, s. 13) serves in both. The French definitions name no
  English equivalent, so the source offers no pairing; nothing was paired by
  hand.
- Subsection 273.1(1) has a term node in English only (M3-F308): the French
  parallel ("le consentement consiste, pour l'application des articles 271,
  272 et 273, en …") carries no defined-term markup in the consolidation.
- The unmatched pointers (M3-F305) are reported where the text puts them.
  Section 279.04 states when a person exploits another; it defines no
  "victim". Whether the pointer narrows the Act-wide definition of section 2
  is interpretation and is left to the reader.

## Paper, README, gate

`tools/m3_report.py` writes the tranche-4 macros (`MthreePartFour…`) and,
new, the ambiguous uses per homonym, the internal edges into each earlier
tranche and the promoted edges by source tranche, so the paper carries no
hand-typed M3 number for them. The preprint gains a tranche-4 section; its
abstract and faults paragraphs state tranche 4; its reproducibility section
no longer says that `verification/result.json` holds this head's results.
README and `CONTENTS.md` state the tranche. `tools/verify.py` needed no
change: it iterates over the built tranches' data folders and takes the
FAULTS.md block markers from `tools/m3_faults.py`.

## What was verified, and what was not

Verified on the committed tree:

- **Build.** Every module of `CanadianLaw/CriminalCode/` was compiled from
  nothing in this worktree, in this lane, with the full kernel check:
  "Build completed successfully (45 jobs)", exit 0. (`verification/tranche4-build.log`.)
- **Axiom audit of the Criminal Code layer.** 10,856 named theorems in 30
  modules (609 tranche 1, 3,100 tranche 2, 2,777 tranche 3, 4,370 tranche 4)
  depend only on subsets of `propext`, `Classical.choice` and `Quot.sound`
  (`verification/tranche4-axioms.log`).
- **Forbidden constructs:** 0 in all 98 Lean files (the gate's scan, run
  standalone). Toolchain `v4.35.0`; no packages.
- **Regeneration:** the gate's pre-Lean stage leaves the tree byte-identical,
  under eight hash seeds for the M3 generators and four for the whole stage
  (`verification/tranche4-regeneration-seeds.log`).
- **Paper:** built and inspected (`verification/pdf-review.md`).

Not completed in this lane: **`python3 tools/verify.py`**, the library-wide
gate. Its `lake clean; lake build` rebuilds the unchanged M2 layer, whose
`CanadianLaw.JoinedCorpus` does not fit this lane. The crossed review of PR #9
measured that on this host on 2026-12-20 (more than 9.5 GiB resident plus
4.5 GiB of swap); this lane probed the one module itself instead of spending
an hour rebuilding what it had already built, only to be stopped at the same
place (`verification/tranche4-gate-probe.log`): its imports built in 9 s;
`JoinedCorpus` reached the lane's 9 GiB throttle at 45 s (9,597 MB at peak,
7,821 throttle events), was swapped out at about 80 MB/s, and was killed by
the watchdog at 63 s with 1,510 MB swapped above the baseline. No OOM event;
no olean for it exists. `tools/verify.py` was not modified and `lake clean`
was not run, so the build products behind `verification/tranche4-axioms.log`
stand. The 699 M1–M2e theorems were not audited in this lane.

**Closed after this lane, by a run on bakkie.** The coordinator started the
unmodified gate at `02aa374` over SSH at 02:31 PST on 2026-12-22, outside any
lane and with no memory or task limit. It built all 98 modules from nothing
and found all 11,555 named theorems, the 699 of M1–M2e among them, on standard
axioms only (`verified_utc` 2026-12-22T11:01:14Z). **Its exit status was not
recorded.** Exit 0 is inferred: the gate writes and prints `result.json` only
after every check has passed, and the run's log ends with it, complete.

`verification/result.json`, `axioms.log` and `build.log` are that run's, as it
wrote them; until then they were the tranche-3 gate's (`734fcbd`, 7,185 named
theorems). The committed PDF is the one it built.
`REVIEW-criminal-code-tranche4.md`, "The gate of record", says how the run was
checked; the evidence is `verification/tranche4-gate-bakkie.log`.

## Corrections after the crossed review (F1 to F3)

The crossed review of PR #11 passed the tranche with three non-blocking
findings. They are settled here, after the merge, on the branch
`criminal-code-f1f3-settlement` from `main` at `8f9e3cc`.

1. **F1: a fault ID no longer moves.** The generator numbered the findings in
   order, so M3-F155, a new finding on tranche 2, moved the 80 released IDs
   after it by one: M3-F155–F234 became M3-F156–F235, and each old number now
   names another finding. This record gave the new ranges and did not say that.
   - **The rule.** A finding keeps its ID. A new finding takes the next ID at
     the end of the catalogue, whichever tranche it is about. The ID of a
     withdrawn finding is not used again.
   - **What holds it.** `data/m3/fault-ids.json` registers the ID of every
     finding. `tools/m3_faults.py` takes the IDs from it
     (`tools/m3_fault_ids.py`) and stops if a registered finding is missing.
     No ID changed when the register was introduced: the 308 are those of
     `8f9e3cc`. A later finding on an earlier tranche is printed after the last
     tranche's block and counts in the catalogue total, so the count of each
     tranche's own block stays that of its release.
   - **The map.** `FAULTS.md`, "M3 fault IDs", states the rule and maps every ID
     that has moved: the 80, and 13 of tranche 2's that tranche 3's release had
     moved in the same way.
   - **The stale citations.** `DONE-canadian-law-m3t3.md`, `MILESTONE-27.md` and
     `REVIEW-criminal-code-tranche3.md` now give the present ID beside each one
     that moved. The log `verification/review3-regeneration-seeds.log` is left
     as it was written, and so are the tranche-2 records (`MILESTONE-26.md` and
     `DONE-canadian-law-m3t2.md` cite M3-F154, now M3-F159). The map covers both.
2. **F2: `every_use_governed_or_reported` says something again.** As released,
   its last disjunct was `unmatchedPointer u`. Together with the others that
   covers every use whatever its resolution, so the theorem was true of any list
   of uses. It now ends in `[20, 155, 209].contains u.id`, the list
   `unmatched_uses_exact` states, rendered from the data by the generator: a
   pointer or mention use with another id and no term node makes it false.
   - **The generator's check** was vacuous for the same reason: it compared the
     uses with a list defined as the unresolved ones. It now stops unless the
     unresolved uses are exactly the three that were read against the text
     (`UNMATCHED_POINTERS`: provision, word and pointer). A tranche that meets a
     new one stops until someone has read it.
   - **What changed in Lean:** this one statement and its doc comment, in
     `Tranche4/Definitions.lean`. No theorem was added or removed. The module and
     the four that depend on it were rebuilt with the full kernel check (320 s,
     4.2 GiB at peak). The axiom audit of all 11,555 theorems over that build is
     byte-identical to the gate of record's; this theorem depends on no axiom.
3. **F3: three sentences are corrected.**
   - "The tranche-1 data, modules and FAULTS block are byte-identical", here and
     in the DONE record: `data/m3/definitions.json` changes.
   - "The modules of tranches 2 and 3 are unchanged", in the same two places:
     only their form of the claim is. The modules are regenerated.
   - "Pages 1 and 11–18 carry the changed text", in `verification/pdf-review.md`
     and its JSON record: new text is on pages 1, 11 and 13 to 17. Page 18, which
     the review also counted, holds the end of the bibliography, word for word
     as in the tranche-3 PDF.

**Verdict: PASS for F1 to F3; the library-wide gate is outstanding.** It was not
run on that branch, whose lane cannot hold it (`REVIEW-criminal-code-tranche4.md`,
"Why the gate lane did not run the gate itself"). The coordinator runs it
afterwards, unbounded. Until then `verification/result.json`, `axioms.log`,
`build.log` and the PDF are those of the gate run at `02aa374`. What the lane did
check, and the output of each check, is in `verification/f1f3-settlement.log`.

**The gate has since been run at `9b12883`, in a 12 GiB lane, and exited 1.** A lane
that is not the author's ran the unmodified `tools/verify.py` on bakkie on
2026-12-22, from 07:44 to 08:40 PST. It is throttled at 9 GiB and allows 256 tasks.
Two modules failed, and this branch changes neither:
`CriminalCode.Uniqueness` aborted at the task cap, and the lane's watchdog stopped
`JoinedCorpus`, still growing into swap after 89 s at the throttle.

- **Passed:** every step before the build, and 61 of the 98 modules from nothing,
  `Tranche4/Definitions.lean` among them. The other 35 import one of the two,
  directly or not.
- **Checked besides, not by the gate:** 11,082 of the 11,555 theorems have the
  axioms that the gate of record reported. The other 473 rest on 41 modules
  byte-identical to `02aa374`. The gate's other steps give the committed
  `result.json`, except `verified_utc` and `pdf_sha256`.
- **Remains:** one run to exit 0, its exit status recorded, where one Lean process
  can have about 30 GiB and 512 tasks are allowed.

`verification/f1f3-gate-bakkie.log` holds the evidence, the command for that run, and
a change, tried and not made, that should let a lane of this size hold the gate.
