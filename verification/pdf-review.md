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
  Pages 1, 11 and 13–17 carry new or changed text. Page 18 carries the end of
  the bibliography, which only moved. Pages 2–10 and 12 carry the text of the
  released PDF with page breaks moved by the added lines of the abstract.
- The TeX log has no overfull, underfull, undefined-reference or
  missing-character warning; no rewording was needed.

The PDF inspected was built with `bash tools/build_paper.sh` (Tectonic,
`--only-cached`). The PDF now committed is the one the release gate built on
bakkie on 2026-12-22, in the run recorded as the gate of record for this branch
(`REVIEW-criminal-code-tranche4.md`). The PDF embeds its creation time, so every
rebuild of the same text has a new SHA-256; the page renders identify the
content. The two files differ only in the creation date and the file ID derived
from it, their extracted text is the same, and the 18 page renders of the
gate-built PDF at 110 DPI are byte-identical to the `page_png_sha256` recorded
at inspection (`pdf-review.json`). The inspection therefore stands for it; no
page was viewed again.

`verification/result.json` is that gate run's, at `02aa374`: 11,555 named
theorems, and `pdf_sha256` is that of the committed PDF.

This is author-team review, not external legal certification. Earlier
inspections are in this file's history.

Final PDF SHA-256: `98ce9bcdfa3e79abf04f86b6e418d135dc105d85ee3ec6e3513afaf201bded20`.
Inspected PDF SHA-256: `2fea70a7c03ad426a5a956a50153ed673c9b55e6bec903613b06dd50f6add875`.
Inspected UTC: `2026-12-20T19:31:24+00:00`.
