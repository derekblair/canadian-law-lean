# DONE — canadian-law-m2c

**Authorized pending-source delivery: PASS. Manitoba Act, 1870 remains PENDING.**
No Manitoba provision nodes were admitted. Full section 52(2)(a) + (b) coverage
is **not claimed**; the existing exact-subset theorem and its scope are preserved.

The exact missing source is the actual pre-repeal wording of **RSC 1927,
c. 124, ss. 19–20**. The contemporary concordance establishes the mapping from
RSC 1906, c. 99, ss. 21–22 but does not reproduce the successor text. The
current bilingual repeal-marker XML and the 1978 extract of ss. 5–17 do not
supply those words. Checked public source routes and their concrete outcomes
are recorded in `BLOCKED.md`, `M2C-SOURCE-REVIEW.md`,
`data/m2c/revision-chain.md`, and `data/m2c/provincial-1927-search.md`.

The audit substantially narrows the inherited source gap. It pins and reviews
the 1886/1906 dispositions, direct bilingual 1875/1877 federal changes and the
1875 commencement record, authentic French 1876 provincial legislation,
provincial successors, and 1927 concordance evidence. Qualified constitutional
retention is distinguished from ordinary statutory repeal. The terminal repeal
evidence actually obtained is official bilingual successor XML; a separate
original annual 1992 enactment is not claimed as pinned. The 59-coordinate
historical research census and reviewed bilingual transcription remain source
artifacts, not formal provision nodes. Zero emitted Manitoba nodes does not
mean zero surviving law.

| Required result | Verified value |
|---|---|
| Manitoba verdict | Pending schedule row 2; 0 admitted nodes |
| Fresh clean build | `lake clean`, then `lake build`: exit 0, 58 jobs |
| Toolchain | Lean 4.35.0, core only; no external Lean packages or installs |
| Sorry / admit / native_decide | 0 / 0 / 0 |
| Other forbidden proof escapes | 0 |
| Named theorems audited | 680 |
| Axiom result | Every dependency is a subset of `propext`, `Classical.choice`, `Quot.sound` |
| Frozen schedule inventory | 30 rows: 1 M1 + 28 closed additions + 1 pending |
| Included document identities | 31, including the other two M1 Acts |
| Nodes | 2,513 = 889 M1 + 1,624 scheduled; unchanged from main |
| Joined references | 1,104 resolved occurrences; 1,651 checked target edges |
| Retained external mentions | 367, including 13 pending-document mentions |
| M2c retained-mention audit | All 13 individually re-reported; includes all 11 inherited from M2 |
| Original 53 pending mentions | 42 previously resolved; 11 remain individually fault-reported |
| Fault catalogue | 55 = 21 M1 + 16 M2 + 13 M2b + 5 M2c; occurrence faults counted separately |
| Raw source files verified | 247, including 126 new M2c files, with URL, retrieval time and SHA-256 |
| PDF | Compiled cached-only; 9 pages; all final renders match visually inspected pages |
| Reproducibility and preservation | PASS; M1 corpus/references, scheduled nodes and joined internal edges preserved |

Completeness theorem:
`CanadianLaw.ScheduledCoverage.section52_ab_exact_closed_subset_coverage`.
Its exact scope is **schedule rows 1 and 3–30, with row 2 pending**, together
with the M1 section 52(2)(a) roots. It checks the included roots, every joined
node's provenance to the declared included scope, and the absence of nodes for
the pending identity. Its actual axiom dependencies are `propext`,
`Classical.choice`, and `Quot.sound`. No full-coverage theorem was introduced.

Every retained mention is matched by exact source coordinate, quotation and
span in `M2C-MENTION-REVIEW.md`. The historical recital of Manitoba section 30
is not used to assign that provision a current repeal status. The kernel checks
structure, recorded references and stated arithmetic; interpretation and source
closure remain human. No exhaustive natural-language extraction, present
boundary geometry, individual land entitlement or independent external legal
certification is claimed.

The final source integration review is `M2C-INTEGRATION-REVIEW.md`; the
per-provision research ledger is `M2C-PROVISION-INVENTORY.md`. The exact blocker
is `BLOCKED.md`. Earlier M1/M2 source gates remain historical records in
`data/m2c/prior-source-gates.md`.

Branch: `canadian-law-m2c`.
Branch head hash when implementation and verification were sealed:
`e8c15f8bae1e9fb206625d154e31fe5e58c2a733`.
This DONE token is committed afterwards as paperwork only; it does not change
verified code, data or PDF. Milestones 14–16 were committed and pushed.

Verified UTC: 2026-12-10T01:55:03.222492+00:00.
PDF SHA-256: `4ede7fad2c9e97ff10b9577493827296d6f638eb89beaedaaa2fc03fd591990b`.
Evidence: `verification/result.json`, `verification/build.log`,
`verification/axioms.log`, `verification/pdf-review.md`,
`verification/m2c-preservation.json`, and
`verification/m2c-final-reproduction.json`.
The earlier SIGTERM 143 attempt is recorded separately in
`verification/m2c-interrupted-build.json` and is not counted as success.
The final persistent run completed the entire fresh release gate with exit 0.
