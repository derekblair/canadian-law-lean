# DONE — canadian-law-m3t4

**M3 tranche 4, Criminal Code (R.S.C. 1985, c. C-46), Parts VIII and VIII.1
(ss. 214–320.4): PASS.**
The tranche is complete and every bar item holds. The lane that built it left
one item open, the library-wide clean-slate release gate
(`python3 tools/verify.py`), because the gate's build of the unchanged M2 layer
does not fit the lane's memory limit (handoff note 1). A run of the unmodified
gate at `02aa374` on bakkie closed it on 2026-12-22. **That run's exit status
was not recorded:** exit 0 is inferred from its output, not observed (last row
of the bar).

Branch: `criminal-code-tranche4`. Draft PR: https://github.com/derekblair/canadian-law-lean/pull/11.
Not merged.

This is the work of one lane in a fresh worktree of `main` at `e932a0c`
(tranches 1–3 merged). Nothing was inherited: no WIP, no build product.
"This lane" below is that lane. The gate of record was run, and checked, after
it and outside it.

## Bar

| Bar item | Result |
|---|---|
| Scope | **One tranche: tranche 4**, Part VIII and Part VIII.1, sections 214 to 320.4, the fourth tranche of `data/m3/tranches.json`. Tranche 5 is not in this branch. |
| Nodes | 1,618 English + 1,616 French = 3,234 new nodes in 246 section nodes per language (44 repealed: the provisions on motor vehicles and vessels that Part VIII.1 replaced, the earlier record-production regimes, and ss. 230, 287–289, 296). Joined catalogue through tranche 4: **10,085 nodes**. |
| Bilingual structure | 1,613 pairs; 5 English-only keys and 3 French-only keys (the three repealed definitions of s. 214, which the two versions key differently; continued text). |
| Citations | 699 English and 681 French occurrences: 2,237 internal edges (1,129 / 1,108), 354 promoted forward edges of tranches 1–3 (124 / 46 / 184 by source tranche; 175 / 179 by language), 152 forward edges (76 / 76) into tranches 5–11, 2 external (1 / 1), **2 unresolved** (1 / 1). |
| Repealed targets | 5 edges per language from 2 in-force provisions: 320.26(b) → the repealed ss. 253, 254, 255 (internal), and the continued text of 320(6) → a range spanning the repealed ss. 681 and 690 (forward). |
| Definition graph | 690 term nodes joined (125 new: 63 English, of which 62 are defined in tranche 4 and 1 is later-tranche). 3,328 use sites: 3,316 by scope, 0 mention, 12 pointer, 0 external. Findings: 1,142 ungoverned uses of 33 terms, 17 ambiguous (10 "counsel", 7 "guardian"), 0 conditional, 6 self-uses, 2 defined-but-unused, 31 surfaces defined only for other Parts (574 occurrences), 3 uses followed by a pointer to a unit that defines the term nowhere, 4 English and 3 French definition sites with no term node of the other language. |
| Lean layer | `CanadianLaw/CriminalCode/Tranche4/`, namespace `CanadianLaw.CriminalCode.Tranche4`, 10 files. **Every module of the Criminal Code layer (41, umbrellas included) was compiled from nothing in this worktree, in this lane, with the full kernel check: `lake build CanadianLaw.CriminalCode` — "Build completed successfully (45 jobs)", exit 0, no `sorry`** (`verification/tranche4-build.log`). 4,370 new named theorems; `Audit.lean` and `theorems.json` cover **11,555**. |
| sorry / admit / native_decide | **0 / 0 / 0** in all 98 Lean files (the gate's scan, run standalone). |
| Axioms | Criminal Code layer audited: **10,856 named theorems in 30 modules** (609 tranche 1, 3,100 tranche 2, 2,777 tranche 3, 4,370 tranche 4), each a subset of `propext`, `Classical.choice` and `Quot.sound`: 4,684 on none, 3,066 on `propext`, 1,042 on `propext` and `Quot.sound`, 2,064 on all three (`verification/tranche4-axioms.log`). The 699 M1–M2e theorems were not audited in this lane. The gate of record audited all 11,555, these included: standard axioms only. |
| Regeneration | **PASS**: the gate's pre-Lean stage (`tools/verify.py`'s own `main()`, stopped at its first `lake` command) leaves the tree byte-identical — under `PYTHONHASHSEED` 0–7 for the six M3 generators and the gate's five post-steps, and 100–103 for the whole stage (`verification/tranche4-regeneration-seeds.log`). The tranche-1 FAULTS block is byte-identical. |
| Fault catalogue | Tranche 4 adds **73 findings, M3-F236–M3-F308**; catalogue total **370** = 62 (M1–M2e) + 308 (M3). |
| Paper | 18 pages (tranche 3: 15), built and inspected page by page (`verification/pdf-review.md`). The committed PDF is the gate's own build, SHA-256 `25476368a03afe4559c70fd8da289ef8addd43c74e7d14fd39251b3b4ff79544`. It differs from the one inspected (`2fea70a7c03ad426a5a956a50153ed673c9b55e6bec903613b06dd50f6add875`) only in its creation date and file ID; the 18 page renders are identical. |
| Clean-slate library build and gate | **PASS**, by a run on bakkie outside any lane: the unmodified gate at `02aa374`, started by the coordinator over SSH at 02:31 PST on 2026-12-22, with no memory or task limit (`verified_utc` 2026-12-22T11:01:14Z). 98 modules built from nothing; **11,555 named theorems** on standard axioms only; 370 catalogue entries; no forbidden construct. **Its exit status was not recorded.** Exit 0 is inferred: the gate writes and prints `result.json` only after every check has passed, and the run's log ends with it, complete. `verification/` holds its outputs as it wrote them. How it was checked: `REVIEW-criminal-code-tranche4.md`, "The gate of record"; evidence: `verification/tranche4-gate-bakkie.log`. |

