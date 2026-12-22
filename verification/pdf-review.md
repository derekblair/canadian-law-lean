# M3 tranche-5 PDF review

The cached-only Tectonic compilation of this branch (draft PR #13, tranche-5
lane) contains **21 pages**; the released PDF, tranche 4's, has 18.

## What changed

- A tranche-5 section (Parts IX to XIII) follows the tranche-4 section; the
  faults section is now section 11 and reproducibility section 12.
- The abstract states tranche 5; the faults paragraph states its findings and the
  three later ones on tranches 2 and 4.
- The sections on tranches 1 to 4 state the present counts, from the generated
  macros (`tools/m3_report.py`): the definition index has 529 sites, and tranches
  2 and 4 gain “passport” and “document”. The tranche-4 section also states its 42
  uses that resolve to a repealed definition.
- Two older sentences are corrected. The tranche-3 section gave tranche 2's
  present number of term nodes as “four more than at its release”, which stopped
  being true with this branch: it now says only that tranche 3 added four. The
  tranche-4 section said that the tranche-1 data was unchanged; its whole-Code
  index had changed, as finding F3 of the crossed review says of the other records.

## Inspection

- Every page was rendered and viewed at 110 DPI. Pages 1, 8 and 10-19 carry new or changed text; the others carry the text of the released 18-page PDF with moved page breaks. Pages 13 and 16 were viewed again after one sentence on each was corrected; the other 19 renders did not change.
- No clipping, overlap, missing glyph or broken reference on any page. The TeX
  log has no overfull, underfull, undefined-reference or missing-character
  warning.

The PDF was built with `bash tools/build_paper.sh` (Tectonic, `--only-cached`).
It embeds its creation time, so a rebuild of the same text has another SHA-256;
the page renders in `pdf-review.json` identify the content.

`verification/result.json` is not this head's. It is that of the last gate run
(`1608bbe`, 11,555 named theorems), and its `pdf_sha256` is that of the released
PDF. This branch states 16,608 named theorems.

This is author-team review, not external legal certification. Earlier
inspections are in this file's history.

Final PDF SHA-256: `b98ab09a2549d9cec7cf30eb409fdd0dd8a1c375d7a513aa171eb6901e7ceeab`.
Inspected UTC: `2026-12-22T20:04:27+00:00`.
