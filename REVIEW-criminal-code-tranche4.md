# Crossed review — PR #11: M3 tranche 4 (Criminal Code Parts VIII and VIII.1)

**Verdict: PASS.** The review left one item open: the library-wide clean build and axiom audit
(`python3 tools/verify.py`) at this head. A run of the unmodified gate at `02aa374` on bakkie, on
2026-12-22 from 02:31 to 03:01 PST, closes it. It built all 98 modules from nothing, found all
11,555 named theorems on standard axioms only, and reported every value the review expected.

The verdict rests on that run, so two facts about it come first:

- **Its exit status was not recorded.** Exit 0 is inferred from its output, not observed.
- **It did not run in a lane.** The coordinator started it over SSH, with no memory or task
  bound. It was accepted as the gate of record later that day, on the checks below.

No blocking finding is open. F1 to F3 stand below as written. They were settled after the merge,
on `criminal-code-f1f3-settlement`; the note under each says how.

## The gate of record

The run, in the worktree `criminal-code-gate` on bakkie (times PST):

| | |
|---|---|
| Head | `02aa374d0b0ad5459371f3640fc85ca5eefafe70`, checked out at 02:31:10. It adds only the review's own files to `7bef855`, the head reviewed below; no input of the gate differs. |
| Command | `nohup python3 tools/verify.py > /tmp/cc-t4-gate.log 2>&1 &` at 02:31:18, with `~/.elan/bin` on `PATH`. No option, no skip list, no edited check; Lake's default parallelism. |
| End | `verification/result.json` written at 03:01:14 (`verified_utc` 2026-12-22T11:01:14Z), then printed to the log. |
| Exit status | **Not recorded.** Every failed step of the gate raises `SystemExit` before `result.json` is written. Writing it and printing it are the last two statements of `main()`, and the log ends with that JSON, complete. |

It was checked by the gate lane (dispatcher task `58766999c40a497fb0f544dac41928b5`, Claude
Opus 5.6), which did not start it. The evidence is `verification/tranche4-gate-bakkie.log`.

| Check | Result |
|---|---|
| Values | Every value under “What the gate will report” below. No key of `result.json` differs from the tranche-3 gate's except those listed there. |
| Build | All 98 modules built in the run, “Build completed successfully (100 jobs)”; no error, warning or `sorry` in `build.log`. Lake reports the build products up to date with the sources at `02aa374`. |
| Axioms | The 11,555 theorems audited are exactly those of `theorems.json`, all within `propext`, `Classical.choice` and `Quot.sound`. Name by name they agree with the tranche-3 gate (7,185), with this review's own audit (11,082) and with the author's (10,856). The lane ran the audit again on the run's build products: exit 0, byte-identical to `axioms.log`. |
| Forbidden constructs | 0 in 98 Lean files, by the gate's patterns. The word `sorry` occurs in none of them. |
| Regeneration | The only tracked files the run left changed were the six it writes as output. |
| PDF | `25476368…`. It differs from the inspected `2fea70a7…` only in the creation date and the file ID derived from it. The text and all 18 page renders are identical, so the page inspection stands (`verification/pdf-review.md`). |

The gate lane did not repeat the clean build.

### Why the gate lane did not run the gate itself

Its brief asked for the run inside a lane capped at 12 GiB, on the understanding that the
tranche-3 gate had passed on bakkie that way. It had not: that run was started like this one,
over SSH and unbounded. The lane is throttled at 9 GiB and capped at 256 tasks, about 84 of them
taken before any build. Three modules, compiled one at a time in it, do not fit:

| Module | In the lane | In the run of record |
|---|---|---|
| `CriminalCode.Uniqueness` | Aborts at the task cap, with Lean at 166 threads. | 26 s |
| `JoinedUniqueness` | Aborts at the task cap, with Lean at 163 threads. Cut to its first 40 to 144 kernel proofs it takes 40 to 125 threads, which extrapolates to about 280 for all 330. | 63 s |
| `JoinedCorpus` | Levels off at about 25,500 MiB, 16,400 of it swapped out. Stopped unfinished after 3,950 s. | 147 s |

A lane that is to run this gate needs room for about 365 tasks by that estimate (a cap of 512
would do) and, even at one job, a memory throttle above 25,500 MiB, the size `JoinedCorpus` had
reached without finishing. It also needs `TECTONIC_CACHE_DIR` set to the existing Tectonic cache:
a lane redirects `XDG_CACHE_HOME`, and the paper step, the gate's last, then finds no cached
format and fails.

