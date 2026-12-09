# DONE — canadian-law-m2

Authorized M2 closed-subset verdict: **PASS**.
Full s.52(2)(b) schedule coverage: **NOT CLAIMED — nine documents pending**.
Release gate: **PASS**. Source-method authorization: BOSSMAN steer,2026-12-09 ~14:57 PST.

| Required result | Verified value |
|---|---|
| Fresh clean build exit code |0 (`lake clean`, then `lake build`;45 jobs) |
| Sorry / admit / native_decide |0 /0 /0 |
| Other forbidden proof escapes |0 |
| Public named theorems audited |441 |
| Axiom result |Only subsets of `propext`, `Classical.choice`, `Quot.sound` |
| Frozen schedule documents |30:1 M1 +20 additional closed +9 pending |
| Included document identities |23, counting the other two M1 Acts |
| Provision/version and structural nodes |1,087 =889 M1 +198 M2 |
| M2 language nodes |155 English;43 French |
| M2 status classifications |151 inForce;29 repealed;18 spent (source-specific editorial classifications) |
| Joined references |659 occurrences;813 checked target edges |
| M1 external mentions promoted |142 |
| Retained external/pending mentions |166, including53 pending-document mentions |
| Fault catalogue entries |37 =21 M1 +16 M2 |
| Raw source files verified |54 |
| Paper PDF |Compiled cached-only;7 pages; every page visually inspected |
| Reproducibility |PASS; M1 corpus/reference JSON unchanged |

Completeness theorem: `CanadianLaw.ScheduledCoverage.section52_ab_closed_subset_coverage`.
It proves M1 and closed scheduled roots are present, every joined node traces to an included
document, and pending identities contribute no nodes. It does not prove exhaustive legal
transcription or the correctness/exhaustiveness of the external amendment audit.

Every internal edge checks identity, language, status and territorial qualification.
The semantic slice links retirement age75 and historical1975 Senate arithmetic to literal
source clauses. Historical numbers and Canada-only repeals retain their qualifications.

## All pending documents

| Schedule row | Document |
|---:|---|
| 2 | Manitoba Act, 1870 |
| 3 | Rupert’s Land and North-Western Territory Order |
| 4 | British Columbia Terms of Union |
| 6 | Prince Edward Island Terms of Union |
| 10 | Canada (Ontario Boundary) Act, 1889 |
| 12 | Alberta Act |
| 13 | Saskatchewan Act |
| 16 | Constitution Act, 1930 |
| 21 | Newfoundland Act |

Exact missing links and individual source chains: `PIN-MANIFEST-M2.md` and `data/m2-inventory.json`.
Independent source review: `M2-SOURCE-REVIEW.md`. Reference/status details: `M2-REFERENCE-REVIEW.md` and `M2-FAULT-DETAILS.md`.

## Sealed verification and branch

Branch: `canadian-law-m2`.
Branch head hash when the implementation and verification were sealed: `21b832bd7fd4f723655e895b5c9febb85b360caf`.
This final token is committed afterwards as paperwork only; it does not alter verified code, data or PDF.
Draft PR: https://github.com/derekblair/canadian-law-lean/pull/2.
Verified UTC: 2026-12-09T23:13:50.753028+00:00.
PDF SHA-256: `e409712aea944d4c936607973550275f33ed896dd9c78945d0af7b77424c8214`.
Evidence: `verification/result.json`, `verification/build.log`, `verification/axioms.log`, `verification/pdf-review.md`.