The 73 findings: 33 used-but-undefined terms, 22 sections whose versions cite
different targets, 6 bilingual structure asymmetries, 2 citations of repealed
text, 2 homonyms, 1 unresolved citation, 1 unmatched-pointer finding, 1
citation-placement table, and 5 definition-graph catalogue entries.

## What the layer proves

Every statement is tranche 3's, over the joined catalogue of 10,085 nodes,
plus one certificate: scope, qualified keys, single Act, source records,
consolidation statuses, the exact repealed list, no coordinate collisions,
every parent resolves, pair completeness with exact one-language lists, the
involution of the pairing, the exact census coverage of the two Parts, the
2,237 internal and 152 forward edges and the 354 promoted edges, the exact
repealed-target lists, the two unresolved citations recorded and never given
a witness, every term site, the kernel-recomputed governing set of all 3,328
uses, the exact finding lists — among them, new, the three unmatched pointer
uses — and that every use is governed, external or reported, the unmatched
pointers by id.

## Tranches 2 and 3 are corrected by this branch

Tranche 3's record left a candidate: the definition index took every citation
of a definition's lead-in as its stated scope. Tranche 4 meets the worst case.
Subsection 273.1(1) reads "Subject to subsection (2) and subsection 265(3),
consent means, for the purposes of sections 271, 272 and 273, …": the index
gave "consent" the scope of the two provisions it is subject to.

The rule (`tools/m3_definitions.py`, both languages): the citations of an
opening exception clause are not the scope; the purpose clause after the
definiendum is. It changes four index sites in the whole Code, three of them
built: `136/2` (tranche 2), `153.1/2` (tranche 3), `273.1/1` (tranche 4).

- `Tranche2/Definitions.lean` and `Tranche3/Definitions.lean` are
  regenerated and rebuilt with tranche 4. **No term node is added, removed or
  renumbered.**
- Subsection 273.1(1) now governs no use: "consent" does not occur in
  sections 271 to 273 (M3-F268).
- Tranche 2: 13 ambiguous uses (was 2: eleven of "evidence" in section 136,
  where subsection 136(2) now states the scope of its own section and the
  Part IV definition also reaches — M3-F155, new), 29 self-uses (28),
  5 defined-but-unused (6); findings **M3-F035–F159 (125)**.
