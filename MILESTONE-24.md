# Milestone 24 — M3 tranche 1: merged with main (M2e) and re-verified

**Release gate on the merged tree: PASS.** `python3 tools/verify.py` exited 0
(18 min 57 s; verified 2026-12-10T10:11:18Z).

**Merge.** Main (`c708185`, PR #6: Manitoba closed, full s. 52(2) document
coverage) was merged into this branch at `bb57727`. Every conflict kept both
the M2e and the M3 content:
- README and CONTENTS: the M3 sections sit beside M2e's.
- FAULTS.md: the M2E findings come first, then the generated M3 block. The
  header counts 62 findings through M2e and points to the M3 block.
- `tools/verify.py`: the union of both lanes' generated files, scripts and
  fault patterns.
- `tools/generate_m2_lean.py`: M2e's coverage-theorem change merged into this
  lane's `lean_render` refactor.
- Milestone tokens: main keeps 19–21 (M2e). This lane's 19 and 20 are
  renumbered 22 and 23.

**Paper.** The section 5 heading now reads "M2: scheduled documents and full
document coverage", matching the merged coverage theorem. The fault paragraph
labels its 62 as the M1–M2e total, before the M3 sentence adds 34.

**Regeneration.** A full regeneration pass changed exactly five generated
files, each as expected:
- `Audit.lean` and `theorems.json` now cover 1,308 named theorems;
- `sources/MANIFEST.*` now covers 410 files;
- `m2b-statistics.tex` carries both new totals.

Every other generated file was already current: FAULTS.md, all M3 data and
Lean, and every M2-generated Lean file. The refactored M2 generator therefore
reproduces main's M2 output byte for byte.

**Gate results.**
- Clean `lake build`: exit 0, 70 jobs.
- Proof escapes: 0 forbidden; 0 / 0 / 0 `sorry` / `admit` / `native_decide`.
- Axiom audit: all 1,308 named theorems pass. Each depends only on a subset of
  `propext`, `Classical.choice` and `Quot.sound`. This includes main's
  `section52_ab_full_document_coverage` and the 609 M3 theorems.
- Fault catalogue: 96 = 62 M1–M2e + 34 M3.
- Reproducibility: PASS.
- PDF: 11 pages, every page rendered at 110 DPI and visually inspected
  (`verification/pdf-review.md`).

The pre-merge verification at `cb6a9ab` (69 jobs, 1,289 theorems) is
superseded by this one.
