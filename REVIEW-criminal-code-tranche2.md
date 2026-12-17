# Crossed review — PR #8: M3 tranche 2 (Criminal Code Parts II, II.1, III and IV)

**Verdict: FAIL on one open item.** The release gate has not completed with
exit code 0 on any head of this branch, and `verification/result.json` is
still tranche 1's. Every formal claim of the tranche and every other bar item
was verified first-hand and holds. One run of `python3 tools/verify.py` where
`lake build` may use the machine, at the review head below or later, closes
the item.

Reviewed PR head: `15894895c73773d237f75fce00951258fe3c9add` (draft PR #8,
branch `criminal-code-tranche2`), 2026-12-17. Reviewer: the crossed-review
lane `criminal-code-review` on nibbles, in its own worktree. The tranche was
authored in another lane on nibbles and the gate evidence in `1589489` was
committed from bakkie; the reviewer authored none of it. Not merged; not
marked ready for review.

## Review commits (pushed to `criminal-code-tranche2`)

| Commit | Content |
|---|---|
| `ba1e5bf` | `tools/verify.py`: four defects in the gate's reporting tail, which had made the gate unable to finish. No check changed. |
| `f22a6fd` | Paper section 9 back to the result form; PDF rebuilt (13 pages, SHA-256 `1942bb49687d9462b4f407ec4f5335f594ef50e7520aaa6b1791056d361e1bee`); `verification/pdf-review.md` and `.json` describe that PDF. |
| this commit | This review; one row in `CONTENTS.md`. |

No data, source, generated Lean module, generator or finding is changed by
the review. `FAULTS.md`, `data/`, `sources/`, `CanadianLaw/` and
`verification/axioms.log`, `build.log`, `result.json`, `theorems.json` are
as they were at `1589489`.

## Bar items, checked first-hand

