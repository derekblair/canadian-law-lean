# M3 tranche-2 PDF review

The cached-only Tectonic compilation of this branch (draft PR #8) contains
**13 pages**; tranche 1's had 11. All pages were rendered at 110 DPI and
visually inspected by the lane author.

Checked on the renders:
- the abstract's tranche-2 sentences (Parts II, II.1, III and IV; 1,640 English
  and 1,549 French nodes; 2,020 internal references; 3,201 further use sites);
- section 7, "M3 tranche 2: Parts II, II.1, III and IV", with its
  cross-reference and definition-graph lists and its one-language-site
  sentence;
- the fault summary: M3 tranche 1 adds 34 findings, tranche 2 adds 120, and the
  M3 series is 154;
- section 9: the release gate is stated as a requirement over 4,406 named
  theorems. It is **not** stated as a result, because the library-wide gate has
  not been run on this branch (`DONE-canadian-law-m3t2.md` says why);
- the references, unchanged.

After that inspection, the section 9 sentences were changed from a result to a
requirement and the PDF was rebuilt. Page 12 was re-rendered and re-inspected;
pages 1–11 and 13 render identically before and after the edit (per-page PNG
hashes compared).

No clipping, overlap, missing glyphs or unreadable tables were found, and no
layout adjustment was needed. The TeX log has no overfull, underfull,
undefined-reference or missing-character warnings.

The PDF was built with `bash tools/build_paper.sh`, not by `tools/verify.py`.
`verification/result.json` is still the tranche-1 gate's and does not describe
this PDF. The lane sandbox redirects `XDG_CACHE_HOME`; the existing Tectonic
bundle cache (46 MB) was copied into it before the build, and nothing was
downloaded.

This is author-team review, not external legal certification. The tranche-1
review of the 11-page PDF is in this file's history.

Final PDF SHA-256: `3846f9982515884ad596334bbb71907819ade590e7fe3338916db81882184436`.
Inspected UTC: 2026-12-17T17:00:08.411600+00:00.
Per-page render hashes: `verification/pdf-review.json`.
