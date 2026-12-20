# M3 tranche-4 PDF review

The cached-only Tectonic compilation of this branch (draft PR #11, tranche-4
lane) contains **18 pages**; tranche 3's had 15, tranche 2's 13, tranche 1's 11.

## What changed

- A tranche-4 section (Parts VIII and VIII.1) follows the tranche-3 section;
  the faults section is now section 10 and reproducibility section 11.
- The abstract states tranche 4; the faults paragraph states its findings.
- The tranche-2 section states the eleven ambiguous uses of “evidence” that
  the scope rule of this branch brings to section 136 (a new macro per
  homonym: 2 of “counsel”, 11 of “evidence”), 29 self-uses and 5
  defined-but-unused term nodes; the tranche-3 section states 507 ungoverned
  uses. All from the generated macros (`tools/m3_report.py`).
- The tranche-4 section ends with what the scope rule corrects in tranches 2
  and 3 (`DONE-canadian-law-m3t4.md`).
- The reproducibility section no longer says that
  `verification/result.json` holds this head's results: it states the release
  gate as a requirement over 11,555 named theorems, records that the gate's last completed run at a
  released head is what `verification/` holds, and names
  `tools/layer_audit.py` as the audit a lane that cannot hold the library can
  run.

## Inspection

- All 18 pages were rendered at 110 DPI (`pdftoppm`) and viewed at 80
  DPI. No clipping, overlap, missing glyph or broken reference on any page.
  Pages 1 and 11–18 carry the changed text; pages 2–10 and 12 carry the text
  of the released PDF with page breaks moved by the added lines of the
  abstract.
- The TeX log has no overfull, underfull, undefined-reference or
  missing-character warning; no rewording was needed.

Built with `bash tools/build_paper.sh` (Tectonic, `--only-cached`), not by
`tools/verify.py`. The PDF embeds its creation time, so every rebuild of the
same text has a new SHA-256; the page renders identify the content, and a gate
run records its own build's SHA-256 in `verification/result.json`.

`verification/result.json` is still the tranche-3 gate's (`734fcbd`, a PASS
on bakkie at 7,185 named theorems): the gate script runs only where
`lake build` may use the machine.

This is author-team review, not external legal certification. Earlier
inspections are in this file's history.

Final PDF SHA-256: `2fea70a7c03ad426a5a956a50153ed673c9b55e6bec903613b06dd50f6add875`.
Inspected UTC: `2026-12-20T19:31:24+00:00`.