## The review as it stood at `02aa374`

From here on this is the crossed review as written before the gate of record. Only its verdict
line and its closing token are edited, to say which moment they belong to. Where it says that no
gate result exists for this head, that was true then. “What remains”, items 1 to 3, is closed by
the run above.

**Verdict at that point: PARTIAL.** One item remains: the library-wide clean build and axiom audit
(`python3 tools/verify.py`) at this head, from nothing to exit 0. The gate was run unmodified
in this 12 GiB lane on 2026-12-22. Regeneration, the staleness check, the forbidden-construct
scan and the toolchain and manifest checks passed, and `lake clean` ran. The build then met two
limits of the lane, neither of them a defect of the branch:

- `CanadianLaw.CriminalCode.Uniqueness` (tranche 1, unchanged since `main`) aborted when the
  lane's 256-task cap was reached. Lean's asynchronous elaboration asks for about 170 threads
  for it, and the lane's resident processes hold about 80 tasks.
- `CanadianLaw.JoinedCorpus` (M2, unchanged since `main`) was stopped by the watchdog. It was
  held at the 9 GiB throttle with 2 GiB swapped out and still growing. This is the fourth
  measurement of that module on this host to show it does not fit.

No gate result exists for this head: `verification/result.json` is still the tranche-3
gate's. Everything else on the brief's list was verified first-hand and holds:

- The 63 modules outside the dependency cone of `JoinedCorpus`, the whole Criminal Code layer
  among them, were built from nothing in this lane with the full kernel check.
- Their **11,082 named theorems** were audited by the gate's own rule: standard axioms only.
  Name by name, the result agrees with the author's audit and with the tranche-3 gate's.
- The other **473** lie in six modules whose entire import closure is byte-identical to
  `734fcbd`, the tranche-3 gate's head, where the gate passed on bakkie.
- The gate's own `main()`, run with its Lean and paper steps replaced by these results,
  computes the values under "What the gate will report", and they match the DONE record.

No blocking finding is open. There are three non-blocking findings (F1–F3).

Reviewed PR head: `7bef8554f8f3cf6428a93ff5bd72bbd32fd78884` (draft PR #11, branch
`criminal-code-tranche4`). `origin/criminal-code-tranche4` had not moved when the review began
on 2026-12-22, nor at 02:06 PST, when it was fetched again just before this commit. Reviewer:
the crossed-review lane `criminal-code-review4` on nibbles (dispatcher task
`9c3dc3be9abd46b88f0dbe4a86757849`, Claude Opus 5.5), in its own worktree. The tranche was
authored in the `criminal-code-tranche4` worktree; the reviewer authored none of it. Not
merged; the PR stays draft.

An earlier reviewer lane (`e0dbf0b6`, GLM) stopped on its provider's usage cap before any
verdict. It had launched the unmodified gate at this head on 2026-12-20 at 21:30, and its
watchdog stopped `JoinedCorpus` at 9,586 MB resident plus 6,001 MB swapped. This review
restored its partial `verification/build.log` from the head before running the gate. Its
records are reproduced in section J of `review4-gate-run.log`; its run is cited below as one
measurement and is otherwise not relied on.

## Review commit (pushed to `criminal-code-tranche4`)

| Commit | Content |
|---|---|
| this commit | `verification/review4-gate-run.log`: every bounded command of this review, with the watchdog's samples, and the helper scripts verbatim. `verification/review4-12gib-held-axioms.log`: 11,082 named theorems in 42 modules, built from nothing in this lane. This review. One row in `CONTENTS.md`. |

No data, source, tool, generated Lean module, finding or PDF is changed by the review. `FAULTS.md`,
`data/`, `sources/`, `tools/`, `CanadianLaw/`, `paper/` and `verification/result.json`,
`axioms.log`, `build.log`, `clean.log`, `theorems.json`, `pdfinfo.log` and `paper-build.log`
are as they were at `7bef855`. The stopped gate run rewrote `clean.log`, identically (empty),
and `build.log`. Its `build.log` is preserved verbatim in `review4-gate-run.log`; the file
itself is restored from the head and not committed, as in the tranche-3 review.

## What the gate did in this lane

The lane is the systemd scope `fh-lane-9c3dc3be9abd46b88f0dbe4a86757849`:

- **Memory:** capped at 12 GiB (`memory.max`), throttled at 9 GiB (`memory.high`), swap not
  capped. `memory.oom.group` is 1, so an OOM kill takes the whole lane.
