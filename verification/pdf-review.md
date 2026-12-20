# M3 tranche-3 PDF review

The cached-only Tectonic compilation of this branch (draft PR #9, resume lane)
contains **15 pages**; tranche 2's had 13, tranche 1's 11.

## What changed

- A tranche-3 section (Parts V, VI and VII) follows the tranche-2 section; the
  faults section is now section 9 and reproducibility section 10.
- The abstract states tranche 3; the faults paragraph states its findings.
- The tranche-2 section carries its corrected counts from the generated
  macros: building tranche 3 corrects the tranche-2 citation and definition
  data, and two tranche-2 modules are regenerated (see `DONE-canadian-law-m3t3.md`).
- The reproducibility section states the release gate as a requirement over
  7,185 named theorems; the gate was not run in this lane (the M2 layer does
  not fit its memory limit).

## Inspection

- All 15 pages were rendered at 110 DPI (`pdftoppm`) and viewed at 80
  DPI. No clipping, overlap, missing glyph or broken reference on any page.
  Pages 1 and 9–15 carry the changed text; pages 2–8 carry the text of the
  released PDF with page breaks moved by the two added lines of the abstract.
- One underfull hbox in the tranche-3 section was removed by rewording; the
  TeX log has no overfull, underfull, undefined-reference or
  missing-character warnings.

Built with `bash tools/build_paper.sh` (Tectonic, `--only-cached`), not by
`tools/verify.py`. The PDF embeds its creation time, so every rebuild of the
same text has a new SHA-256; the page renders identify the content, and a gate
run records its own build's SHA-256 in `verification/result.json`.

`verification/result.json` is still the tranche-1 gate's: the gate script runs
only where `lake build` may use the machine.

This is author-team review, not external legal certification. Earlier
inspections are in this file's history.

Final PDF SHA-256: `25d0b43d2121ffc8cada5348b129018e01d500fc2b0eedd6c4a5a0f3382a6f8e`.
Inspected UTC: `2026-12-19T14:07:13+00:00`.
