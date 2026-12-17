# M3 tranche-2 PDF review

The cached-only Tectonic compilation of this branch (draft PR #8) contains
**13 pages**; tranche 1's had 11.

## Crossed review (PR #8, head `1589489`)

The crossed reviewer, who did not author the tranche, changed one paragraph of
the paper and rebuilt the PDF: section 9, first paragraph, again states the
release gate as a result (the form it has on `main`), where the author lane had
stated it as a requirement because the gate had not been run. No other text
changed (`pdftotext` differs from the PR-head PDF in those sentences only).

- Both PDFs were rendered at 110 DPI. Pages 1–11 and 13 are byte-identical
  renders; only page 12 changed.
- Page 12 was inspected on its render: the edited paragraph is set without
  clipping, overlap or missing glyphs, and the references that follow it are
  unchanged.
- The PR-head PDF (SHA-256 `568758ba…`, rebuilt by the gate run on bakkie)
  renders identically on all 13 pages to the PDF the author lane inspected
  (SHA-256 `3846f998…`), so the author's page-by-page inspection stands for the
  unchanged pages.
- The TeX log has no overfull, underfull, undefined-reference or
  missing-character warnings.

Built with `bash tools/build_paper.sh` (Tectonic 0.17.0, `--only-cached`), not
by `tools/verify.py`. The PDF embeds its creation time, so every rebuild of the
same text has a new SHA-256; the page renders identify the content, and a gate
run records its own build's SHA-256 in `verification/result.json`.

`verification/result.json` is still the tranche-1 gate's: the gate script
could not run to completion at the PR head (see
`REVIEW-criminal-code-tranche2.md`); the repair is committed and the gate is to
be run once more where `lake build` may use the machine.

This is author-team review plus crossed review, not external legal
certification. Earlier inspections are in this file's history.

Final PDF SHA-256: `1942bb49687d9462b4f407ec4f5335f594ef50e7520aaa6b1791056d361e1bee`.
Inspected UTC: 2026-12-17T20:36:00+00:00.
Per-page render hashes: `verification/pdf-review.json`.

## Author-lane inspection (PDF `3846f998…`, before the crossed review)

The lane author inspected all 13 pages at 110 DPI: the abstract's tranche-2
sentences; section 7 with its cross-reference and definition-graph lists; the
fault summary (tranche 1 adds 34 findings, tranche 2 adds 120, the M3 series is
154); and section 9, then a requirement over 4,406 named theorems. After that
inspection the section 9 sentences were changed to a requirement, and page 12
was re-rendered and re-inspected. No layout adjustment was needed. The lane
sandbox redirects `XDG_CACHE_HOME`; the existing Tectonic bundle cache (46 MB)
was copied into it, and nothing was downloaded.
