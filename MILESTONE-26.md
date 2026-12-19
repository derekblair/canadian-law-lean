# Milestone 26 — M3 tranche 2: Lean layer, faults catalogue, paper

**Status: PASS, merged (PR #8, `c80cbe2`).** The tranche-2 Lean layer builds
from its committed source (no `sorry`), its named theorems pass the axiom
audit, the tranche-2 faults block, the statistics and the paper section are
generated, and the paper is built and inspected. The author lane closed
PARTIAL because the library-wide release gate does not fit its memory limit
(last section, as written then); the gate then ran on bakkie, a crossed review
repaired four defects in the gate's reporting step, and the rerun passed
("Closure" at the end).**

## Scope

Tranche 2 is the tranche plan's second tranche: Part II (offences against
public order), Part II.1 (terrorism), Part III (firearms and other weapons)
and Part IV (administration of justice), sections 46 to 149. The data layer
is milestone 25's, unchanged. This milestone adds the Lean layer
(`CanadianLaw/CriminalCode/Tranche2/`, namespace
`CanadianLaw.CriminalCode.Tranche2`), the FAULTS.md block, the statistics and
the paper section, and runs the gate.

## Predecessor WIP, reviewed and kept

The capped predecessor lane left its generator and the generated tranche-2
modules uncommitted. All of it is kept and repaired:

- **A parse error** in the generated `Corpus.lean` (the `source_records`
  statement had lost its last line).
- **Chunk statements that did not parse as intended.** `sliced` wrote
  `(english.toList.zip englishPartner.take 64)`: the projection bound to the
  partner list. A compound list expression is now parenthesized.
- **Unbounded kernel decisions.** `partners_inverse` and
  `one_language_lists_exact` were single whole-list decisions; the first walks
  the other language's partner list at every element and did not finish. Both
  are now composed from chunk certificates (16 pairs per chunk for the
  lookups). Edge, term-site and use-site certificates take 16-element chunks.
- **A claim that is false for tranche 2.** `english_sites_paired` (every
  English definition site has a French term node) failed in the kernel: three
  tranche-2 English sites have no French term node. The theorem is replaced by
  the exact list, `english_only_sites_exact`, symmetric with
  `french_only_sites_exact`, and the finding is M3-F154. Nothing was weakened
  silently: the build stopped on the false claim, and the catalogue states the
  three sites and what the other version has there.
- **A misnamed split** in the generated `Census.lean` (`enSplit00` for
  `englishSplit00`).

`Corpus.parsecheck.lean`, the predecessor's `sorry`-stubbed parse check at the
repository root, is left untracked and is not part of the branch.

## Build constraints met

Two properties of the lane's sandbox shaped the build and are recorded because
they are true of Lean itself, not of this data:

- **Thread count.** A module of several hundred short theorem proofs elides
  its own thread per proof under async elaboration. The tranche-2 modules are
  generated with `set_option Elab.async false`; the option changes no proof.
- **Memory and time of a catalogue index.** The kernel evaluates `joined[i]`
  by walking the list. Measured here: about 0.5 s and tens of megabytes per
  lookup at depth 4,500, growing across a chunk (a 16-edge chunk: 17 s and
  3.0 GB). `Tranche2/Support.lean` now proves that a list of equal blocks is
  its concatenation element for element, and the generated `Corpus.lean`
  keeps the joined catalogue as blocks of 64 and proves `joined_get`. Edge,
  use-site and forward-source certificates rewrite their indices with
  `joined_get` before the kernel decides: the same chunk takes 3 s and 1.0 GB.

With both, the tranche-2 umbrella builds in about 16 minutes single-threaded
on this machine (Corpus 116 s, Uniqueness 179 s, Parents 109 s, Bilingual
273 s, Census 4 s, References 50 s, Definitions 227 s). The predecessor's
unbounded whole-corpus experiments are not rerun.

## What the layer proves

Every statement is tranche 1's, over the joined catalogue of 4,578 nodes.

| Theorem | Statement |
|---|---|
| `corpus_sizes` | 1,640 English, 1,549 French, 3,189 tranche-2, 4,578 joined nodes |
| `tranche_two_scope` | every new node lies in Part II, II.1, III or IV, or is a Part heading |
| `all_keys_qualified`, `single_act`, `source_records`, `consolidation_statuses_only` | tranche 1's certificates, extended to the joined catalogue |
| `repealed_exact` | the repealed nodes of the joined catalogue, exactly |
| `no_coordinate_collisions` | no two joined nodes share a (language, key) coordinate |
| `every_parent_resolves` | every joined node is a root or names its parent in the catalogue |
| `bilingual_pair_completeness` | 1,549 pairs; 91 English-only keys, no French-only key |
| `partners_inverse`, `one_language_lists_exact` | the pairing is an involution; the exception lists are exact |
| `tranche_two_sections_complete` | the new section nodes are exactly the census sections of the tranche-2 divisions |
| `internal_edges_checked`, `internal_reference_count` | 2,020 internal edges as `ResolvedReference` values over the joined catalogue |
| `promoted_edges_checked`, `promoted_occurrences_exact` | 154 of tranche 1's forward edges, now resolved, keeping their ids |
| `forward_edges_checked`, `forward_edges_unbuilt` | 600 typed forward edges into tranches 4–11 |
| `internal_repealed_targets_exact`, `forward_repealed_targets_exact` | the 2 internal and 40 forward edges into repealed text, exactly |
| `term_sites_checked` | all 441 term nodes' sites, against the joined catalogue |
| `uses_checked` | the governing term nodes of all 3,201 use sites, recomputed by the kernel |
| `ungoverned_uses_exact`, `ambiguous_uses_exact`, `conditional_uses_exact`, `self_uses_exact`, `defined_but_unused_exact` | the tranche-2 finding lists |
| `english_only_sites_exact`, `french_only_sites_exact` | the definition sites with a term node in one language only |

