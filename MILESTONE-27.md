# Milestone 27 — M3 tranche 3: Lean layer, faults catalogue, paper

**Status: the tranche-3 Lean layer builds from its committed source in this
lane with the full kernel check (no `sorry`), the named theorems of the
Criminal Code layer pass the axiom audit, the tranche-3 faults block, the
statistics and the paper section are generated, and the paper is built and
inspected. The library-wide release gate was not run: it does not fit the
lane's memory limit (last section). The tranche ends PARTIAL on that one
point, as tranche 2 did.**

This milestone is the work of the resume lane. The predecessor lane froze at
its 5-hour cap on 2026-12-18 at about 21:07 PST with its state uncommitted;
the coordinator preserved it as the WIP checkpoints `6e0ca70` and `be6f914`
and the checkpoint `59d1b53`. Nothing of it was redone; it was audited, then
continued.

## Scope

Tranche 3 is the tranche plan's third tranche: Part V (sexual offences,
public morals and disorderly conduct), Part VI (invasion of privacy) and
Part VII (disorderly houses, gaming and betting), sections 150 to 213. The
data layer is the predecessor's, verified current (next section). This
milestone adds the Lean layer (`CanadianLaw/CriminalCode/Tranche3/`,
namespace `CanadianLaw.CriminalCode.Tranche3`), completes the FAULTS.md
block, the statistics and the paper section, and records what was and was
not verified.

## The preserved WIP, audited

- **The data layer is complete and current.** `tools/m3_extract.py`,
  `m3_manifest.py`, `m3_references.py` and `m3_definitions.py` regenerate
  `data/m3/` byte-identically from the committed tools.
- **Three generated files were stale.** The predecessor's last tool edits
  (21:02–21:05: adoption clauses in `m3_definitions.py`, "same meanings" in
  `m3_extract.py`) postdate its last generation (20:55). `Tranche2/
  Definitions.lean`, `Tranche3/Definitions.lean` and `FAULTS.md` were
  regenerated here. The stale Lean text stated claims the corrected data do
  not support (for example 1,937 use sites against 1,933, and a French-only
  site at 164.1(10) that the corrected index makes bilingual).
- **Two generated modules could not build as left.** Both are generator
  defects that only a tranche after the second can hit; tranche 2 never
  reached them. They are the two build repairs below.
- **A detached build of the predecessor was still running.** Its
  `lake build CanadianLaw.CriminalCode.Tranche3` (started 2026-12-18 20:55)
  had built `Tranche3.Corpus` and then sat on `Tranche3.Uniqueness` for 4 h
  06 m with 9 min 17 s of CPU: 3.25 GB resident and 8.58 GB swapped on a host
  whose swap was full, 0.06 s of CPU over a 30 s sample, no page faults. Its
  lane was dead (the driver re-parented to init). This lane stopped it at
  01:03–01:04 PST, after keeping its evidence (`.work/predecessor-build-
  evidence.txt`, in the lane, not in the branch). Its outcome: `Corpus` exit
  0 in 129 s; `Uniqueness` never finished; nothing else started. The cause
  is build repair 1.

## Build repairs

- **`codes_nodup` in the uniqueness certificate.** The certificate sorts the
  fingerprints chunk by chunk and merges them pairwise. Its final permutation
  theorem states the list of codes as a balanced tree of appends, while the
  joined list `compactCodes` was written as one left-nested chain, and
  `codes_nodup` matched the two with `simpa only [compactCodes,
  List.append_assoc]`. Each rewrite rotates one element across the chain, so
  the cost grows quadratically with the number of chunks: 191 chunks (tranche
  2) took about 3 GB; 286 chunks (tranche 3) reached 11.8 GB. The
  predecessor's own bisection (prefixes of the tranche-2 module, 20:17) had
  located the line. `tools/lean_render.uniqueness_certificate` now has a
  `balanced` flag: the joined lists are written as the tree the theorem
  already states, and `codes_nodup` is that theorem's term; nothing is
  rewritten. The statements are equal, the proof is shorter, and the default
  keeps the output of M2, tranche 1 and tranche 2 byte-identical (the
  regeneration pass confirms it). Tranche 3's module then built in 98 s.
- **`Parents.lean` used a theorem it did not import.** From tranche 3 on,
  `roots_exact` rewrites with the previous tranche's `roots_exact`
  (`Tranche2.roots_exact`), but the module imported tranche 1's `Parents`
  only, which was right for tranche 2. `render_parents2` now imports the
  previous tranche's `Parents` when it is not tranche 1. Tranche 2's text is
  unchanged.