- Tranche 3: 507 ungoverned uses (512); findings **M3-F160–F235**.
- **80 released fault IDs moved by one**, M3-F155–F234 to M3-F156–F235,
  because M3-F155 was numbered inside tranche 2's block. Each old number now
  names another finding. `FAULTS.md`, "M3 fault IDs", maps them and states the
  rule adopted since: an ID does not move.
- Of tranche 1, only `data/m3/definitions.json` changes. Its whole-Code index
  gives the four sites their stated scopes, and three used-but-undefined
  records ("consent", "evidence", "evidences") repeat them. Its counts, terms
  and uses, the other tranche-1 data, the Lean modules and the FAULTS block are
  unchanged.

## Statements are faithful

- The two unresolved citations (one per language: paragraph 286.1(3)(b) cites
  subsection 212(4)) are recorded with their reason and never given a witness
  (M3-F236).
- Citations of repealed text are kept with the target status recorded
  (M3-F237, M3-F238).
- The six one-language definition keys of section 214 are the same three
  repealed definitions in the two versions, under one repeal citation with no
  English equivalent named in the French; nothing was paired by hand
  (M3-F262–F265, M3-F308).
- Subsection 273.1(1) states the scope its text states and governs no use.
  Before the rule its node "governed" the uses in the provisions it is
  subject to; that was wrong, and it is not kept.
- The eleven ambiguous uses of "evidence" in section 136 are reported, not
  decided: the index reads the "include" of "does not include" in subsection
  136(2), and the resolution rule ranks nothing between two local scopes
  (M3-F155).
- The three unmatched pointers are recorded with their targets and never
  redirected (M3-F305).

## One statement was refuted by the kernel and replaced

The first compile of `Tranche4/Definitions.lean` failed at 383 s:
`every_use_governed_or_reported` — every use is governed, external or
ungoverned, the statement of tranches 1 to 3 — is false for tranche 4, which
has three pointer uses whose pointer names a unit that defines the term
nowhere. No earlier tranche had one. From tranche 4 on the module defines
`unmatchedPointer`, states the exact list (`unmatched_uses_exact`, chunked
like the other finding certificates) and extends the claim to those uses. The
claim of tranches 2 and 3 keeps its form; their `Definitions` modules are
regenerated for the scope rule, not for this.

**As released, the extended claim was vacuous** (crossed review, F2). It added
`|| unmatchedPointer u`, which makes it true of any list of uses, and the
generator's own assertion of it held by definition. It now names the three uses
by id, `[20, 155, 209].contains u.id`, rendered from the data, so any other
pointer or mention use without a term node makes it false. The generator stops
unless the unresolved uses are exactly the three that were read
(`UNMATCHED_POINTERS` in `tools/m3_generate_lean.py`).

## How the build was made to work

- The lane allows 12 GiB and throttles at 9 GiB. Lake itself drives, one job
  and one thread, the full kernel check of every module, no skip list, a
  watchdog at 10,500 MB (`verification/tranche4-build.log`). No run met the
  watchdog, the throttle or the OOM counter; the peak was 6.3 GB (tranche 1's
  `Bilingual`).
- `Tranche4.Parents` took 886 s, `Tranche4.Definitions` 505 s, the rest under
  four minutes each.
- No generator repair was needed to make the layer build: the generator of
  tranche 3 rendered tranche 4 as it stood, apart from the statement above and
  doc comments.

## Handoff notes

1. **The release gate needs a lane that can hold the M2 layer, or no lane.**
   This lane (12 GiB, 9 GiB throttle) probed the module that outgrows its
   memory (`verification/tranche4-gate-probe.log`): `CanadianLaw.JoinedCorpus`
   reaches the throttle at 45 s, is swapped out at about 80 MB/s and was
   killed at 63 s with 1,510 MB swapped — where the crossed review of PR #9
   was stopped on this host. `tools/verify.py` was not modified and
   `lake clean` was not run. The gate of record ran outside any lane. What a
   lane would need to hold the gate, in tasks as well as memory, is measured
   in `REVIEW-criminal-code-tranche4.md`. The paper's reproducibility section
   still states the gate as a requirement; restore it to a result if wanted.
