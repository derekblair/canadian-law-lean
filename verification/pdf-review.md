# M3 tranche-1 final PDF review

The final cached-only Tectonic compilation, built by `tools/verify.py` after
main (M2e) was merged in, contains **11 pages**. All pages were rendered at
110 DPI and visually inspected by the integrating author. The inspected PDF is
the released one: its SHA-256 equals the value recorded in
`verification/result.json`.

Checked on the renders:
- the abstract's M2e sentences, followed by its M3 sentence;
- the section 5 heading, now "M2: scheduled documents and full document coverage";
- the M2e scope table, with 0 pending, and the Manitoba paragraphs;
- section 6 (M3 tranche 1) with its cross-reference and definition-graph lists;
- the fault summary: the M1–M2e total is 62, and M3 adds 34;
- the trust-boundary statement for all 1,308 named theorems;
- the references, including the two Criminal Code snapshots.

No clipping, overlap, missing glyphs or unreadable tables were found, and no
layout adjustment was needed. The TeX log has no overfull, underfull,
undefined-reference or missing-character warnings. Existing system Fontconfig
warnings did not affect compilation or rendering.

One style observation is left as is: section 6 and references [3]–[4] write
dates in ISO form (2026-12-10), while the rest of the paper uses day–month–year.

This is author-team review, not external legal certification. The M2e review of
the previous 9-page PDF is in this file's history.

Final PDF SHA-256: `cb8075a1dbd12b490731bcee38c30c01bb87ec59eb9e7ed0874976a1bc4c6eb6`.
Verified UTC: 2026-12-10T10:11:18.566464+00:00.
Per-page render hashes: `verification/pdf-review.json`.
