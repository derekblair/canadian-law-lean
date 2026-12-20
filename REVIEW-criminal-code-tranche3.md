# Crossed review — PR #9: M3 tranche 3 (Criminal Code Parts V, VI and VII)

**Verdict: PARTIAL.** One item remains: the library-wide clean build and axiom audit
(`python3 tools/verify.py`) at this head. It was attempted in this lane and cannot be held
here: three modules of unchanged, earlier layers exceed what a 4 GiB lane can give them, and
one of them gates the whole Criminal Code tranche-2 and tranche-3 layers. Everything else on
the brief's list was verified first-hand and holds. One defect that blocks the gate at the PR
head was found and is fixed by this review (below). No blocking finding is open on the review
head.

Reviewed PR head: `b4adcd7f680f5abafc8ffbfaed16b705296a649a` (draft PR #9, branch
`criminal-code-tranche3`), 2026-12-19; `origin/criminal-code-tranche3` had not moved when the
review began. Reviewer: the crossed-review lane `criminal-code-review3` on nibbles, in its own
worktree. The tranche was authored in the `criminal-code-tranche3` worktree; the reviewer
authored none of it. Not merged; not marked ready for review.

## Review commits (pushed to `criminal-code-tranche3`)

| Commit | Content |
|---|---|
| `edfd556` | This review, opened (checkpoint). |
| `d47a8f3` | `tools/m3_faults.py` made deterministic; `verification/review3-regeneration-seeds.log`. No finding, count or list changes. |
| this commit | `tools/layer_audit.py` takes comma-separated module prefixes (a single prefix selects what it did); `verification/review3-gate-attempt.log`, `review3-tranche1-held-axioms.log`, `review3-m1-held-axioms.log`; this review; one row in `CONTENTS.md`. |

No data, source, generated Lean module or finding is changed by the review.
`FAULTS.md`, `data/`, `sources/`, `CanadianLaw/` and `verification/result.json`,
`axioms.log`, `build.log`, `theorems.json` are as they were at `b4adcd7f`.

## What the gate did in this lane

The lane is capped at 4 GiB (`memory.max`) and throttled at 3 GiB (`memory.high`), and may
use the host's swap. `tools/verify.py` was run unmodified, through a driver of the lane that
changes no check: one job and one thread, the full kernel check of every module, and a
watchdog. The run and every later bounded command are in
`verification/review3-gate-attempt.log` (driver samples every five seconds, and the start and
end of every module compile). Times on bakkie are the tranche-2 gate's (`verification/build.log`).

