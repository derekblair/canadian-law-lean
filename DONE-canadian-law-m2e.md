# DONE — canadian-law-m2e

**RSC 1906 c. 99 acquired: YES. Continuity of RSC 1927 c. 124 ss. 19–20:
ESTABLISHED. Manitoba Act, 1870: CLOSED. Full section 52(2)(a)+(b) document
coverage: PROVED.**

## Source

RSC 1906, vol. II, c. 99, *An Act respecting the Province of Manitoba*,
pp. 1761–1769, from Internet Archive item `revisedstatuteso02cana` (UCLA copy).
- Every page image of the chapter is pinned under `sources/m2e/rsc1906/`, with
  the blank leaves and the first page of c. 100 that bound it. Each pin records
  its URL, final URL, retrieval time (2026-12-10 UTC), bytes and SHA-256
  (`data/m2e/attempts.json`).
- The volume's djvu text is pinned as a finding aid only.

The 1927 chapter was read directly, not inferred from 1906:
- RSC 1927 c. 124 in full, from the King's Printer's *British North America
  Act and Amendments 1867–1943* (IA `31761117269662`, pp. 224–231). The 1948
  edition (IA `31761117269688`) is printed from the same setting.
- The actual 1927 print of ss. 5–17, from the 1978 photographic facsimile
  pinned in M2b.

All three witnesses were transcribed from the page images (`data/m2e/text/`).

## Continuity verdict

**Established.** The wording of RSC 1927 c. 124 ss. 19–20, from the 1927
revision until the repeal by 1992, c. 1, s. 146, is the wording of RSC 1906
c. 99 ss. 21–22, with 0 text and 0 marginal-note differences.

- **Qualification:** the 1927 print of ss. 19–20 itself was not seen. Their
  wording rests on the reprint, whose fidelity was measured against the actual
  1927 print of ss. 5–17 (1,694 words): no wording deviation, one silently
  corrected misspelling and one added comma.
- **Elsewhere in the chapter:** the 1927 text of 16 of the 34 sections differs
  from 1906, so continuity is shown section by section, not inferred from
  renumbering.
- **Evidence:** `data/m2e/continuity.md`, `M2E-SOURCE-REVIEW.md`, M2E-F001 and
  M2E-F002.

## Manitoba Act, 1870 (schedule row 2)

Closed as a DERIVED consolidation of **120 nodes (60 English, 60 French)**:
the Act root, the long title, the preamble, 36 sections and 21 numbered clauses.

- **Base text:** M2c's reviewed bilingual RSC 1985 base.
- **Changes applied:**
  - the 1877 c. 6 boundary description in s. 1, newly transcribed in both
    languages;
  - the CA1982 long title and the repeal of s. 20, from the M1 nodes;
  - repeal markers for ss. 35 (1875) and 36 (1886 revision).
- **Statuses per language:** 49 inForce, 8 spent and 3 repealed. Each node
  records its basis under the M2c status principle, and M2c's final statuses
  are kept.
- **Not asserted:** any present boundary, title or entitlement.
- **Generator and decisions:** `tools/m2e_manitoba.py`,
  `data/m2e/manitoba-decisions.json`.

## Results

| Required result | Verified value |
|---|---|
| 1906 text acquired | **Yes**: RSC 1906 c. 99, IA `revisedstatuteso02cana`, pp. 1761–1769, pinned with URL, retrieval time and SHA-256 |
| Continuity verdict | **Established** for 1927 ss. 19–20 = 1906 ss. 21–22, with the reprint qualification above |
| Manitoba verdict | **Closed**: row 2, 120 nodes |
| Clean-slate build | `lake clean`, then `lake build`: **exit 0**, 59 jobs |
| Toolchain | Lean 4.35.0, core only; no external Lean packages; nothing installed |
| sorry / admit / native_decide | **0 / 0 / 0** in 57 Lean files; 0 other forbidden proof escapes |
| Named theorems audited | 699 |
| Axiom result | **PASS**: every dependency is within `propext`, `Classical.choice`, `Quot.sound` |
| Headline theorem axioms | Exactly `propext`, `Classical.choice`, `Quot.sound` |
| Schedule inventory | 30 rows: 1 M1, 29 closed additions, **0 pending** |
| Included document identities | 32, including the two other M1 Acts |
| Provision nodes | 2,633 = 889 M1 + 1,744 scheduled. The 1,624 earlier scheduled nodes are byte-identical and in the same order |
| Joined references | 1,166 resolved occurrences; 1,715 checked target edges; 192 promoted M1 mentions |
| External mentions | 355, none to a pending document |
| Retained mentions | All 53 original M2 pending occurrences and all 13 M2c Manitoba-related mentions resolve |
| Fault catalogue | 62 = 21 M1 + 16 M2 + 13 M2b + 5 M2c + 7 M2e |
| Raw sources verified | 404 files |
| Reproducibility | PASS: every generator re-run by `tools/verify.py`; no generated file was stale |
| PDF | Cached-only Tectonic build; 9 pages; every page rendered at 110 DPI and visually inspected (`verification/pdf-review.md`) |

## Completeness theorem

**`CanadianLaw.ScheduledCoverage.section52_ab_full_document_coverage`.**
It states, in one conjunction, that:

1. the schedule rows are exactly 1–30;
2. the section 52(2)(a) Acts (Canada Act 1982, Constitution Act, 1982) have
   English root nodes;
3. every scheduled document has an English root node;
4. every node of the joined corpus belongs to the M1 Acts or a scheduled
   document;
5. the pending list is empty.

It replaces the exact-subset theorem, which applied only while a row was
pending. Its scope is document identity. Exhaustive legal transcription, the
correctness of the external source-chain audit, status classification and
interpretation remain human judgments, as stated in the theorem's docstring
and in the paper.

## Evidence and history

- **Release evidence:** `verification/result.json` (verified
  2026-12-10T09:06:15.355159+00:00), `build.log`, `clean.log`, `axioms.log`,
  `paper-build.log`, `pdfinfo.log`, `pdf-review.md` and `pdf-review.json`.
- **Narrative:** `M2E-SOURCE-REVIEW.md` (sources, transcription, verdict and
  integration) and FAULTS.md M2E-F001 to M2E-F007.
- **Earlier records:** M2c's pending delivery and M2d's blocker remain
  historical. `BLOCKED.md` is marked resolved.

PDF SHA-256: `7a646b185a38b57d252f51abb77dc5658d11f07346a49c1774d6012a53326c9f`.

Branch: `canadian-law-m2e`.
Branch head when implementation and verification were sealed:
**`8372a6b911fb21d5ef8de47a6e33cc97f40066fc`**.

All three milestones were committed and pushed:

| Milestone | Commit | Content |
|---|---|---|
| 19 | `b6704c4` | Source acquisition |
| 20 | `fc5281f` | Transcriptions and continuity |
| 21 | `8372a6b` | Integration and verification |

This DONE token is committed afterwards as paperwork only. It changes no
verified code, data or PDF.
