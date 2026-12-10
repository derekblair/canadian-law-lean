# DONE — canadian-law-m2b

**Authorized exact-subset delivery: PASS. Eight of the nine follow-up documents
are closed; Manitoba Act, 1870 remains pending.**
Full section 52(2)(b) coverage is **NOT CLAIMED**.

| Schedule row | Document | Verdict | Provision/version and structural nodes |
|---:|---|---|---|
| 2 | Manitoba Act, 1870 | PENDING — no nodes | 0 emitted; legal census unclosed |
| 3 | Rupert’s Land and North-Western Territory Order | CLOSED — DERIVED | 93 (93 EN / 0 FR) |
| 4 | British Columbia Terms of Union | CLOSED — DERIVED | 40 (40 EN / 0 FR) |
| 6 | Prince Edward Island Terms of Union | CLOSED — DERIVED | 45 (42 EN / 3 FR) |
| 10 | Canada (Ontario Boundary) Act, 1889 | CLOSED — DERIVED | 13 (13 EN / 0 FR) |
| 12 | Alberta Act | CLOSED — DERIVED | 138 (69 EN / 69 FR) |
| 13 | Saskatchewan Act | CLOSED — DERIVED | 138 (69 EN / 69 FR) |
| 16 | Constitution Act, 1930 | CLOSED — DERIVED | 711 (357 EN / 354 FR) |
| 21 | Newfoundland Act | CLOSED — DERIVED | 248 (233 EN / 15 FR) |

All eight closed packages are expressly DERIVED consolidations with source,
language, status and territorial qualifications. The French resource-agreement
witnesses derive from bilingual Canadian approval statutes; they do not assert
an enacted French Imperial Constitution Act, 1930. Other Imperial instruments
retain only their independently enacted French amendment slices where applicable.
Status labels remain editorial classifications, not uniform judicial conclusions.

Manitoba remains pending because the Manitoba-specific revision dispositions and
successor texts, qualified federal repeal/savings and constitutional effect, direct
1875/1877 changes, and the authentic provincial 1876 transformation chain are not
fully reconciled. General revision authorities, current successor repeal text,
provincial legislation and a labelled secondary English 1876 scan were acquired;
these do not by themselves close the remaining links. Exact findings and attempted
source paths are in `data/m2b/manitoba-followup.md`, `data/m2-inventory.json`, and
`PIN-MANIFEST-M2.md`. Zero emitted Manitoba nodes does not mean zero surviving law.

| Required result | Verified value |
|---|---|
| Fresh clean build | `lake clean`, then `lake build`: exit 0, 58 jobs |
| Sorry / admit / native_decide | 0 / 0 / 0 |
| Other forbidden proof escapes | 0 |
| Named theorems audited | 680 |
| Axiom result | Only subsets of `propext`, `Classical.choice`, `Quot.sound` |
| Frozen schedule inventory | 30 rows: 1 M1 + 28 closed additions + 1 pending |
| Included document identities | 31, including the other two M1 Acts |
| Nodes | 2,513 = 889 M1 + 198 original M2 + 1,426 M2b |
| Scheduled-node languages | 1,071 English; 553 French, under recorded authority limits |
| Scheduled-node statuses | 1,420 inForce; 31 repealed; 173 spent |
| Joined references | 1,104 occurrences; 1,651 checked target edges |
| M1 external mentions promoted | 184 |
| New scheduled-document references | 562 occurrences; 982 target edges |
| Retained external mentions | 367, including 13 pending-document mentions |
| Original 53 pending mentions | 42 resolved; 11 individually fault-reported |
| Reference candidate audit | 0 missing internal targets; 0 unclassified candidates |
| Fault catalogue | 50 = 21 M1 + 16 M2 + 13 M2b; occurrence faults counted separately |
| Raw source files verified | 121, with URL, retrieval timestamp and SHA-256 |
| PDF | Compiled cached-only, 8 pages; all final renders match visually inspected pages |
| Reproducibility | PASS; M1 files and all 198 original M2 node records preserved |

Completeness theorem:
`CanadianLaw.ScheduledCoverage.section52_ab_exact_closed_subset_coverage`.
Its statement explicitly names **closed schedule rows 1 and 3–30 and pending
row 2**. It proves section 52(2)(a) roots and the declared scheduled roots are
present, every joined node traces to the included scope, and the pending
identity contributes no nodes. The headline theorem's actual axiom dependencies
are `propext`, `Classical.choice`, and `Quot.sound`.

Every resolved edge checks source/target identity, language, recorded target
status and territorial qualification. All 53 original pending occurrences are
matched by exact source coordinate, quotation and span in `M2B-MENTION-REVIEW.md`.
The 13 current pending mentions include two additional mentions from new text.
No claim of exhaustive natural-language extraction, exhaustive legal transcription,
constitutional validity or correctness of the external source audit is made.
The M1/M2 honesty line is unchanged: interpretation remains human.

Source and author-team review: `M2B-COVERAGE.md`, the three source reviews,
`M2B-INTEGRATION-REVIEW.md`, and the linked source/mention ledgers. The final
Term/clause audit and nested-scope corrections are recorded in M2B-F013.
This is not an independent external legal certification.

Branch: `canadian-law-m2b`.
Branch head hash when implementation and verification were sealed:
`f2fdad0c9e54ebe03962c34e4368f80c5ab1106e`.
This DONE token is committed afterwards as paperwork only; it does not change
verified code, data or PDF. Milestones 10–13 were committed and pushed; earlier
M1/M2 tokens remain historical records.

Verified UTC: 2026-12-10T00:30:51.302130+00:00.
PDF SHA-256: `9101231f1edfd5c0d048224d1ffb4b044748f3df83b571828dd860818b9f50c9`.
Evidence: `verification/result.json`, `verification/build.log`,
`verification/axioms.log`, `verification/pdf-review.md`, and
`verification/m2b-preservation.json`.
The earlier SIGTERM 143 attempt is recorded separately and is not counted as
success; the final persistent run completed the entire fresh release gate.