Nothing was weakened to make the build pass: no statement changed in these
two repairs.

## Build constraints met

The lane allows 4 GiB and throttles at 3 GiB. The build ran through a driver
of this lane (`.work/lbuild3.sh`, not in the branch): Lake itself drives,
through the predecessor's private sysroot, one job and one thread, with
pacing and a watchdog at 3,500 MB of the lane's anonymous memory; no run of
this lane used a kernel-check skip list. `verification/tranche3-build.log`.

| Module | Time |
|---|---|
| `Tranche3.Uniqueness` | 98 s (peak about 3.0 GB) |
| `Tranche3.Parents` | 308 s |
| `Tranche3.Bilingual` | 122 s |
| `Tranche3.Census` | 2.8 s |
| `Tranche3.References` | 32 s |
| `Tranche3.Definitions` | 219 s |
| `Tranche2.Definitions` (regenerated, see below) | 264 s |
| `Tranche2.Parents`, `Tranche2.Uniqueness`, `Tranche2.Bilingual` (for the layer umbrella) | 119 s, 177 s, 317 s |

`lake build CanadianLaw.CriminalCode.Tranche3`: "Build completed successfully
(30 jobs)", exit 0. `lake build CanadianLaw.CriminalCode`: "Build completed
successfully (35 jobs)", exit 0. The tranche-3 modules were then built once
more from nothing in this lane, their build products removed first: Data 8.4 s,
Support, Corpus 82 s, Uniqueness 81 s, Parents 268 s, Bilingual 128 s, Census
2.0 s, References 33 s, Definitions 180 s; "Build completed successfully (30
jobs)", exit 0, peak 2.9 GB, 787 s. Every tranche-3 module was therefore
compiled from its committed source in this lane.

`Tranche2.Uniqueness` is the module the predecessor could not get past a
2,800 MB watchdog: it peaks just above the 3 GiB throttle, where it is
throttled but completes.

## What the layer proves

Every statement is tranche 2's, over the joined catalogue of 6,851 nodes.

| Theorem | Statement |
|---|---|
| `corpus_sizes` | 1,138 English, 1,135 French, 2,273 tranche-3, 6,851 joined nodes |
| `tranche_three_scope` | every new node lies in Part V, VI or VII, or is a Part heading |
| `all_keys_qualified`, `single_act`, `source_records`, `consolidation_statuses_only` | the standing certificates, extended to the joined catalogue |
| `repealed_exact` | the repealed nodes of the joined catalogue, exactly |
| `no_coordinate_collisions` | no two joined nodes share a (language, key) coordinate |
| `every_parent_resolves`, `roots_exact` | every joined node is a root or names its parent in the catalogue; the roots are tranche 1's |
| `bilingual_pair_completeness` | 1,126 pairs; 12 English-only keys, 9 French-only keys |
| `partners_inverse`, `one_language_lists_exact`, `one_language_nodes_unmatched` | the pairing is an involution; the exception lists are exact and genuinely unmatched |
| `tranche_three_sections_complete` | the new section nodes are exactly the census sections of Parts V, VI and VII |
| `internal_edges_checked`, `internal_reference_count` | 1,290 internal edges as `ResolvedReference` values over the joined catalogue |
| `promoted_edges_checked`, `promoted_occurrences_exact` | 26 of tranche 1's forward edges, now resolved, keeping their ids |
| `forward_edges_checked`, `forward_edges_unbuilt` | 500 typed forward edges into tranches 4–10 |
| `internal_repealed_targets_exact`, `forward_repealed_targets_exact` | the 2 internal and 4 forward edges into repealed text, exactly |
| `term_sites_checked` | all 565 term nodes' sites, against the joined catalogue |
| `uses_checked` | the governing term nodes of all 1,933 use sites, recomputed by the kernel |
| `ungoverned_uses_exact`, `ambiguous_uses_exact`, `conditional_uses_exact`, `self_uses_exact`, `defined_but_unused_exact` | the tranche-3 finding lists |
| `english_only_sites_exact`, `french_only_sites_exact` | the definition sites with a term node in one language only |

The layer has 2,777 named theorems, 88 of them whole-list statements; the
rest are the chunk certificates they compose.

## Tranche 2 is corrected by this branch

The predecessor generalized the citation grammar and the definition index for
tranche 3, and the generalizations change tranche 2's data. Two tranche-2
modules are regenerated and rebuilt with tranche 3:

