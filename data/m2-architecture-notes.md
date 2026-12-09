# M2 architecture and reference review

Owner: Derek. Review: inherited-model subagent `m2_architecture_review`, 2026-12-09.
Read-only review of M1 source; this note is the only file written by the reviewer.

## Clean extension

Keep `data/corpus.json`, `CanadianLaw.Corpus.corpus`, the five M1 language arrays,
the 485 proof-carrying M1 edges, and the 230-pair correspondence stable. Extend
the existing `Act` inductive and `Act.tag` exhaustively. New scheduled documents
use the existing `Provision` type, without a parallel structural schema.

Generate `scheduledCorpus : Array Provision` in a new top-level module and
`joinedCorpus := corpus ++ scheduledCorpus`. Dedicated source extractors may
share `tools/html_tree.py` and the existing text/hash conventions; keep source
parsing separate from Lean rendering and reference resolution. Give generated
M2 node definitions a separate namespace/name prefix to avoid `node0000`
collisions. Keep table aliases (old and modern titles) in document metadata;
keys identify the document independently of either title.

The M2 reference module should contain `ResolvedReference joinedCorpus` values,
including regenerated copies of the existing 485 M1 edges plus newly resolved
scheduled-document mentions and the new document references. Reusing the
parameterized existing reference type avoids weakening identity/language/status
checks. Preserve the old occurrence identifiers and source offsets in a promotion
review table. Cross-language targets are allowed by the existing type: use an
authoritative English target where French text has no force of law, and record
that policy instead of manufacturing French provisions.

## Existing reference inventory

M1 has 277 external occurrences:

| Kind | Count |
|---|---:|
| scheduledDocument | 144 |
| scheduledProvision | 52 |
| scheduledDocuments | 2 |
| namedEnactment | 4 |
| constitutionalCollection | 35 |
| genericLegislation | 27 |
| statute | 9 |
| proclamation | 4 |

Use `CA1982/schedule/<row>` source coordinates as the primary disambiguator for
scheduled mentions, including descendants of row 2. An exact row-to-document
map is stronger than title regex matching and handles English/French title
changes. The 30 source rows must be read from the pinned Justice table; row 1
already belongs to M1. `namedEnactment` occurrences E0096/E0215 are the Manitoba
short-title replacement and are promotable. E0048/E0175 (`Constitution Act` /
`Loi constitutionnelle` in s53(2)) refer to naming instructions generally.

Do not blindly promote every existing scheduled classification:

* Six repealed Acts have both a title mention and a pseudo-title occurrence
  containing `The Act is repealed. |` / `La loi est abrogée. |`. This is an
  M1 extraction defect caused by splitting an empty modern-title column.
  It can be reviewed as an anaphoric reference to the row's Act, but must not
  be represented as the document's name.
* E0128/E0244 at schedule row 28 (`s.38(1)` / `paragraphe 38(1)`) and
  E0134/E0251 at row 29 (`s.31` / `article 31`) belong to the explicitly cited
  **25–26 Eliz. II, c.28 (Can.)**, the 1977 amendment legislation. They do not
  belong to the scheduled 1974/1975 Acts. Reclassify as external amendment
  provenance and record the catalogue correction.
* E0245/E0252 (`la loi`) in those rows require scope review: the complete
  sentence contains the 1977 amending statute as well as the scheduled Act.
* `This Part` at rows 27–29 identifies the scheduled Part I enactment. Use a
  real Part I structural node or explicitly documented document-root alias.
* E0055/E0178 are the collective pre-1982 Constitution Acts title. Resolve
  them to the exact statutory title collection after reading s60, not every
  schedule row (orders and the Statute of Westminster are not that title).

## Completeness theorem shape

The brief's claim is s52(2)(a)+(b) document coverage. It is not exhaustive
constitutional-law coverage: the printed text says `includes`, (c) separately
mentions amendments, and the brief excludes unwritten law and case law.
Name the headline theorem accordingly, e.g.
`section52_2_ab_document_coverage`.

Use a frozen schedule-entry structure retaining item number, exact original
title, modern title, associated `Act`, and source row key/text. Prove the entries
are exactly rows 1–30 and tie their literal row evidence to M1's actual schedule
nodes. Prove each entry has a joined-corpus Act/root witness, the two (a) Acts
have witnesses, and every joined provision belongs to one of those document
identities. Also prove qualified keys, coordinate uniqueness, and valid parents
over the joined corpus. Source-byte hashes and extraction completeness remain
external reproducible checks, not mathematical evidence that a tokenizer found
every natural-language provision.

Do not conflate a document-root witness with complete provision extraction.
Per-source extraction coverage/counts and marked repeal nodes are required to
justify the first snapshot milestone. Entirely repealed enactments need honest
consolidation/tombstone handling, not invented reconstructed operative text.

## Verification integration

`tools/verify.py` currently regenerates M1 only. Add M2 stages after their M1
inputs; include every M2 generated JSON/manifest/proof module in the before/after
hash inventory and joined corpus/reference counts in `verification/result.json`.
It currently scans only `data/*.json`, so nested M2 data need recursive or explicit
coverage. Its proof-escape scan is already recursive.

`tools/generate_audit.py` scans only top-level `CanadianLaw/*.lean`; change to
recursive scanning if M2 theorems live in subdirectories, or keep public theorems
in top-level aggregation modules. Update its M1-only banner. Retain existing
axiom allowlist and zero-placeholder gates. Reuse the fingerprint/permutation
uniqueness construction for a larger joined corpus if direct `decide +kernel`
becomes too slow; fingerprint distinctness is a finite certificate and does not
assume global hash injectivity.

Build clean only after all generated modules/audit imports are updated. Preserve
historical M1 milestone tokens rather than overwrite them; new tokens should
carry new milestone numbers or an explicitly documented M2 naming convention.
