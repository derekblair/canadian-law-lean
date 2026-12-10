# MILESTONE 13 — M2b verified release

Fresh offline release gate: **PASS**, exit 0. Verified UTC: 2026-12-10T00:30:51.302130+00:00.
Clean `lake build`: **58 jobs, exit 0**. Zero forbidden proof escapes.
All 680 named theorem axiom readouts use only subsets of `propext`,
`Classical.choice`, and `Quot.sound`. Reproducibility: PASS.

All nine follow-up verdicts are in `M2B-COVERAGE.md`: eight closed, Manitoba pending.
The exact-subset theorem explicitly covers scheduled rows 1 and 3–30, excludes row 2,
checks M1 and closed roots, and traces every joined node to that scope.
No full section 52(2)(b) coverage or exhaustive legal-transcription theorem is claimed.

Final counts: 2,513 nodes; 1,104 reference occurrences; 1,651 edges; 367 typed external
occurrences including 13 pending mentions. All 53 original pending mentions:
42 resolved, 11 individually fault-reported. Fifty catalogue findings are distinct
from occurrence-level faults. All 121 raw source hashes verify.

The 8-page preprint compiled cached-only. All final page renders match the
visually reviewed final-source preview. PDF SHA-256:
`9101231f1edfd5c0d048224d1ffb4b044748f3df83b571828dd860818b9f50c9`.

Evidence: `verification/result.json`, build/axiom/paper logs, PDF review,
M2b preservation record, and author-team source/reference reviews. The earlier
interrupted attempt is not counted as a passing build. This milestone seals
implementation and verification; the final DONE token follows as paperwork.