- `Tranche2/References.lean`: 2,038 internal edges (1,050 / 988; it stated
  2,020) and 616 forward edges (308 per language; it stated 600). The grammar
  now reads a parenthetical gloss after a designator ("section 144 (rape)"), a
  citation joined to the next by a bare list connector, which shares the
  instrument or the former version the next one names, and a unit that
  introduces the provisions of one instrument for its sub-units.
- `Tranche2/Definitions.lean`: 134 new term nodes (69 English; it stated 130
  and 65). The index now reads the plural "have the same meanings as", which
  indexes subsection 121.1(1): it adopts four terms from another Act and
  states no scope, so the four carry none (M3-F142, F145, F148, F150, and
  four more defined-but-unused entries).

The tranche-2 findings are therefore M3-F035–M3-F158 (124; it released with
120), now M3-F035–M3-F159, and the paper's tranche-2 section, the README and
`CONTENTS.md` carry the corrected counts from the generated macros. The
tranche-1 modules and data are unchanged.

## Faults

Tranche 3 adds **76 findings, M3-F159–M3-F234** (now M3-F160–M3-F235),
computed from `data/m3/tranche3/`: 42 used-but-undefined terms, 13 sections
whose versions cite different targets, 10 bilingual structure asymmetries, 2
citations of repealed text (section 169 still lists the repealed section 165; the
continued text of subsection 164(6) cites a range spanning repealed
sections), 1 unresolved citation, and 8 definition-graph catalogue entries.
The catalogue totals 296 = 62 (M1–M2e) + 234 (M3).

Two things a reader of the list should know:

- The eight unresolved citations (M3-F159, now M3-F160) are one provision in both
  languages: paragraph 161(1.1)(d) cites subsections 212(1), (2), (2.1) and
  (4), and the consolidation prints section 212 only as its repeal marker.
  They are recorded with that reason and are never given a witness.
- The four definitions of subsection 164(8) ("intimate image", "voyeuristic
  recording" and the two advertisement definitions) are nodes under
  differently named keys in the two versions (`164/8/def/intimate-image`,
  `164/8/def/fr-image-intime`). Each is therefore both an English-only and a
  French-only key and a one-language term site (M3-F178, M3-F234; now M3-F179,
  M3-F235). The French subsection 153.1(2) is a one-language site because the
  index grammar does not read "le consentement consiste … en" as a definition.

The tranche-1 block regenerates byte-identically.

## Paper, README, gate

`tools/m3_report.py` writes one macro set per built tranche (`MthreePartTwo…`,
`MthreePartThree…`), taking the FAULTS.md block markers from
`tools/m3_faults.py` and the joined counts from `tools/m3_tranches.py`. The
preprint gains a tranche-3 section; its summary and faults paragraphs state
tranche 3. README and `CONTENTS.md` state the tranche. `tools/verify.py`
locates every built tranche's block through the generator's own markers (it
would have stopped on a `KeyError` at tranche 3). `tools/layer_audit.py` is
new: the axiom audit of one layer for a lane that cannot hold the library.

## What was verified, and what was not

Verified on the committed tree:

- **Build.** Every module of `CanadianLaw/CriminalCode/Tranche3/` was
  compiled from its committed source in this worktree with the full kernel
  check, from nothing. Of the layer's other modules, all but one were
  compiled from their committed source with the full kernel check in this
  lane or, by its driver's records, by the predecessor lane; the one is
  tranche 1's `Bilingual`, whose build product here is the predecessor's and
  whose kernel check this lane can neither evidence nor reproduce
  (correction 3 below). `verification/tranche3-build.log`.
- **Axiom audit of the Criminal Code layer.** 6,486 named theorems in 23
  modules (609 tranche 1, 3,100 tranche 2, 2,777 tranche 3) depend only on
  subsets of
  `propext`, `Classical.choice` and `Quot.sound`: 2,728 on none, 1,889 on
  `propext`, 649 on `propext` and `Quot.sound`, 1,220 on all three.
  `verification/tranche3-axioms.log`.
- **Forbidden constructs:** 0 in all 88 Lean files (the gate's scan, run
  standalone). Toolchain `v4.35.0`; no packages.
- **Regeneration:** the gate's regeneration pass (36 generator scripts and
  its 5 post-steps) leaves the tree byte-identical.
- **Paper:** 15 pages, built and inspected (`verification/pdf-review.md`).

