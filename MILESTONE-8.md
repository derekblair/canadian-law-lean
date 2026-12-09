# M2 milestone8 — proved closed subset and release gate

Verdict: PASS for the authorized closed subset. Full schedule coverage remains
explicitly unmet for nine pending documents, with exact links in PIN-MANIFEST-M2.md.

- Inventory:30 scheduled documents; one in M1,20 additional closed,9 pending.
- Included:23 document identities,1,087 nodes (889 M1 +198 M2).
- References:659 occurrences,813 checked edges;142 M1 external occurrences
  promoted;166 retained external mentions, including53 pending-document mentions.
- Every edge checks its target's identity, language, status and territorial qualification.
- Coverage theorem: `CanadianLaw.ScheduledCoverage.section52_ab_closed_subset_coverage`.
- Semantic slice: source-linked age75 retirement boundary and historical1975 Senate arithmetic.
- Fault catalogue:37 entries (21 M1 +16 M2), with finite marked-target details.

Release evidence: `python3 tools/verify.py` completed at2026-12-09T23:13:50.753028+00:00.
Fresh `lake clean`/`lake build` exit0;441 public theorem axiom readouts; zero
forbidden proof escapes/placeholders; only subsets of propext/Classical.choice/Quot.sound.
Regeneration,54 source hashes and occurrence spans passed. M1 corpus/reference JSON
remains byte-for-byte unchanged. The paper's final verification prose was then updated
and recompiled; Lean sources and data were unchanged after the clean build.

Final PDF: seven pages, all visually inspected; SHA-256 `e409712aea944d4c936607973550275f33ed896dd9c78945d0af7b77424c8214`.
Detailed evidence is in verification/result.json, build.log, axioms.log and pdf-review.md.
Draft PR: https://github.com/derekblair/canadian-law-lean/pull/2.