| Step | Result |
|---|---|
| The unmodified gate, 16:34 PST, at `d47a8f3` | Regeneration, staleness, forbidden-construct scan, toolchain and manifest checks passed. `lake clean`. `lake build`: 19 modules built from nothing in 7 min; **killed by the watchdog at `CanadianLaw.CriminalCode.Bilingual`** (2,030 MB swapped). The gate exited non-zero and wrote nothing else. |
| `CriminalCode.Bilingual` (tranche 1; 87 s on bakkie) | **Not held.** Resident memory stays at the throttle (3,180 MB); in a second attempt, allowed 3 GB of swap, it read **7.7 GB back from swap and wrote 8.9 GB in 88 s** (1.85 million major faults) with no end in sight; stopped by the reviewer. Its active set is larger than the throttle leaves. |
| `CanadianLaw.Correspondence` (M1; 42 s) | **Not held.** Killed at 2,007 MB swapped after 422 s, still growing. |
| `CanadianLaw.JoinedCorpus` (M2; 160 s) | **Not held.** Killed after 127 s with 2,001 MB read back from swap (3.7 GB written). |
| Everything after `lake clean` (19:32 PST) | **30 modules built from nothing, exit 0:** 20 M1 modules, 9 of tranche 1's 10, `ScheduledData`. `CriminalCode.Corpus` is at the edge (72 s, 5.9 GB read back from swap); `CriminalCode.References` (156 s) and `CriminalCode.Definitions` (186 s) fit without swap. |
| Layer audits (`tools/layer_audit.py`, the gate's rule) | **602 tranche-1 theorems** (7 modules) and **221 M1 theorems** (11 modules): standard axioms only. `verification/review3-tranche1-held-axioms.log`, `review3-m1-held-axioms.log`. |
| The gate's control flow, dry run | With the Lean and paper commands stubbed and an audit text assembled from the two real audit logs (which together cover exactly the 7,185 names of this head), the gate's own `main()` runs to exit 0 and computes the values listed under “To close”. The reporting tail has no tranche-3 defect. |

Why the rest could not be built here: tranche 2's `Bilingual` imports tranche 1's, so
`CriminalCode.Bilingual` gates the ten tranche-2 modules, the ten tranche-3 modules, the
`CriminalCode` umbrella, `Audit` and `CanadianLaw`; `JoinedCorpus` gates the 27
`JoinedReferenceData.Chunk` modules and the other M2 modules; `Correspondence` gates `Audit`
and `CanadianLaw`. So **823 of the 7,185 named theorems were audited here from a build of
their own modules; 6,362 were not** (tranche 2: 3,100; tranche 3: 2,777; M2: 473;
`CriminalCode.Bilingual`: 7; `Correspondence`: 5).

What stands for those 6,362, and what does not:

- **M1–M2e, 699 theorems.** The M1 and M2 Lean sources, the toolchain and the lake files are
  byte-identical to `ba2c6d7`, the head of the tranche-2 gate (bakkie, 2026-12-17, PASS); its
  committed `verification/axioms.log` audits all 699 names with standard axioms only. Not rerun.
- **Tranches 1–3, 6,486 theorems.** The author lane's `verification/tranche3-axioms.log`
  parses, with the gate's expressions, to exactly the 6,486 Criminal Code names of this head,
  standard axioms only (609 / 3,100 / 2,777 by tranche). It was produced from the build
  products of the author's worktree, which this review could not reproduce. For tranche 1's
  modules those products were not made by the resume lane: their `.olean` files are dated
  2026-12-18 20:21–20:42 (the predecessor lane), whose driver was adding tranche-1 modules to
  a kernel-check skip list that day (`.work/lb-test.log`, `lb-prereq.log`:
  `CanadianLaw.CriminalCode.Corpus`). Whether they were kernel-checked is not evidenced either
  way. This review now builds nine of tranche 1's ten modules from nothing with the full
  kernel check and audits their 602 theorems; the unevidenced remainder is `Bilingual` (7).

## Bar items, checked first-hand

| Item | Claim | How checked | Result |
|---|---|---|---|
| Worktree | clean at `b4adcd7f` | `git status`, `git rev-parse` against `origin/criminal-code-tranche3` after a fetch | clean; head not moved |
| Nodes | 1,138 English + 1,135 French; joined 6,851 | counted `data/m3/tranche3/nodes.json`; no duplicate (language, key) over the join of the three catalogues | holds |
| Hashes, parents, scope | node `sha256` is the digest of its text; every parent resolves; ss. 150–213 | recomputed for all 6,851 joined nodes; parent lookup; section numbers and Parts of every tranche-3 node | 0 mismatches; Parts V, VI, VII only |
| Lean data | `Tranche3/Data.lean` is the catalogue | an independent parser (written for this review, not importing `tools/`) compared all 2,273 `Provision` literals with `nodes.json` on the 14 fields, in order | 0 mismatches |
| Citations | 641 / 636 occurrences: 1,290 internal (651 / 639), 26 promoted (13 / 13), 500 forward (248 / 252), 128 external, 8 unresolved | every edge's quotation found at its offsets in the source node; source and target indices; target status; forward targets in tranches 4–10; promoted ids among tranche 1's forward ids | holds |
| Repealed targets, unresolved | 3 edges per language from 2 provisions; 161(1.1)(d) → 212(1), (2), (2.1), (4) | listed from `references.json` | 169 → 165 (internal) and 164(6) continued → 681, 690 (forward), per language; the eight unresolved with their reason; no witness given |
| Bilingual structure | 1,126 pairs; 12 English-only, 9 French-only | keys present in both languages over the join | holds; the 12 and the 9 listed |
| Definition graph | 565 term nodes (120 new: 60 English); 1,933 uses (1,913 scope, 3 mention, 17 pointer); 512 ungoverned of 42 terms; 3 ambiguous; 12 conditional; 40 self-uses; 8 defined-but-unused; 56 surfaces / 468 occurrences elsewhere | `data/m3/tranche3/definitions.json` | holds |
| Faults | M3-F159–F234 (76); catalogue 296 | headings of `FAULTS.md`: M3 1–234 contiguous; tranche-2 block 35–158 (124); tranche-3 block 159–234 (76) | holds |
| Tranche 2 corrected | 2,038 / 616; 134 (445) term nodes; M3-F035–F158 | `Tranche2/References.lean`, `Tranche2/Definitions.lean` and `data/m3/tranche2/` at `c80cbe2` against this head | holds: internal 2,020 → 2,038, forward 600 → 616, term nodes 130 → 134; also (not named in the DONE file) use sites 3,201 → 3,206, ungoverned uses 351 → 356, defined-but-unused 2 → 6 |
| Forbidden constructs | 0 in 88 Lean files | the gate's scan (in the gate run) and a survey of every declaration keyword and attribute | 7,186 `theorem` keywords = 7,185 public (equal to `theorems.json`, names and lines) + 1 private (M2); no `axiom`, `opaque`, `unsafe`, `partial`, `instance`, `native_decide`, `sorryAx`; no attribute at all; `set_option` only `maxRecDepth`, `maxHeartbeats`, `Elab.async` |
| Regeneration | byte-identical | the gate's own pre-Lean stage under `PYTHONHASHSEED` 0–3 | **failed at `b4adcd7f` on seeds 1 and 2** (see below); passes on all four with `d47a8f3` |
| s.153.1(2) scope grammar | recorded, not fixed | `scope_roots` still takes every internal citation of a definition's lead as its scope; no “Subject to / Despite / Sous réserve” rule in `tools/`; DONE handoff note 4; M3-F194 (“consent” defined at `153.1/2`, scope `153.1/3`, 22 ungoverned occurrences, five of them in s. 153.1); M3-F234 (the French site) | recorded |
| Paper | 15 pages; claims match the counts | `pdfinfo`, `sha256sum`; every tranche-3 and tranche-2 macro of `paper/m3-statistics.tex` against the data | holds; SHA-256 `25d0b43d…2a6f8e` |
| `tools/layer_audit.py` | sound | read: selects by module from `theorems.json`, imports only those modules, parses with the gate's expressions, fails unless the set of reported names equals the expected set and every axiom set is within the gate's three | sound for what it claims; it audits the compiled modules it finds, so its evidence is a build's evidence (here: from nothing, this lane) |
| README, `CONTENTS.md`, PR body | the tranche's numbers | compared with the data | match |

Not checked first-hand: the nodes' text against the pinned XML (their hashes and their Lean
form were checked, not their extraction); the tranche-2 and tranche-3 Lean statements line by
line for vacuity; the tranche-2 and tranche-3 axioms (the author's log was parsed, not
reproduced); the 27 M2 chunk modules (never built here).