2. **A lane that cannot run the gate can audit one layer:**
   `python3 tools/layer_audit.py CanadianLaw.CriminalCode tranche4` (10,856
   theorems, 4 s here, once the layer is built).
3. **`Parents.lean` is quadratic in the joined catalogue**: 177 s at 4,578
   nodes, 436 s at 6,851, 886 s at 10,085, because each chunk certificate
   evaluates the joined list from its head. The edge and use certificates use
   block access (`joined_get`) and stay short (`References.lean`: 48 s).
   Before tranche 6 is built, the parent certificate wants the same block
   access. Recorded (`MILESTONE-28.md`), not made: it changes the shape of a
   proof, and nothing in this tranche is wrong.
4. **What the generator does not yet assert at generation.** It asserts the
   governing set of every use and that the unresolved pointer and mention uses
   are exactly the ones that were read. It does not assert the incorporation
   links, the one-language site lists or the defined-but-unused list against a
   Lean-side recomputation; those four claims of tranche 4 were checked by
   hand in Python before the second compile. A tranche that meets a false one
   pays a kernel run to learn it.
5. **The scope rule changes no French site.** The French parallels of
   subsections 153.1(2) and 273.1(1) carry no defined-term markup in the
   consolidation, so they stay one-language term sites (M3-F308 for
   273.1(1)). The rule is written for both languages and was exercised on the
   French index: no site changed.
6. **No coordinator report was filed:** `~/projects/fleet-harness/reports/`
   is not writable from the lane (permission denied), as in tranche 2. This
   token and the PR carry the findings.
7. **Crossed review: PASS** (`REVIEW-criminal-code-tranche4.md`), with three
   non-blocking findings, settled after the merge on
   `criminal-code-f1f3-settlement`. F1: inserting M3-F155 moved 80 released
   fault IDs; they are mapped, and IDs no longer move. F2:
   `every_use_governed_or_reported` was true of any list; it now names the
   three exceptions. F3: three sentences of the record were not literally true;
   the two in this token are corrected above. `MILESTONE-28.md`, last section,
   says what was done.

## Milestones and head

- `937ce00`: the data layer and the generated Lean layer of tranche 4; the
  scope rule; the faults block; macros; paper text (WIP: build in progress).
- `87adbbb`: the unmatched-pointer certificate; 34 modules built from nothing
  through tranche 3.
- `4a091fb`: Milestone 28 — the layer built from nothing through tranche 4
  (45 jobs, exit 0) and audited.
- 28 (`36949d4`): the record; the paper PDF built and inspected; the
  regeneration sweep; the gate probe.
- `7bef855`: this token as the lane left it, PARTIAL on the gate.
- `02aa374`: the crossed review, PARTIAL on the gate alone. The gate of record
  ran at this head.
- `1f53f94`: the gate's outputs, the PDF it built, and the review's verdict,
  PASS.

Evidence files of this lane: `verification/tranche4-build.log`,
`verification/tranche4-axioms.log`,
`verification/tranche4-regeneration-seeds.log`,
`verification/tranche4-gate-probe.log`, `verification/pdf-review.md` and
`pdf-review.json`. Of the gate of record: `verification/result.json`,
`axioms.log`, `build.log`, `paper-build.log`, `pdfinfo.log` and
`tranche4-gate-bakkie.log`.

Branch head when this lane's evidence was sealed:
**`36949d4f3b28b6f2c14ce48df4e391405f56c496`**.
Head the gate of record ran at:
**`02aa374d0b0ad5459371f3640fc85ca5eefafe70`**. The commits after it change
records and the PDF, and no input of the gate.
This DONE token was committed after `36949d4` as paperwork only, and updated on
2026-12-22 for the gate of record. Neither commit changes formal data, source
bytes or the PDF. The final chat handoff reports the resulting branch head.
