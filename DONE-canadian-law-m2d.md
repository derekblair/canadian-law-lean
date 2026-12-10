# DONE — canadian-law-m2d

**Source acquisition: BLOCKED. Unchanged-corpus verification: PASS.**

The actual pre-repeal wording of **RSC 1927 c.124 ss.19–20 was not acquired**.
Manitoba Act, 1870 remains pending. Tasks 2–3 were conditional on that text;
no Manitoba nodes or full-coverage theorem were added. The target was not
weakened and no words were reconstructed from the 1906 text or revision tables.

The useful new primary source is the
[1927 volume V index](https://books.google.com/books?id=XNQuAAAAIAAJ&pg=PA4782),
Google page PA4782, **printed Index p.230**. Its retained, visually checked
image identifies *Manitoba Supplementary Provisions*, c.124, at **volume III,
chapter beginning printed p.2731**, with entries for confirmation of grant
(s.19) and claim to grant (s.20). It is navigation evidence only. The actual
clauses and the required main-volume TOC/chapter context remain unpinned.

The five required archival routes and supplemental court/HeinOnline checks
are documented in `M2D-SOURCE-REVIEW.md` and `data/m2d/`. Exact URLs, retrieval
times, bytes and SHA256 values accompany all raw responses. Public catalogue
search errors were investigated rather than treated as absence: Canadiana's
ignored query parameter and French Unicode mismatch were reconciled. No
global claim that the volume is unavailable is made. The concrete handoff is
`BLOCKED.md`.

| Required result | Verified value |
|---|---|
| Actual ss.19–20 text acquired | **No**; index locator only |
| Manitoba verdict | Pending schedule row 2; 0 admitted nodes |
| Clean-slate build | `lake clean`, then `lake build`: exit 0, 58 jobs |
| Toolchain | Installed Lean 4.35.0, core only; no installs or external Lean packages |
| Sorry / admit / native_decide | 0 / 0 / 0 |
| Other forbidden proof escapes | 0 |
| Named theorems audited | 680 |
| Axiom result | All dependencies are subsets of `propext`, `Classical.choice`, `Quot.sound` |
| Headline theorem axioms | Exactly `propext`, `Classical.choice`, `Quot.sound` |
| Schedule inventory | 30 rows: 1 M1, 28 closed additions, 1 pending |
| Included document identities | 31, including the two other M1 Acts |
| Provision nodes | 2,513 = 889 M1 + 1,624 scheduled; unchanged |
| Joined references | 1,104 resolved occurrences; 1,651 checked target edges |
| Retained external mentions | 367, including all 13 individually reported pending-document mentions |
| Fault catalogue | 55; unchanged, with the existing exact source gap still open |
| Raw-source integrity | 340 files verified, including 93 new M2d responses |
| Baseline preservation | 167 inherited formal/data/derived/paper files byte-identical to main baseline |
| PDF status | Existing 9-page PDF and TeX unchanged; no new compilation or full-coverage paper claim |

Completeness theorem retained:
`CanadianLaw.ScheduledCoverage.section52_ab_exact_closed_subset_coverage`.
Its exact scope remains **schedule rows 1 and 3–30, with row 2 pending**, plus
the M1 section 52(2)(a) roots. It checks the included roots, node provenance
to that declared scope, and absence of nodes for the pending identity. It is
not full section 52(2)(a)+(b) coverage. All retained mentions remain accounted
for in `M2C-MENTION-REVIEW.md`.

The kernel checks structure, recorded references and arithmetic;
interpretation and source closure remain human. This delivery supplies no
new current-boundary geometry, individual land entitlement, exhaustive
natural-language extraction or external legal certification.

Verification evidence is in `verification/m2d/result.json`, `exit-status.txt`,
`build.log`, `axioms.log`, `source-manifest.log` and `pdfinfo.log`. The initial
build's exit 143 and premature axiom attempt are separately retained and are
not counted as success. The successful persistent run completed at
`2026-12-10T03:07:42.522809+00:00`. Internal source review is `M2D-REVIEW.md`.

PDF SHA256:
`4ede7fad2c9e97ff10b9577493827296d6f638eb89beaedaaa2fc03fd591990b`.

Branch: `canadian-law-m2d`.
Branch head when evidence and verification were sealed:
**`cdfafa5f99d9802365727c2c19e950257ca52360`**.
Milestone 17 (`204cf95`, source research) and milestone 18 (`cdfafa5`, verified
blocker) were committed and pushed. This DONE token is committed afterwards
as paperwork only; it changes no verified formal data, source bytes or PDF.
The final chat handoff reports the resulting branch head including this token.