| Item | Claim | How checked | Result |
|---|---|---|---|
| Worktree | clean at `1589489` | `git status`, `git rev-parse` against `origin/criminal-code-tranche2` | clean; fast-forward was not needed |
| Nodes | 3,189 new (1,640 English, 1,549 French); joined 4,578 | counted `data/m3/tranche2/nodes.json` (1,640 + 1,549) and `data/m3/nodes.json` (708 + 681); no duplicate (language, key) in the join | holds |
| Sections | 199 per language | Body-level `Section` elements of Parts II, II.1, III and IV in each pinned XML: 50 + 52 + 63 + 34, same order of labels as the section nodes | holds |
| Node fidelity | the catalogue is the pinned consolidation | an independent checker (written for this review, not importing `tools/`) matched all 3,187 nodes with a `lims:id` to their XML element on own text, marginal note, label, kind, status marker, in-force date, source path, Part and parent; the two `67/oath` nodes match the `<Oath>` element of section 67 | 0 mismatches |
| Hashes | node `sha256` is the digest of the text | recomputed for all 4,578 joined nodes | 0 mismatches |
| Lean data | `Tranche2/Data.lean` is the catalogue | all 3,189 `Provision` literals compared field by field with `nodes.json`; `english` and `french` arrays in catalogue order | 0 mismatches |
| Sources | pinned | `tools/m3_snapshot.py --verify` and `tools/snapshot_m2.py --verify`; SHA-256 of the six M3 files against `MANIFEST.json` | 6 + 41 verified |
| Citations | 866 English and 810 French occurrences; 2,020 internal, 154 promoted, 600 forward, 175 external, 1 unresolved | every edge's quotation found at its recorded offsets in the source node; internal and promoted targets exist in the join with the recorded status and index; promoted ids equal tranche 1's forward ids into tranche 2 (77 and 77); forward targets lie in tranches 4–11 | holds |
| The unresolved citation | 83.31(3)(b)(i) cites “alinéa 83.3(5)b)” | `joined[3779]` is `CriminalCode/83.31/3/b/i` and its text[37:53] is the quotation; the XML and the full-text HTML both print French 83.3(5) as one unit, the English with (a) and (b) | holds; a source defect, not a gap |
| Repealed targets | 21 per language | 117.11 → 97 (internal) and 462.33/7, 681, 690, 791, 792, 793, 796+797, 805 (forward); section 97 is “[Repealed before coming into force, 2008, c. 20, s. 3]” in both languages | holds |
| Bilingual structure | 1,549 pairs; 91 English-only; no French-only | pairs share kind, parent and status; the 91 are 26 continued, 29 paragraph, 29 subparagraph, 6 clause, 1 definition | holds |
| Definition graph | 441 term nodes, 130 new; 3,201 uses | `data/m3/tranche2/definitions.json`: 311 + 130 (58 + 2 + 5 per language); 3,190 scope, 6 mention, 3 pointer, 2 external; 351 ungoverned; the two ambiguous uses (546, 915) are “counsel” | holds |
| Faults | M3-F035–M3-F154, 120 findings; catalogue 216 | headings of `FAULTS.md`: M3 1–154 contiguous, tranche-2 block 35–154 | holds |
| Forbidden constructs | 0 in 78 Lean files | the gate's own scan, run for real; plus a survey of every declaration keyword: 4,406 `theorem` at line start (equal to `theorems.json`), one `private theorem` (M2), no `axiom`, `opaque`, `partial`, `unsafe`, `instance` or `lemma`; `set_option` only `Elab.async false`, `maxHeartbeats 0`, `maxRecDepth 100000`; decisions are `decide` or `decide +kernel` | holds |
| Statements | not vacuous | every top-level tranche-2 statement read: none assumes a hypothesis (the only hypotheses are an index bound in `joined_get` and list membership in `every_internal_reference_resolves`); they state exact sizes, exact lists, or `∀` over the catalogue | holds |
| Regeneration | every generated file current | the gate's regeneration pass, run for real in the review worktree (two snapshot verifies, 36 generator scripts, the joined reference list, the audit list, two reports, the PDF inventory); `git status` clean afterwards | holds |
| Axiom log | 4,406 prints, standard axioms only | parsed with the gate's own expressions: 4,406 distinct names, the set equal to `theorems.json`; 1,905 no axiom, 1,125 `propext`, 415 `propext` + `Quot.sound`, 961 all three; nothing else. By layer: M1–M2e 699, tranche 1 609, tranche 2 3,098. The same 5,446 lines are replayed in `build.log` and are identical | holds |
| Build log | 80 jobs, success | “Build completed successfully (80 jobs).”; all 78 modules of the library are `Built` (77 ✔; `Audit` ℹ, the icon of a job that emitted info messages, here the 4,406 axiom prints); no ⚠ or ✖ line; no `sorry`; job numbers 1 and 80 print no line, as in tranche 1's log (70 jobs, 68 lines) | holds as logged |
| Paper | 13 pages, SHA-256 `568758ba…` | `pdfinfo` and `sha256sum` on the committed PDF; the unmodified TeX rebuilt in this lane gives identical text | holds |

## Defect found: the gate script could not finish

`tools/verify.py` at the PR head cannot write `verification/result.json`.
The reporting tail that commit `d9833a3` added (“records every built tranche's
data layer”) had never been executed and has four defects:

1. `FAULTS_text` is read three lines after its first use:
   `UnboundLocalError` at line 105.
2. The tranche block is looked up by `<!-- M3 tranche2 findings`; the
   generator writes `<!-- M3 tranche-2 findings`: `IndexError`.
3. The tranche-folder glob `tranche*` also matches the plan file
   `tranches.json`: `NotADirectoryError`.
4. `m3_tranche1.fault_catalogue_entries` counts every M3 finding in
   `FAULTS.md` (154 now) instead of tranche 1's block (34).

Evidence. The gate's control flow was run in the review worktree with only
`lake clean`, `lake build`, the Audit run, the paper build and `pdfinfo`
stubbed; every Python check ran for real through the gate's own `run`.

- At the PR head the script passes every check up to `pdfinfo` and then dies
  at line 105 — after `pdfinfo.log`, the last file the bakkie run wrote, and
  before `result.json`, which it did not write. That is the only outcome
  consistent with the committed files: so the run reported as “Gate PASS”
  checked everything, then exited with a traceback and a non-zero status. The
  PR body's “Gate PASS” is a reading of the logs, not the gate's verdict.