- **Tasks:** 256 (`pids.max`). Threads count against it.
- **Host:** nibbles, 32 GB of RAM and 16 GiB of swap, shared with other lanes; 8,312 MiB of
  swap was free when the gate began.

`tools/verify.py` was run unmodified through a driver of the lane that changes no check:
`LEAN_NUM_THREADS=1` (Lake 5.0.0 has no jobs option, so one module at a time), the full kernel
check, no skip list, `PYTHONHASHSEED` unset. The driver ran a watchdog that kills one `lean`
process, never the lane, when its swap grows while the throttle fires. Its memory figures are
in MiB (the kernel's kB divided by 1,024), labelled MB as in its log.

| Step | Result |
|---|---|
| The unmodified gate, 00:29:43 PST, at `7bef855` | Regeneration of every generated file (M1, M2, M2b, M2c, M2e and the six M3 generators): **no stale file**. Forbidden-construct scan: **0**. Toolchain `v4.35.0`; no external package. `lake clean`. |
| `lake build` | **23 modules built from nothing**: among them `CriminalCode.Corpus` (4,188 MB at peak), `CriminalCode.Parents`, `CriminalCode.Census` and `CriminalCode.Bilingual` (113 s, 5,914 MB). |
| `CriminalCode.Uniqueness` (tranche 1; [17/100]) | **Aborted after 4.4 s, exit 134:** “failed to create thread: Resource temporarily unavailable”. The lane's task count reached `pids.max` (256). |
| `JoinedCorpus` (M2; [23/100]) | **Killed by the watchdog at 103 s:** 9,062 MB resident at the throttle (the lane at 9,215 MiB), 2,056 MB swapped out and rising about 85 MB/s, 8,546 throttle events, 45,098 major faults. |
| Stopped by the reviewer, 00:38:55 | Lake was still building independent modules; neither failure can pass in this lane. Exit −15 after 552 s. No `axioms.log`, `result.json` or PDF was written. |

**The task cap.** Standalone probes reproduce the abort exactly:

- `lake env lean CanadianLaw/CriminalCode/Uniqueness.lean` peaks at **172 `lean` threads** with
  `LEAN_NUM_THREADS=1`, and at 171 with the default.
- In both runs the lane reaches 256 tasks and Lean aborts after about 4.4 s.
- With `-DElab.async=false` (synchronous elaboration) it peaks at **9 threads** and exits 0 in
  24 s.

The lane's resident processes hold about 80 tasks before any build begins:

| Process | Tasks |
|---|---|
| Agent harness | 31 |
| Three MCP servers | 46 |
| The dispatcher wrapper and shells | the rest |

That leaves about 175 tasks for Lake and Lean together, and Lean alone asks for 172 threads for
this module.

The module itself is unchanged since `main`, and it has built:

- on bakkie by the tranche-3 gate;
- in the author's lane;
- at this head on this host, by the same unmodified gate in the earlier GLM lane (14 s,
  [17/100]; section J of `review4-gate-run.log`);
- and here, by the supplementary build below (16 s, synchronous elaboration).

The abort is a property of this lane, its resident tasks under `pids.max` 256, not of the
branch.

**The memory limit.** `JoinedCorpus` needs more than this lane can give, at any head since M2.
It is byte-identical to `main` and to `734fcbd`, and it takes 149–160 s on bakkie. Four
measurements on this host, each in a 12 GiB lane throttled at 9 GiB:

| Run | At | Stopped with |
|---|---|---|
| Tranche-3 review | `18046cc` | 9.5 GiB resident + 4.5 GiB swapped, no plateau |
| Author's probe (`verification/tranche4-gate-probe.log`) | `36949d4` | throttle at 45 s; 1,510 MB swapped at 63 s |
| Earlier reviewer lane `e0dbf0b6` | `7bef855` | 9,586 MB resident + 6,001 MB swapped, 1.65 million major faults |
| This review | `7bef855` | 9,062 MB resident + 2,056 MB swapped, rising |

The module's footprint exceeds 15.5 GB. On this host it can be held only by a lane whose cap and
throttle are well above that.

## What was established instead

| Check | Result |
|---|---|
| Supplementary build (not the gate), 00:42:53–01:57:07 PST | **63 modules built from nothing, exit 0, 4,449 s; none failed, none killed.** These are every module outside the cone of `JoinedCorpus`: the 41 of the Criminal Code layer, umbrellas included, and 22 earlier ones (`Provision`, the three constitutional texts, `Corpus`, `Reference` and its eight data chunks, `References`, `Charter`, `Correspondence`, `Semantics`, `SemanticBridge`, `UniquenessSupport`, `Uniqueness`, `ScheduledData`). Each was compiled by the toolchain's own `lean` (`v4.35.0`), one at a time, in import order, after every module it imports had been compiled by the same run, with `LEAN_NUM_THREADS=1`, the full kernel check and no skip list. The one option the gate does not pass is `-DElab.async=false`. It changes when a proof is elaborated, not what the kernel checks: every declaration still enters the environment through the kernel. The module names are Lake's (`lean` derives them from the path, checked). Every library `.olean` the audit below imports was written by this run, and none exists for a module of the cone. Peak: 6,484 MB for one compile (`Correspondence`; then `Tranche2.Uniqueness` 6,440 MB, `CriminalCode.Bilingual` 5,894 MB), 6,466 MiB for the lane; the throttle never fired. Slowest: `Tranche4.Parents` 769 s, `Tranche4.Definitions` 439 s. |
| Axiom audit of what was built (`tools/layer_audit.py`, unmodified: the gate's rule) | **11,082 named theorems in 42 modules: subsets of `propext`, `Classical.choice` and `Quot.sound` only** (`verification/review4-12gib-held-axioms.log`). These are every named theorem of `theorems.json` outside the cone of `JoinedCorpus`. Name by name, the axiom lists are identical to the author's audit (`verification/tranche4-axioms.log`) for all 10,856 of the Criminal Code layer, and to the tranche-3 gate's `axioms.log` for the 6,712 names it shares; every name is in one of the two. The Criminal Code layer's distribution is therefore exactly the author's: 4,684 on none, 3,066 on `propext`, 1,042 on `propext` and `Quot.sound`, 2,064 on all three. |
| The 473 theorems behind `JoinedCorpus` | In six modules: `JoinedCorpus`, `JoinedReferences`, `JoinedUniqueness`, `ScheduleInventory`, `ScheduledParents`, `ScheduledSemantics`. **Their entire import closure, 41 modules, is byte-identical to `734fcbd`** (same toolchain). There the gate passed on bakkie at 2026-12-20T13:19:12Z: a clean build with exit code 0, and all 7,185 named theorems on standard axioms. That gate's `axioms.log` reports every one of the 473. The theorem entries of `theorems.json` for these modules are the same at both heads. |
| The gate's control flow, dry run | `tools/verify.py` was imported unmodified, its output directory redirected to a gitignored directory inside the worktree. Its `run` helper was replaced: `lean --version` and `pdfinfo` ran for real; the generators, `lake clean`, `lake build` and `build_paper.sh` were no-ops (the unmodified gate had run the generators at this head and found the tree unchanged); the Lean audit returned the 11,082 entries above and, for the 473, the tranche-3 gate's own entries. The gate's own `main()` **runs to the end, exit 0.** The forbidden-construct scan, the toolchain and manifest checks, the audit's completeness (11,555 names, exactly `theorems.json`) and its allowed axioms all pass, and it computes the values below. Two earlier attempts stopped in the harness before any check: the gate hashes its generated files by their path relative to the worktree, and the output directory had been given outside it, then as a relative path. |
| The paper | A cached Tectonic rebuild of this head's `paper/`, by the command `tools/build_paper.sh` runs (`--only-cached --keep-logs`) with the Tectonic 0.17.0 it finds on this host, exits 0: 18 pages, 99,331 bytes. **It differs from the committed `paper/preprint.pdf` only in 7 bytes of `/CreationDate`** (`D:20261220193014` → `D:20261222084341`) **and the file `/ID` derived from it**. Every other stream, decompressed, and every byte outside the streams is identical; `pdftotext` output is identical (882 lines). The committed PDF is therefore the build of the committed sources: 18 pages, SHA-256 `2fea70a7c03ad426a5a956a50153ed673c9b55e6bec903613b06dd50f6add875`, as `verification/pdfinfo.log` records. Its 18 page renders at 110 DPI (`pdftoppm`) are byte-identical to the `page_png_sha256` the author recorded in `verification/pdf-review.json`, so it is the PDF that was inspected page by page. |

### What the gate will report (dry run at this head; not a gate result)

The dry run's `result.json` (output in section G of `review4-gate-run.log`; the file itself is
not committed) differs from the tranche-3 gate's in exactly these keys:

| Key | Tranche-3 gate (`734fcbd`) | Dry run at `7bef855` | DONE record |
|---|---|---|---|
| `named_theorems` | 7,185 | **11,555** | 11,555 |
| `fault_catalogue_entries` | 296 | **370** | 370 |
| `m3_tranches.tranche4` | (none) | nodes **1,618 / 1,616**; `joined_nodes` **10,085**. References: occurrences 699 / 681, internal **1,129 / 1,108**, forward **76 / 76**, external 1 / 1, unresolved **1 / 1**, repealed targets 5 / 5, promoted 175 / 179. Definition graph: **3,328** uses (scope 3,316, pointer 12), term nodes 62 + 1 / 61 + 1, elsewhere 574. Findings: ungoverned 1,142, ambiguous 17, self 6, defined-but-unused 2, used-but-undefined 31, unmatched pointers 3, conditional 0. Fault entries **73** | the same |
| `m3_tranches.tranche2` | ambiguous 2, self 28, defined-but-unused 6; fault entries 124 | ambiguous 13, self 29, defined-but-unused 5; fault entries 125 | the before/after table of `MILESTONE-28.md` |
| `m3_tranches.tranche3` | ungoverned 512 | ungoverned 507 | the same table |
| `pdf_sha256` | `8132630e…` | `2fea70a7…`, of the committed PDF (the paper step was a no-op) | `2fea70a7…` |
| `verified_utc` | 2026-12-20T13:19:12Z | the dry run's own time | |

Every other key is unchanged, `m3_tranche1` and the M1 and M2 values included. In
`axiom_dependencies` each of the tranche-3 gate's 7,185 theorems keeps its axiom list. The
dry run ran `lean --version` for real: 4.35.0, commit `eb6cafb7…`, as before.

Four keys are literals that the gate writes once its steps have passed:

- `axiom_audit` "PASS" is backed by the dry run's checks of the assembled audit text.
- `forbidden_proof_count` 0 is backed by the scan, which ran for real in the gate run and in
  the dry run.
- `reproducibility` "PASS" is backed by the regeneration check of the real gate run at this
  head.
- `clean_build_exit_code` 0 is backed by nothing yet: no build of the whole library has
  completed at this head.

`verification/result.json` at this head is still the tranche-3 gate's, at `734fcbd`, verified
2026-12-20T13:19:12Z: `clean_build_exit_code` 0, `named_theorems` 7,185, `axiom_audit`
"PASS: all dependencies are permitted standard axioms", `fault_catalogue_entries` 296, no
`tranche4` entry in `m3_tranches`. The DONE record says so.

## The brief's checklist

| Item | Claimed (DONE) | Found |
|---|---|---|
| Gate exit 0 at this head | not run (PARTIAL) | **Not achieved in this lane** (above). |
| Joined catalogue | 10,085 nodes | **10,085** = 1,389 + 3,189 + 2,273 + 3,234 (data); `Tranche4.Corpus.joined_size`; dry run `joined_nodes` 10,085. |
| Named theorems covered | 11,555 | **11,555** names in `theorems.json`, unique. They equal the public theorem declarations parsed from the 98 sources; the one private theorem, `array_append_prefix` in `JoinedCorpus`, is excluded, as the gate intends. `Audit.lean` has 11,555 `#print axioms` lines, no duplicate. By layer: M1–M2e 699, tranche 1 609, tranche 2 3,100, tranche 3 2,777, tranche 4 4,370. |
| Fault catalogue | 370 | **370** (62 M1–M2e + 308 M3); tranche 4 is M3-F236–F308 (73). |
| Tranche 4 | 3,234 new nodes / 4,370 new theorems | **1,618 + 1,616 = 3,234**; **4,370** named theorems in `Tranche4.*`. |
| Citations | 2,237 internal / 152 forward / 2 unresolved | **2,237** (1,129 / 1,108), **152** (76 / 76; by target tranche 5: 21, 9: 44, 10: 3, 11: 8 per language), **2** (286.1(3)(b) → 212(4), one per language, no witness). External 2, promoted 354. |
| Definition graph | 3,328 uses | **3,328**: scope 3,316, pointer 12, mention 0, external 0. 125 new term nodes (en 62 + 1 later-tranche, fr 61 + 1). |
| Scope-rule correction, tranches 2 and 3 | no term node renumbered | **Holds for term nodes**. Tranche 2: 134 term nodes, same identities and order; only node 371's `scope` changed (136(2): `118/def/evidence` → `136`); 3,206 uses. Tranche 3: 120 term nodes; only node 450's `scope` changed (153.1(2)); 1,933 uses. In the whole-Code index (English) exactly four sites change: 136(2), 153.1(2), 273.1(1), 829(1). **Fault IDs were renumbered**: F1. |
| `sorry` / `admit` / `native_decide` | 0 / 0 / 0 | **0 / 0 / 0**: the gate's own scan passed in the gate run. An independent scan of all 98 Lean files also finds none of `axiom`, `unsafe`, `implemented_by`, `extern`, `trustEvalAsAxioms` or `decide +native`. |
| Axioms | standard only | **Standard only** for 11,082 theorems built and audited here. The other 473 are byte-identical to the last gate's PASS. Not yet one gate run over all 11,555. |
| Paper | 18 pp, `2fea70a7…` | **18 pages, `2fea70a7…`**, and reproducible from the sources apart from its creation date (above). |

## Statement fidelity: what was checked first-hand

- **Source pins.** The six files of `sources/m3/criminal-code/` match `MANIFEST.md` by
  SHA-256.
- **All 3,234 tranche-4 nodes against the pinned XML**, by `lims:id`, in both languages:
  - every clause, continued text, definition, heading, paragraph, part, subparagraph and
    subsection node is the source's text;
  - the 133 sections per language with their own text match;
  - the 113 per language without it (all text in subsections) have empty node text;
  - every marginal note matches.
- **Repealed sections.** There are 44 per language: 230, 249–261, 276.2–276.5, 278.4–278.97,
  287–289 and 296. Statuses: 3,116 in force, 118 repealed.
- **Pairing.**
  - 1,613 pairs.
  - English only: `214/def/aircraft`, `operate`, `vessel`, `246/continued`,
    `269.1/2/def/official/continued`.
  - French only: `214/def/fr-aeronef`, `fr-bateau`, `fr-conduire`.
  - The six one-language definition keys of section 214 are repealed definitions under one
    repeal citation; nothing is paired by hand, and the generator guards the six markers.
- **Citations.**
  - **Occurrences:** 699 English and 681 French.
  - **Repealed targets:** 5 per language. 320.26(b) cites ss. 253, 254 and 255 (internal
    edges); the continued text of 320(6) cites a range spanning ss. 681 and 690 (forward
    edges).
  - **External:** the one per language is 241.31(3)(a)(i)(C) → Accessible Canada Act s. 2.
  - **Promoted edges:** the 354 are, as a set, exactly the forward edges into tranche 4 of
    tranches 1 to 3 (keyed by tranche, language, occurrence, edge, source and target):
    tranche 1, 62 per language (124); tranche 2, 23 per language (46); tranche 3, 90 English
    and 94 French (184). That is 175 English and 179 French. Each target is a tranche-4 node
    with the recorded status.
  - **Lean counts:** `Tranche4/References.lean` states 2,237 / 354 / 152 / 2 / 2.
- **Unresolved citation.** 286.1(3)(b) cites 212(4) in both languages, and the source prints
  s. 212 only as “[Repealed, 2014, c. 25, s. 13]”. The citation is recorded with its reason
  and never given a witness (M3-F236).
- **Subsection 273.1(1)**, English source: “Subject to subsection (2) and subsection 265(3),
  consent means, for the purposes of sections 271, 272 and 273, …”. The new rule gives it
  scope {271, 272, 273}, and it governs no use, because the word does not occur there.
  Before, it had scope {273.1(2), 265(3)}. The French parallel carries no defined-term markup
  (one-language site, M3-F308).
- **The other three corrected index sites**, read against the source; each new scope is the one
  its text states:
  - 136(2): “Notwithstanding the definition evidence in section 118, evidence, for the purposes
    of this section, …” Scope s. 136; was `118/def/evidence`.
  - 153.1(2): “Subject to subsection (3), consent means, for the purposes of this section, …”
    Scope s. 153.1; was 153.1(3).
  - 829(1), a later tranche, index only: “Subject to subsection (2), for the purposes of
    sections 830 to 838, appeal court means …” Scope 830–838; 829(2) is dropped.
- **Definition findings.**

  | Finding | Count |
  |---|---|
  | Ungoverned uses | 1,142, of exactly 33 terms (558 “offence”, 132 “judge”, 127 “evidence”, 72 “witness”, 54 “court”, …) |
  | Ambiguous | 17 (10 “counsel”, 7 “guardian”) |
  | Self-uses | 6 |
  | Defined but unused | 2 (“operate”, “consent”) |
  | Used but undefined | 31 |
  | Elsewhere occurrences | 574 |
  | Unmatched pointers | 3 (use ids 20, 155, 209: “duty” in 215(2); “victim” in 231(5.1)(b) and 236(2)(b)) |
  | One-language term sites | 7 |

  Each matches the DONE record and the paper.
- **Fault catalogue.**
  - The tranche-4 block has 73 entries, by kind:

    | Kind | Entries |
    |---|---|
    | Used-but-undefined | 34 (33 terms and the catalogue) |
    | Bilingual citation asymmetry | 22 |
    | Bilingual structure asymmetry | 6 |
    | Reference to repealed text | 2 |
    | Ambiguous use | 2 |
    | Bilingual definition asymmetry | 2 |
    | Unresolved citation | 1 |
    | Citation placement | 1 |
    | Defined-but-unused | 1 |
    | Unmatched pointer | 1 |
    | Self-use | 1 |

  - The tranche-1 block is byte-identical to `main`.
  - With the ID shift of F1 undone, the tranche-2 and tranche-3 blocks differ from `main` only
    by:
    - the new F155;
    - the corrected scopes (136(2); 153.1(2), whose “consent” occurrences fall from 22 to 17);
    - the stated counts (defined-but-unused 6 → 5, self-uses 28 → 29);
    - one correction the record does not mention: each block's “Occurrence sites are in”
      pointer now names its own data file (`data/m3/tranche2|3/definitions.json`), not
      tranche 1's. It is right.
- **Rebuilt modules.** `Tranche2.Definitions` and `Tranche3.Definitions` (regenerated) were
  rebuilt from nothing here with the full kernel check (supplementary build).

## Findings

**F1 (non-blocking; record before tranche 5): the fault catalogue's IDs were renumbered.**
Inserting M3-F155, the new “evidence” homonym of section 136, shifted 80 released IDs by one:

- tranche 2's F155–F158 are now F156–F159;
- all of tranche 3's F159–F234 are now F160–F235.

`MILESTONE-28.md` shows the new ranges in its before/after table, and the README states them.
Neither the DONE record nor the milestone says that existing IDs now name different findings;
both stress that no term node was renumbered. Merged records still cite the old numbers, which
now name other findings:

- **`DONE-canadian-law-m3t3.md` and `MILESTONE-27.md`:**
  - F159, section 161's citations of the repealed s. 212, is now F160;
  - F160 and F161 are now F161 and F162;
  - F178 is now F179;
  - F234 is now F235;
  - the range “M3-F035–M3-F158” is now “M3-F035–M3-F159”.
- **`REVIEW-criminal-code-tranche3.md`:** F159; F194 (“consent” in tranche 3), now F195; and
  F234.
- **`verification/review3-regeneration-seeds.log`:** F159.

The old M3-F155, the conditional definition of s. 2.1, is now F156. The number M3-F155 now names
the “evidence” homonym.

Tranche 3 also grew tranche 2's block, and said so, so the catalogue has no stable-ID rule. The
same will recur whenever a later tranche corrects an earlier one. Recommended before tranche 5:

- either append new findings of an earlier tranche at the end of the catalogue,
- or keep a published old → new map;

and say in the DONE record when IDs move.

*Settled on `criminal-code-f1f3-settlement` (note by that lane, not by the reviewer).* New
findings go to the end of the catalogue and released IDs do not move; a register,
`data/m3/fault-ids.json`, holds the generator to that. `FAULTS.md`, “M3 fault IDs”, states the
rule and publishes the old → new map. The citations listed above carry the present ID beside the
old one, except the log, which the map covers.

**F2 (non-blocking): `Tranche4.every_use_governed_or_reported` is now true of every list.**

```lean
-- CanadianLaw/CriminalCode/Tranche4/Definitions.lean:4375
uses.all (fun u => !u.governing.isEmpty || u.mode == .external || u.ungoverned
                    || unmatchedPointer u) = true
```

Here `ungoverned u` is `u.mode == .scope && u.governing.isEmpty`, and `unmatchedPointer u` is
`(u.mode == .pointer || u.mode == .mention) && u.governing.isEmpty`. For an empty governing
set, the last three disjuncts cover all four constructors of `UseMode`. The statement therefore
says nothing about the data. The review proved it for an arbitrary list of use sites in nine
lines of Lean (`review4-gate-run.log`, section F):

```lean
theorem review4_governed_or_reported_any_list (us : List UseSite) :
    us.all (fun u => !u.governing.isEmpty || u.mode == .external || u.ungoverned
                      || Tranche4.unmatchedPointer u) = true
```

Tranche 3's form, without the last disjunct, is false of a one-element list holding a pointer
use with an empty governing set, and the review proved that too. The content the
tranche-1-to-3 statement carried is that no pointer or mention use is left unresolved. For
tranche 4 that content now lives, exactly and soundly, in `unmatched_uses_exact`: the use ids
whose `unmatchedPointer` holds are exactly `[20, 155, 209]`. Nothing false is proved and no
count changes. Still, a vacuous theorem is counted among the 4,370, and the DONE record lists
“that every use is governed, external or reported” among what the layer proves.

The generator's own check of the claim is vacuous for the same reason:

```python
assert u['governing'] or u['mode'] in ('scope', 'external') or u['id'] in unmatched
```

Here `unmatched_pointers` is defined as exactly the pointer and mention uses with no governing
term (`tools/m3_definitions.py:663`). So “the generator asserts the claim from the data before
rendering” checks nothing either.

Recommended: tie the disjunct to the exact list, rendered from the data, e.g.
`|| [20, 155, 209].contains u.id`. With that, the statement again says that every other pointer
and mention use resolves. Alternatively, drop the theorem: `unmatched_uses_exact` already
carries the content.

*Settled on `criminal-code-f1f3-settlement` (note by that lane).* The statement ends in
`[20, 155, 209].contains u.id`, rendered from the data. The generator's assert is replaced by a
check against a list of the unresolved pointers that were read, so a new one stops generation.

**F3 (nit): three sentences of the record are not literally true.**

- “The tranche-1 data, modules and FAULTS block are byte-identical” (DONE and `MILESTONE-28.md`)
  does not hold for `data/m3/definitions.json`, tranche 1's definition graph. Its whole-Code
  index changes at the four sites above, and three `used_but_undefined` records (“consent”,
  “evidence”, “evidences”) carry the far sites' new scopes. Tranche 1's counts, terms, uses,
  findings by count, Lean modules, `nodes.json`, `references.json` and FAULTS block are
  unchanged.
- “The modules of tranches 2 and 3 are unchanged” (DONE, “One statement was refuted…”) means
  that their `every_use_governed_or_reported` keeps tranche 3's form, which it does. The two
  `Definitions` modules are, however, regenerated, as the record says elsewhere.
- “Pages 1 and 11–18 carry the changed text” (`verification/pdf-review.md`) should read 1, 11
  and 13–18. The same sentence goes on to place page 12 among the unchanged pages, and
  `pdf-review.json` lists the changed pages as 1, 11, 13–18.

*Settled on `criminal-code-f1f3-settlement` (note by that lane).* All three are corrected. In the
third, the pages are given as 1, 11 and 13–17: page 18 holds only bibliography entries, word for
word as in the tranche-3 PDF.

**Observations (no action asked).**

- The eleven “evidence” uses in section 136 are reported as ambiguous between s. 118 and
  s. 136(2). The text itself (“Notwithstanding the definition evidence in section 118”)
  arguably resolves the question. Reporting rather than deciding is the conservative choice and
  is stated as such (M3-F155).
- `Parents.lean` grows quadratically with the joined catalogue (handoff note 3). At 886 s in
  the author's build (769 s here) it is the slowest module of the layer, and it wants block
  access before tranche 6.

## What remains

1. **Run the gate where `JoinedCorpus` fits.** Run `python3 tools/verify.py` unmodified at this
   head (or at the head this commit makes: it adds evidence only, and no gate input changes)
   on a host and lane that can hold it, such as bakkie, where the tranche-3 gate passed. The
   lane also needs task headroom for Lean's asynchronous elaboration: about 175 threads beyond
   the lane's resident processes.
2. **Expected results.** Exit 0, and in `result.json`:
   - `named_theorems` 11,555, every one on allowed axioms;
   - `fault_catalogue_entries` 370;
   - `m3_tranches.tranche4.joined_nodes` 10,085, nodes 1,618 / 1,616;
   - the references and definition-graph values listed above;
   - `pdf_sha256` of a fresh build. With the same Tectonic and cache, it differs from
     `2fea70a7…` only through the creation date and the `/ID` derived from it.
3. **Record the run.** Commit `verification/` as the gate writes it, and the gate-built PDF;
   refresh `verification/pdf-review.*`.

Then F1 and F2 should be settled before tranche 5. Neither blocks this tranche. (Both are
settled; see the notes under them.)

Token at `02aa374`: DONE-criminal-code-tranche4-review PARTIAL. After the gate of record:

DONE-criminal-code-tranche4-gate PASS
