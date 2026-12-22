# DONE — canadian-law-m3t3

**M3 tranche 3, Criminal Code (R.S.C. 1985, c. C-46), Parts V, VI and VII
(ss. 150–213): PARTIAL.**
The tranche is complete and verified as far as this lane's limits allow. One
bar item is open: the library-wide clean-slate release gate
(`python3 tools/verify.py`) was not run, because it does not fit the lane's
memory limit (handoff note 1). It is to be run on bakkie; no gate run exists at
this head (the crossed review attempted it in its own lane and could not hold
three modules of earlier layers).

Branch: `criminal-code-tranche3`. Draft PR: https://github.com/derekblair/canadian-law-lean/pull/9.
Not merged.

This is the resume of a lane that froze at its 5-hour cap on 2026-12-18. The
predecessor's state was audited first (`MILESTONE-27.md`): its data layer is
complete and current; three generated files were stale and were regenerated;
two generated modules carried defects only a third tranche can hit, and were
repaired in the generator without changing any statement.

## Bar

| Bar item | Result |
|---|---|
| Scope | Tranche 3: Part V, Part VI and Part VII, sections 150 to 213, the third tranche of `data/m3/tranches.json`. |
| Nodes | 1,138 English + 1,135 French = 2,273 new nodes in 88 section nodes per language (15 of them repealed). Joined catalogue through tranche 3: 6,851 nodes. |
| Bilingual structure | 1,126 pairs; 12 English-only keys and 9 French-only keys (the first French-only keys since tranche 1). |
| Citations | 641 English and 636 French occurrences: 1,290 internal edges (651 / 639), 26 promoted tranche-1 forward edges (13 / 13), 500 forward edges (248 / 252) into tranches 4–10, 128 external (64 / 64), **8 unresolved** (4 / 4). |
| Repealed targets | 3 edges per language from 2 in-force provisions: section 169 → the repealed s. 165 (internal), and the continued text of subsection 164(6) citing ss. 673 to 696 (forward: 681, 690). |
| Definition graph | 565 term nodes joined (120 new: 60 English, of which 59 are defined in tranche 3 and 1 is later-tranche). 1,933 use sites: 1,913 by scope, 3 mention, 17 pointer, 0 external. Findings: 512 ungoverned uses of 42 terms, 3 ambiguous (“public place”), 12 conditional (s. 2.1), 40 self-uses, 8 defined-but-unused, 56 terms defined only for other Parts (468 occurrences), 5 English and 4 French definition sites with no term node of the other language. |
| Lean layer | `CanadianLaw/CriminalCode/Tranche3/`, namespace `CanadianLaw.CriminalCode.Tranche3`, 9 files. Every module compiled from its committed source in this lane with the full kernel check, from nothing: **exit 0, no `sorry`** (`verification/tranche3-build.log`). 2,777 new named theorems; `Audit.lean` and `theorems.json` cover 7,185. |
| sorry / admit / native_decide | 0 / 0 / 0 in all 88 Lean files (the gate's scan, run standalone). |
| Axioms | Criminal Code layer audited: 6,486 named theorems in 23 modules (609 tranche 1, 3,100 tranche 2, 2,777 tranche 3), each a subset of `propext`, `Classical.choice` and `Quot.sound` (`verification/tranche3-axioms.log`). The 699 M1–M2e theorems were not re-audited here: they are unchanged and were audited by the tranche-1 gate. |
| Regeneration | PASS: the gate's regeneration pass (36 generator scripts and its 5 post-steps) leaves the tree byte-identical. |
| Fault catalogue | Tranche 3 adds **76 findings, M3-F159–M3-F234** (now M3-F160–M3-F235); catalogue total 296 = 62 (M1–M2e) + 234 (M3). |
| Paper | 15 pages (tranche 2: 13), built and inspected (`verification/pdf-review.md`). SHA-256 `25d0b43d2121ffc8cada5348b129018e01d500fc2b0eedd6c4a5a0f3382a6f8e`. |
| Clean-slate library build and gate | **Not run.** `verification/result.json`, `build.log`, `axioms.log` and `clean.log` are still the tranche-2 gate's (`ba2c6d7`, verified 2026-12-17T21:47:43Z, 4,406 named theorems). |

The 76 findings: 42 used-but-undefined terms, 13 sections whose versions
cite different targets, 10 bilingual structure asymmetries, 2 citations of
repealed text, 1 unresolved citation and 8 definition-graph catalogue entries.

## What the layer proves

Every statement is tranche 2's, over the joined catalogue: scope, qualified
keys, single Act, source records, consolidation statuses, the exact repealed
list, no coordinate collisions, every parent resolves, pair completeness with
exact one-language lists, the involution of the pairing, the exact census
coverage of the three Parts, the 1,290 internal and 500 forward edges and the
26 promoted edges, the exact repealed-target lists, every term site, the
kernel-recomputed governing set of every use, and the exact finding lists.

## Statements are faithful

- The eight unresolved citations are never given a witness: paragraph
  161(1.1)(d) cites subsections 212(1), (2), (2.1) and (4), and the
  consolidation prints section 212 only as its repeal marker (M3-F159, now
  M3-F160).
- Citations of repealed text are kept with the target status recorded
  (M3-F160, M3-F161; now M3-F161, M3-F162).
- The four definitions of subsection 164(8) are nodes under differently named
  keys in the two versions, so each is both an English-only and a French-only
  key and a one-language term site (M3-F178, M3-F234; now M3-F179,
  M3-F235). Nothing was paired by hand to hide it.

## Tranche 2 is corrected by this branch

The predecessor's generalizations of the citation grammar and of the
definition index change tranche 2's data. Two tranche-2 modules are
regenerated and rebuilt with tranche 3:

- `Tranche2/References.lean`: 2,038 internal edges (it stated 2,020) and 616
  forward edges (it stated 600).
- `Tranche2/Definitions.lean`: 134 new term nodes (it stated 130). Subsection
  121.1(1) adopts four terms from another Act and states no scope; the index
  now reads it, and the four carry none.

Four more tranche-2 numbers move with them: use sites 3,201 → 3,206,
ungoverned uses 351 → 356, defined-but-unused 2 → 6, bilingual term-count
findings 7 → 8.

The tranche-2 findings are therefore M3-F035–M3-F158 (124; it released with
120), now M3-F035–M3-F159. The paper's tranche-2 section, the README and
`CONTENTS.md` carry the corrected counts from the generated macros. The
tranche-1 modules and data are unchanged, and the M2 and tranche-1/2 generated
Lean is byte-identical.

## How the build was made to work

- **The uniqueness certificate outgrew its own composition.** `codes_nodup`
  matched a balanced tree of appends against a 286-chunk left-nested chain
  with `simp [List.append_assoc]`, which is quadratic in the number of
  chunks: about 3 GB at 191 chunks, more than 11 GB at 286. The predecessor's
  detached build sat in it for four hours on a host whose swap was full; this
  lane stopped it (evidence in `MILESTONE-27.md`). From tranche 3 on the
  joined lists of the certificate are written as the tree the theorem states,
  and `codes_nodup` is that theorem's term: 81–98 s.
- **`Tranche3/Parents.lean` reused `Tranche2.roots_exact` without importing
  `Tranche2.Parents`.** The generator now imports the previous tranche's
  `Parents` from tranche 3 on.
- Builds ran one job and one thread through a driver of the lane, with a
  watchdog at 3,500 MB. `Tranche2.Uniqueness` peaks just above the 3 GiB
  throttle and completes there (177 s).

## Handoff notes

1. **The release gate needs a lane that can hold the M2 layer** (the
   tranche-2 record, `MILESTONE-26.md`, has the measurements). Run
   `python3 tools/verify.py` where `lake build` may use the machine; it now
   locates every built tranche's FAULTS.md block through the generator's
   markers and expects 7,185 named theorems. Then commit `verification/` and
   rebuild the PDF from that gate.
2. **A lane that cannot run the gate can audit one layer**:
   `python3 tools/layer_audit.py CanadianLaw.CriminalCode tranche3` writes
   `verification/tranche3-axioms.log` and applies the gate's rule. It claims
   nothing about theorems outside the prefix.
3. **The predecessor's detached build was stopped by this lane** at 01:03 PST
   on 2026-12-19, after 4 h 06 m: it had built `Tranche3.Corpus` (129 s) and
   was stalled in `Tranche3.Uniqueness` with 3.25 GB resident and 8.58 GB
   swapped, on a host whose swap was full. Its lane was dead. The
   coordinator's record asked for its outcome: that is it.
4. **A catalogue candidate for a later pass, not fixed here.** The scope
   grammar takes every internal citation of a definition's text as a stated
   scope. At subsection 153.1(2) the English reads “Subject to subsection
   (3), consent means, for the purposes of this section …”: the scope is
   recorded as subsection 153.1(3), so five of the twenty-two ungoverned uses
   of “consent” in section 153.1 are governed by nothing. The French
   subsection (“le consentement consiste … en”) is not read as a definition
   at all (M3-F234, now M3-F235). A rule that a citation introduced by
   “Subject to”, “Despite” or “Sous réserve de” is not a scope would need both
   languages and a fresh look at tranches 1 and 2, so it is recorded, not made.
5. **This lane was frozen twice** by the cap (02:14–05:55 and 06:11–06:24
   PST) between two commands. Milestones were pushed between freezes, and
   the detached builds ran through them.
6. **Crossed review: PARTIAL on the gate; one defect fixed by the review.**
   The review found that the text of M3-F159 (now M3-F160) depended on
   Python's hash seed (a set iterated in `tools/m3_faults.py`) and fixed it
   (`d47a8f3`). With the fix this lane regenerated the tree under 20 hash
   seeds: byte-identical every time
   (`verification/tranche3-regeneration-seeds.log`). It also showed that the kernel check of the layer's build products was over-stated
   here: the predecessor's olean of tranche 1's `Bilingual` is the one whose
   kernel check no 4 GiB lane can evidence or reproduce; `Tranche2.References`
   and tranche 1's `Parents` and `References` were rebuilt from nothing in
   this lane after the review. `MILESTONE-27.md` carries the corrections.

## Milestones and head

- `e7bcf09`: audit of the preserved WIP; stale modules regenerated; bounded
  uniqueness certificate (WIP).
- `9e72ece`: `Parents` import fixed; report macros for every built tranche.
- `3010ab7`: the tranche-3 layer builds (30 jobs, exit 0); audit list; paper
  text; gate markers.
- `454ce94`: the paper PDF built and inspected; layer audit tool.
- `cd6fadf`: the Criminal Code layer built and audited; `CONTENTS.md`.
- 27 (`d540afb`): the tranche-3 modules rebuilt from nothing in this lane;
  this milestone's record.
- `edfd556`, `d47a8f3`, `18046cc`: the crossed review (checkpoint; the
  hash-seed fix; the verdict, PARTIAL on the gate).
- After the review: this lane's corrections, the seed sweep and the three
  modules rebuilt from nothing (paperwork and evidence only).

Evidence files: `verification/tranche3-build.log`,
`verification/tranche3-axioms.log`, `verification/pdf-review.md` and
`pdf-review.json`.

Branch head when the evidence was sealed:
**`d540afba00bd67f139a5ee703709358ea2a7a62b`**.
This DONE token is committed afterwards as paperwork only. It changes no
formal data, source bytes or PDF; the corrections made after the crossed
review are paperwork and evidence in the same sense. The final chat handoff
reports the resulting branch head.