## Defect found and fixed: the gate's regeneration depended on Python's hash seed

At `b4adcd7f`, the gate's first run in this lane stopped before any Lean ran:
`Generated files were stale: FAULTS.md`. `unresolved_without_units` in `tools/m3_faults.py`
iterated a **set** of languages and quoted the last census row the loop visited, so the text
of M3-F159 (section 212's repeal marker) was the French marker under hash seeds 0 and 3 — the
committed bytes — and the English marker under seeds 1 and 2. Each generator is a fresh
process with a fresh seed, so the author lane's “byte-identical” was one of two outcomes, and
the gate fails its own staleness check on about half of fresh runs. Evidence under seeds 0–3
before and after: `verification/review3-regeneration-seeds.log`. The fix iterates the
languages in sorted order and chooses the quoted marker explicitly; `FAULTS.md` is reproduced
under seeds 0–5 and is unchanged.

## Stale or inaccurate statements (none blocks the branch; all close with the gate or by a word)

1. **“`verification/result.json` … still the tranche-1 gate's”** (DONE file, PR body, and the
   brief). It is the **tranche-2** gate's: `verified_utc` 2026-12-17T21:47:43Z, 4,406 named
   theorems, `m3_tranches.tranche2` present; byte-identical to `ba2c6d7`'s, as are
   `axioms.log` and `build.log`.
2. **“It runs separately on bakkie”** (DONE file). No gate run exists at this head.
3. **“The whole Criminal Code layer builds in the lane”** (PR body) and “so was every other
   module of the Criminal Code layer (none through a skip list)” (`MILESTONE-27.md`). True of
   the modules the resume lane compiled. Tranche 1's modules were already built in that
   worktree by the predecessor (see above), and from nothing a 4 GiB lane does not hold
   `CriminalCode.Bilingual`. The milestone file is left as the record it is.
4. **Paper, reproducibility section:** “audits all 7,185 … Exact results and logs are in
   `verification/result.json`” — that file audits 4,406. True again when the gate runs.
5. **DONE file omits four moved tranche-2 numbers** (use sites, ungoverned uses,
   defined-but-unused, and the bilingual term-count findings 7 → 8) that its regenerated
   modules and the paper's macros carry.

## To close the open item

1. Where `lake build` may use the machine and its memory (the bakkie gate worktree: about 21
   minutes for tranche 2): fast-forward to this review head, run `python3 tools/verify.py`,
   and expect exit 0.
2. `verification/result.json` must show, from the dry run of the gate's own tail at this tree:
   `named_theorems` 7,185; `fault_catalogue_entries` 296; `m3_tranche1.fault_catalogue_entries`
   34; `m3_tranches.tranche2`: nodes 1,640 / 1,549, `joined_nodes` 4,578, internal edges
   1,050 / 988, forward 308 / 308, `uses` 3,206, entries 124; `m3_tranches.tranche3`: nodes
   1,138 / 1,135, `joined_nodes` 6,851, internal 651 / 639, forward 248 / 252, `uses` 1,933,
   entries 76; and `pdf_sha256` equal to the digest of the gate-built PDF.
3. Commit `verification/` as the gate wrote it and the gate-built PDF, and refresh
   `verification/pdf-review.md` and `.json` for it.
4. Until then the PR stays draft, “not to be merged”.
