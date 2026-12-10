# Milestone 21 — M2e integration: Manitoba Act, 1870 closed

**Schedule row 2 is closed. No schedule row remains pending, and the headline
theorem is now `CanadianLaw.ScheduledCoverage.section52_ab_full_document_coverage`.**
Milestone 20 established the missing link (RSC 1927 c. 124 ss. 19–20 =
RSC 1906 c. 99 ss. 21–22). This milestone admits the Act.

- **Generator:** `tools/m2e_manitoba.py` refuses to run unless
  `data/m2e/continuity.json` records ss. 19–20 as established. It applies
  `data/m2e/manitoba-decisions.json` to the M2c research ledger and writes
  `data/m2e/manitoba.json`, which replaces the pending M2c record for row 2
  through the new `m2e` stage in `tools/scheduled_packages.py`.
- **Nodes:** 120 DERIVED nodes, 60 English and 60 French: the Act root, the
  long title, the preamble, 36 sections and 21 numbered clauses. Every text
  comes from a reviewed witness:
  - the M2c reviewed bilingual RSC 1985 base;
  - the CA1982 Schedule item 2 nodes in M1, for the long title and the repeal
    of s. 20;
  - new visual transcriptions of the 1877 c. 6 boundary description (English
    pp. 32–33, French pp. 33–35), spliced into s. 1.
- **Statuses** (per language): 49 inForce, 8 spent (ss. 10–13, 16, 17(4), 18,
  27) and 3 repealed (ss. 20, 35, 36). Every node records its basis. M2c's final
  statuses are kept. The one new spent label is s. 27, on its express
  three-year term.
- **1877 checks:**
  - The English was compared with a local OCR: 10 replace, 0 delete and
    10 insert disagreements, all OCR noise confirmed on the images.
  - No French OCR model is installed, so the French was checked against the
    English: both descriptions name the same 134 numerals, ordinals and
    directions, in the same order.
- **Corpus:** 2,633 joined nodes (889 M1 + 1,744 scheduled) across 32 document
  identities; 29 closed additions and 0 pending. All 1,624 earlier scheduled
  nodes are byte-identical and in the same order.
- **References:** 1,166 occurrences and 1,715 checked target edges. 192 M1
  external mentions are now promoted: 8 more, the English and French mentions
  in CA1982 Schedule item 2 (four per language, one of which names s. 20). 355 typed
  external mentions remain, none to a pending document. All 53 original M2
  pending occurrences and all 13 retained Manitoba-related mentions resolve.
  Reviewed rules in the decisions file resolve Manitoba's own explicit
  references, such as CA1867 ss. 146 and 51, the Rupert's Land Order and the
  Hudson's Bay Company surrender.
- **Faults:** M2E-F001 to M2E-F007 added, making 62 catalogue findings.
  M2C-F005 is marked resolved, and the entries that described Manitoba as
  pending carry M2e follow-ups.
- **Paper:** the abstract, the scope table (a new M2e row) and the Manitoba
  section are updated, and the coverage theorem is described for zero pending
  rows. Fault counts are generated, including `\ContinuityFaults`. The report
  now counts closures by the stage that supplied them (`package_owners()`), so
  M2b keeps its 8 closures and M2e has 1.
- **Docs:** README, CONTENTS (new Manitoba evidence table) and
  `M2E-SOURCE-REVIEW.md` (new Integration section). `BLOCKED.md` is marked
  resolved and kept as the M2d record.

## Verification

`python3 tools/verify.py` passed (`verification/result.json`, verified
2026-12-10T09:06:15Z):

| Check | Result |
|---|---|
| Regeneration | Every generator re-run; no generated file was stale |
| Clean build | `lake clean`, then `lake build`: exit 0, 59 jobs |
| Toolchain | Lean 4.35.0, core only; no external Lean packages, nothing installed |
| sorry / admit / native_decide | 0 / 0 / 0 in 57 Lean files; 0 other forbidden escapes |
| Axiom audit | 699 named theorems; every dependency is within `propext`, `Classical.choice`, `Quot.sound` |
| Headline theorem axioms | `section52_ab_full_document_coverage`: exactly `propext`, `Classical.choice`, `Quot.sound` |
| Paper | Cached-only Tectonic build, 9 pages, every page visually inspected (`verification/pdf-review.md`) |
| PDF SHA-256 | `7a646b185a38b57d252f51abb77dc5658d11f07346a49c1774d6012a53326c9f` |