Not run: **`python3 tools/verify.py`**, the library-wide clean-slate gate.
Its `lake clean; lake build` rebuilds the unchanged M2 layer, which this
worktree has never built and which does not fit the lane (the tranche-2
record, `MILESTONE-26.md`, gives the measurements: `CanadianLaw.JoinedCorpus`
reaches 3.6 GB resident against a 3 GiB throttle, and the 27
`JoinedReferenceData.Chunk` modules are about 4 CPU-hours serially).
`verification/result.json`, `axioms.log`, `build.log` and `clean.log` are
therefore still the tranche-1 gate's, and the paper's reproducibility
section states the gate as a requirement over 7,185 named theorems. Running
the gate where `lake build` may use the machine closes this milestone. The
699 M1–M2e theorems were not re-audited here; they are unchanged and were
audited by the tranche-1 gate.

## Corrections after the crossed review (author, 2026-12-19, 23:45 PST)

The crossed review (`REVIEW-criminal-code-tranche3.md`, verdict PARTIAL on the
one open item) checked this record first-hand and found statements in it that
are stale or wrong. Each is corrected here; none changes a number of the
tranche, a source byte, a Lean module or the PDF.

1. **"`verification/result.json` … still the tranche-1 gate's" was wrong.**
   It is the tranche-2 gate's, byte-identical to `ba2c6d7`'s (verified
   2026-12-17T21:47:43Z, 4,406 named theorems), as are `axioms.log` and
   `build.log`. I repeated the tranche-2 lane's wording, which predates its
   own gate run, without opening the file.
2. **The gate "runs separately on bakkie" was a statement of intent, not of
   fact.** No gate run exists at this head. The review ran the unmodified
   gate in its lane: every non-Lean check passed, and the clean build was
   stopped at modules of earlier layers that a 4 GiB lane cannot hold
   (tranche 1's `Bilingual`, M1's `Correspondence`, M2's `JoinedCorpus`).
3. **The kernel check of the layer's build products was over-stated.** I
   wrote that no module had been built through the predecessor's skip list,
   citing its wrapper log; that log survives only from its last build (20:55).
   The skip list was in use from 06:58 that day until 20:55, and no driver
   log survives for the 20:27–20:43 build that produced tranche 1's
   `Bilingual` and `Tranche2/References` in this worktree. After the review
   this lane built those it can hold from nothing, with the full kernel
   check: `Tranche2.References` (a module this branch changes: 121 s),
   tranche 1's `Parents` (19 s) and `References` (131 s); exit 0, every
   dependent build product byte-identical, the layer audit reproduced
   byte-identically (`verification/tranche3-build.log`, invocation 5). What
   stands for the rest: tranche 1's `Corpus`, `Census` and `Definitions`
   were built at 20:21–20:23 with an empty skip list (`lb-main.log`);
   `Tranche2.Corpus` and `UniquenessSupport` at 06:58–07:00 while the list
   held tranche 1's `Corpus` only (`lb-prereq.log`); tranche 1's `Data`,
   `Support`, `DefinitionGraph` and `Tranche2.Data`, `Tranche2.Support` on
   2026-12-17, before the skip wrapper existed; the review itself built nine
   of tranche 1's ten modules from nothing and audited their 602 theorems.
   **Not evidenced in this worktree, and not reproducible in a 4 GiB lane:
   the kernel check of tranche 1's `Bilingual` (7 theorems).** It is
   unchanged since main and was checked and audited by the tranche-1 and
   tranche-2 gates on bakkie; the gate at this head checks it again. The
   layer audit does not depend on it: `#print axioms` reads proof terms from
   the compiled environment, whatever checked them.
4. **The layer's 6,486 named theorems are in 23 modules with theorems** (a
   commit message of this lane says 24).
5. **The hash seed.** The review found that the text of M3-F159 (now M3-F160)
   depended on Python's per-process hash seed (a set of languages iterated in
   `unresolved_without_units`) and fixed `tools/m3_faults.py` (`d47a8f3`).
   This lane's "byte-identical" regeneration was one of two outcomes, and I
   had not varied the seed. With the fix, this lane regenerated the tree
   under `PYTHONHASHSEED` 0–15 (the M3 generators and the gate's post-steps)
   and 100–103 (the gate's whole pre-Lean stage): byte-identical in all 20
   runs (`verification/tranche3-regeneration-seeds.log`). A static scan of
   the generators for the same pattern finds no other unsorted set iteration
   that reaches an output: the remaining candidates are `sorted(...)` or
   guarded by a one-element assertion (`HOMONYMS[next(iter(quotes))]`).
6. **Four tranche-2 numbers the DONE file omitted:** use sites 3,201 → 3,206,
   ungoverned uses 351 → 356, defined-but-unused 2 → 6, bilingual term-count
   findings 7 → 8.