## Faults

`tools/m3_faults.py` renders one FAULTS.md block per built tranche. Tranche 2
adds **120 findings, M3-F035–M3-F154**, all computed from
`data/m3/tranche2/`:

- the one unresolved French citation (83.31(3)(b)(i) cites “alinéa
  83.3(5)b)”, which the French consolidation prints without paragraphs);
- citations of repealed text from seven in-force provisions (21 edges per
  language: section 117.11 still lists the repealed section 97, and six
  provisions cite ranges spanning repealed sections);
- 37 sections whose two versions do not cite the same targets, each
  one-language citation listed with its quotation and citing units;
- 44 places where the versions divide the text differently (91 English-only
  units);
- the definition-graph catalogue: 2 defined-but-unused, 23 used-but-undefined
  terms (351 uses), the “counsel” homonym (2 uses), the s. 2.1 conditional
  definition (43 uses), 28 self-uses, 56 surfaces defined only for other
  Parts, 7 sites naming different numbers of terms, and 4 definition sites
  with a term node in one language only.

The tranche-1 block regenerates byte-identically.

## Paper, README, gate

`tools/m3_report.py` writes 47 tranche-2 macros; the preprint gains a tranche-2
section, and its summary and faults paragraphs are extended. README states the
tranche. `tools/verify.py` records every built tranche's data layer in
`verification/result.json`.

## What was verified, and what was not

Verified on the committed tree:

- **Build of everything this branch adds or changes.** Every module under
  `CanadianLaw/CriminalCode/Tranche2/` was compiled from its committed source
  in this worktree (`LEAN_NUM_THREADS=1 lake build CanadianLaw.CriminalCode.Tranche2`:
  23 jobs, exit 0), and so were the tranche-1 Criminal Code modules.
  `verification/tranche2-build.log`.
- **Axiom audit of the Criminal Code layer.** 3,707 named theorems (609 tranche
  1, 3,098 tranche 2) depend only on subsets of `propext`,
  `Classical.choice` and `Quot.sound`. Tranche 1's distribution is unchanged
  (298 / 42 / 7 / 262). Tranche 2: 1,265 use no axiom, 1,057 `propext`, 392
  `propext` and `Quot.sound`, 384 all three. `verification/tranche2-axioms.log`.
- **Forbidden constructs:** 0 in all 78 Lean files (`sorry`, `admit`,
  `native_decide`, `axiom`, `unsafe`, and the other patterns of the gate).
  Toolchain `v4.35.0`; no packages.
- **Regeneration:** the gate's regeneration pass leaves every generated file
  current. It changed three, which are now committed: `Audit.lean` and
  `theorems.json` (4,406 named theorems) and `m2b-statistics.tex`.
- **Paper:** 13 pages, built and inspected (`verification/pdf-review.md`).

As written when the lane closed (since closed; see the last section).
Not run: **`python3 tools/verify.py`**, the library-wide clean-slate gate. Its
`lake clean; lake build` rebuilds the unchanged M2 layer, which this worktree
has never built. The lane scope allows 4 GiB (`memory.max`) and throttles at
3 GiB (`memory.high`), and two things do not fit:

- `CanadianLaw.JoinedCorpus` reaches 3.6 GB resident. Above the throttle the
  kernel reclaims the process's imported files and it re-faults them
  continuously: stopped after 10 minutes at 61 s of CPU and 10.4 million major
  faults. In the tranche-1 gate it took 149 s.
- The 27 `JoinedReferenceData.Chunk` modules are about 4 CPU-hours serially
  (the tranche-1 gate log sums to 14,662 s over 61 modules, run there on 16
  cores in parallel). Two parallel jobs do not fit beside a 3.5 GB tranche-2
  module.

`verification/result.json`, `axioms.log`, `build.log` and `clean.log` are
therefore still the tranche-1 gate's, and the paper's section 9 states the
gate as a requirement, not as a result. Running the gate where `lake build`
may use the machine (about 19 minutes for tranche 1) closes this milestone.

Two sandbox notes for whoever reruns: `XDG_CACHE_HOME` is redirected, so the
existing Tectonic bundle cache (46 MB) was copied into the sandbox cache
before `tools/build_paper.sh` would build (nothing was downloaded); and
`~/projects/fleet-harness/reports/` is not writable from the lane, so the
coordinator report on the gate's memory needs is in `DONE-canadian-law-m3t2.md`
and in the lane's handoff, not on the desk.

## Closure (2026-12-17)

- Gate on bakkie at `7a866be` (`1589489`): 80 of 80 jobs, 4,406 named theorems
  on standard axioms only, no forbidden construct. `tools/verify.py` then
  stopped with a traceback before `result.json`.
- `REVIEW-criminal-code-tranche2.md` (`80abb68`): crossed review, FAIL on that
  one open item. The cause was four defects in the reporting tail this lane
  added in `d9833a3`; no check was affected. Repaired in `ba1e5bf`.
- Paper section 9 back to the result form, PDF rebuilt and page 12
  re-inspected (`f22a6fd`).
- Gate rerun at `80abb68` (`ba2c6d7`): `verification/result.json` complete,
  PASS. The released PDF renders identically on all 13 pages to the inspected
  one (`verification/pdf-review.md`).
- Merged at `c80cbe2`.