- With `ba1e5bf` the same run returns exit 0 and, from the tree's data and
  the committed `axioms.log`, computes `named_theorems` 4,406,
  `fault_catalogue_entries` 216, tranche 1 = 34, tranche 2 = 120,
  `joined_nodes` 4,578.

The fix takes the block markers from `tools/m3_faults.py`, so the gate and the
generator cannot disagree again. `MILESTONE-26.md`'s statement that
`tools/verify.py` “records every built tranche's data layer in
`verification/result.json`” was therefore false at the PR head; the milestone
file is left as the historical record it is.

## Stale items

- **Paper section 9 — fixed.** It stated the gate as a requirement. It now
  states the result in the form the paragraph has on `main`; the tranche-2
  clause on regeneration is kept. `pdftotext` differs from the PR-head PDF in
  those sentences only. The new PDF has 13 pages; pages 1–11 and 13 render
  identically to the PR-head PDF at 110 DPI, page 12 was inspected on its
  render, and the TeX log has no warning. New SHA-256
  `1942bb49687d9462b4f407ec4f5335f594ef50e7520aaa6b1791056d361e1bee`.
  The PDF embeds its creation time, so each rebuild of the same text has a
  new digest; a gate run records its own build's digest in `result.json`.
- **`verification/result.json` — not fixed, and cannot be in this lane.** It
  is the tranche-1 gate's file (`verified_utc` 2026-12-10, `named_theorems`
  1,308, `fault_catalogue_entries` 96, the tranche-1 PDF digest, no
  `m3_tranches`). It contradicts the README, `DONE-canadian-law-m3t2.md` and
  the paper until the gate runs. It is the gate's output and was not written
  by hand.
- **`verification/pdf-review.md` and `.json` — fixed.** They described the
  author lane's PDF and a section 9 “stated as a requirement”. They now
  describe the current PDF and keep the author's inspection for the pages
  whose renders are unchanged. This item was not on the brief's list.

## What was not verified first-hand

The clean build and the Audit run. The review lane, like the author lane, is
capped at 4 GiB with a 3 GiB throttle, and `CanadianLaw.JoinedCorpus` alone
reaches 3.6 GB. So `lake clean; lake build` was not rerun here: the build and
audit are verified from the committed logs, which are complete, internally
consistent (build replay equals `axioms.log`), and were produced from the tree
at `7a866be`, which differs from `1589489` only in evidence files. Everything
upstream of the kernel (sources, data, generated Lean, the audit list) and
everything the gate checks without Lean was verified first-hand.

## Observations, not blocking

- A `lean` process on `CanadianLaw/JoinedCorpus.lean` of the
  `worktrees/criminal-code-tranche2` tree has been running for more than
  three hours in lane scope `fh-lane-5d9f66f8…`, holding about 4 GB. It is
  the author lane's; it was not touched.
- `~/projects/fleet-harness/reports/` is not writable from this lane, so this
  file and the handoff carry the report to the coordinator.
- “80/80” in the PR body is a paraphrase of lake's “80 jobs”; see the build
  row above for what the log shows.
- The gate's start time (09:57 PST) is not evidenced in the committed logs;
  its end is, by the PDF's creation time (10:18:17 PST).

## To close the open item

1. Where `lake build` may use the machine (the bakkie gate worktree did it in
   about 21 minutes): fast-forward to the review head, run
   `python3 tools/verify.py`, and expect exit 0.
2. Commit `verification/` as the gate wrote it (`result.json`, the logs, the
   gate-built PDF, whose page renders equal this review's) and push to PR #8.
3. Check `result.json`: `named_theorems` 4,406; `fault_catalogue_entries` 216;
   `m3_tranche1.fault_catalogue_entries` 34; `m3_tranches.tranche2` with
   nodes 1,640 and 1,549, `joined_nodes` 4,578, `fault_catalogue_entries`
   120, `uses` 3,201; `pdf_sha256` equal to the digest of the committed PDF.
4. With that, the one open item is closed on the evidence in this file, and
   “Do not merge” can come off the PR body.

Until then the PR stays draft, with “Do not merge”.
