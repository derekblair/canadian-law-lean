# DONE — canadian-law-m3t2

**M3 tranche 2, Criminal Code (R.S.C. 1985, c. C-46), Parts II, II.1, III and IV
(ss. 46–149): PARTIAL.**
The tranche is complete and verified as far as this lane's limits allow. One
bar item is open: the library-wide clean-slate release gate
(`python3 tools/verify.py`) was not run, because it does not fit the lane's
memory limit (handoff note 1).

Branch: `criminal-code-tranche2`. Draft PR: https://github.com/derekblair/canadian-law-lean/pull/8.
Not merged.

## Bar

| Bar item | Result |
|---|---|
| Scope | Tranche 2: Part II, Part II.1, Part III and Part IV, sections 46 to 149, the second tranche of `data/m3/tranches.json`. |
| Nodes | 1,640 English + 1,549 French = 3,189 new nodes in 199 sections per language. Joined catalogue through tranche 2: 4,578 nodes. 33 repealed nodes per language. |
| Bilingual structure | 1,549 pairs; 91 English-only keys (continued text and finer paragraph, subparagraph and clause divisions); no French-only key. |
| Citations | 866 English and 810 French occurrences: 2,020 internal edges (1,041 / 979), 154 promoted tranche-1 forward edges (77 / 77), 600 forward edges (300 / 300) into tranches 4–11, 175 external (88 / 87), **1 unresolved** French citation. |
| Repealed targets | 21 edges per language from 7 in-force provisions: 117.11 → the repealed s. 97 (internal), and six provisions citing ranges across ss. 462.33–805 (forward). |
| Definition graph | 441 term nodes (130 new: 65 English, of which 58 defined in tranche 2 and 7 later-tranche). 3,201 use sites: 3,190 by scope, 6 mention, 3 pointer, 2 external. Findings: 351 ungoverned uses of 23 terms, 2 ambiguous (“counsel”), 43 conditional (s. 2.1), 28 self-uses, 2 defined-but-unused, 56 surfaces defined only for other Parts (1,298 occurrences), 7 sites naming different numbers of terms, 3 English and 1 French definition site with no term node of the other language. |
| Lean layer | `CanadianLaw/CriminalCode/Tranche2/`, namespace `CanadianLaw.CriminalCode.Tranche2`, 8 modules. Every module compiled from its committed source: **exit 0, 23 jobs, no `sorry`** (`verification/tranche2-build.log`). 3,098 new named theorems; `Audit.lean` and `theorems.json` cover 4,406. |
| sorry / admit / native_decide | 0 / 0 / 0 in all 78 Lean files (the gate's scan, run standalone). |
| Axioms | Criminal Code layer audited: 3,707 named theorems (609 tranche 1, 3,098 tranche 2), each a subset of `propext`, `Classical.choice` and `Quot.sound` (`verification/tranche2-axioms.log`). The 699 M1–M2e theorems were not re-audited here; they are unchanged and were audited by the tranche-1 gate. |
| Regeneration | PASS: the gate's regeneration pass leaves every generated file current. |
| Fault catalogue | Tranche 2 adds **120 findings, M3-F035–M3-F154**; catalogue total 216 = 62 (M1–M2e) + 154 (M3). The tranche-1 block regenerates byte-identically. |
| Paper | 13 pages (tranche 1: 11), built and inspected (`verification/pdf-review.md`). SHA-256 `3846f9982515884ad596334bbb71907819ade590e7fe3338916db81882184436`. |
| Clean-slate library build and gate | **Not run.** `verification/result.json`, `build.log`, `axioms.log` and `clean.log` are still the tranche-1 gate's. |

The 120 findings: 44 bilingual structure asymmetries, 37 sections whose
versions cite different targets, 23 used-but-undefined terms, 7 citations of
repealed text, 1 unresolved citation, 1 citation-placement table, and 7
definition-graph catalogue entries.

## What the layer proves

Every statement is tranche 1's, over the joined catalogue: scope, qualified
keys, single Act, source records, consolidation statuses, the exact repealed
list, no coordinate collisions, every parent resolves, pair completeness with
exact one-language lists, the involution of the pairing, the exact census
coverage of the four Parts, the 2,020 internal and 600 forward edges and the
154 promoted edges, the exact repealed-target lists, every term site, the
kernel-recomputed governing set of every use, and the exact finding lists.

## Statements are faithful

- **One tranche-1 claim is false for tranche 2 and was not kept.**
  `english_sites_paired` (every English definition site has a French term node)
  failed in the kernel: `84/1/def/prescribed` is marked by the consolidation as
  English only, and the French units of 117.07(2) and 136(2) are not recognized
  as definitions by the index grammar. The module now states the exact list
  (`english_only_sites_exact`) beside `french_only_sites_exact`, and the finding
  is M3-F154.
- One French citation stays unresolved and is never given a witness (M3-F035).
- Citations of repealed text are kept with the target status recorded
  (M3-F036–M3-F042).

## How the build was made to work

The predecessor's uncommitted generator and modules were kept and repaired
(`MILESTONE-26.md` lists each repair). Two facts about Lean in this sandbox
shaped the build and are true of the data, not only of this lane:

- Several hundred short theorem proofs elide one thread per proof under async
  elaboration. The tranche-2 modules are generated with
  `set_option Elab.async false`, which changes no proof.
- The kernel evaluates `joined[i]` by walking the list: about 0.5 s and tens of
  megabytes per lookup at depth 4,500, growing across a chunk (16 edges: 17 s
  and 3.0 GB). `Tranche2/Support.lean` proves that a list of equal blocks is
  its concatenation element for element; the generated `Corpus.lean` keeps the
  joined catalogue as blocks of 64 and proves `joined_get`; certificates rewrite
  their indices with it before the kernel decides (the same chunk: 3 s and
  1.0 GB). With this, the tranche-2 umbrella builds in about 16 minutes
  single-threaded.

## Handoff notes

1. **The release gate needs a lane that can hold the M2 layer.** The lane scope
   allows 4 GiB and throttles at 3 GiB. `lake clean; lake build` rebuilds the
   unchanged M2 layer, which this worktree had never built:
   `CanadianLaw.JoinedCorpus` reaches 3.6 GB resident and, above the throttle,
   re-faults its imported files continuously (stopped here after 10 minutes at
   61 s of CPU; it took 149 s in the tranche-1 gate), and the 27
   `JoinedReferenceData.Chunk` modules are about 4 CPU-hours serially (the
   tranche-1 gate ran them in parallel on 16 cores). Two parallel jobs do not
   fit beside a 3.5 GB tranche-2 module. Run `python3 tools/verify.py` where
   `lake build` may use the machine (tranche 1: 18 min 57 s), then commit
   `verification/`, rebuild the PDF from that gate, and restore section 9 of the
   paper to a result if wanted: it now states the gate as a requirement over
   4,406 named theorems, because the gate has not been run.
2. **The paper's PDF was not produced by the gate.** It was built with
   `tools/build_paper.sh`. `verification/result.json` still records the
   tranche-1 PDF.
3. **Tectonic in the sandbox.** `XDG_CACHE_HOME` is redirected, so the bundle
   cache was not found; the existing 46 MB cache was copied into the sandbox
   cache (nothing downloaded) and the paper builds in 4 s. Any rerun in a lane
   needs the same.
4. **The coordinator report could not be filed.** `~/projects/fleet-harness/reports/`
   is not writable from the lane (permission denied). The finding is note 1.
5. `Corpus.parsecheck.lean`, the predecessor's `sorry`-stubbed parse check at
   the repository root, is left untracked and is not in the branch.

## Milestones and head

- 25 (`2a9e7ba`): data layer (predecessor).
- `f36178f`: generator and Tranche2 modules, parse error fixed (WIP).
- `4db8eca`: faults catalogue, statistics and paper text (WIP).
- `d9833a3`: block access for catalogue indices (WIP).
- `5883038`, `d76a0be`: Lean layer complete; audit, faults, paper, README.
- 26 (`9e644b0`): PDF inspected; milestone 26; verification recorded.

Evidence files: `verification/tranche2-build.log`,
`verification/tranche2-axioms.log`, `verification/pdf-review.md` and
`pdf-review.json`.

Branch head when the evidence was sealed:
**`9e644b0358a918b338d65a24bfd331cbd95ee6a4`**.
This DONE token is committed afterwards as paperwork only. It changes no
formal data, source bytes or PDF. The final chat handoff reports the resulting
branch head.
