# M1 pin manifest

Pinned 2026-12-09 from the Department of Justice Canada office consolidation, English and French HTML and bilingual PDF. File URLs, retrieval timestamps and SHA-256 hashes are in `sources/MANIFEST.json`. No claim is made that an office consolidation is an independently enacted instrument.

## Frozen corpus and toolchain

- Constitution Act, 1867: English preamble, Parts I–XI, Schedules 1–6. French 1867 is excluded: the 1990 committee consolidation has not been enacted under Constitution Act, 1982 s. 55; individual bilingual amendments are a distinct issue. See `SOURCE-AUDIT.md` and the preserved official foreword.
- Constitution Act, 1982: English and French, Parts I–VII including repealed IV and IV.1, Charter ss. 1–34 plus 16.1, and all 30 modernization schedule rows.
- Canada Act 1982: all four sections in English and French; the accompanying preambles and Act headings are retained as structural nodes.
- Other scheduled documents, statutes, regulations, case law, tax/CPP/EI formal models are excluded; their mentions remain external references. No semantic tax/CPP/EI corpus is added.
- Retain repealed CA1867 ss. 2, 20, 91 class 1, 92 class 1 and every other printed repeal marker. Retain CA1982 ss. 37, 37.1 and 54.1 and their Part headings. Schedules 1–2 of CA1867 are spent. Other definite spent endnotes are applied; “probably spent” remains an explicit qualification rather than a silent certainty.
- Charter 23(1)(a) has territorial status: in force generally, not yet in force in respect of Quebec under s. 59. This is recorded separately from the general status.
- Lean `leanprover/lean4:v4.35.0`, core/Std only, no Mathlib and no dependency downloads. Installed toolchain verified with elan. No proof placeholders or native evaluation axioms are permitted.
- Original exact-three-axioms wording is superseded by the 2026-12-09 steer requiring standard axioms. The audit reports actual dependencies, allowing a subset of propext, Classical.choice, Quot.sound; proofs are not padded.

## Source comparison

CanLII access failed with HTTP 403 and was waived by the owner on 2026-12-09. No bypass was attempted. The preserved official bilingual PDF, marked current to 2024-01-01, independently yields exactly the HTML section labels and order in all five groups. HTML modification date is 2026-11-26. Agreement is an inventory check across official publication formats, not independent editorial provenance. The GitHub Justice XML tree/lookup investigation found none of the three consolidated target Acts; see `SOURCE-AUDIT.md`.

## Counting convention

Keys use Act/path, with language a separate coordinate. The Charter remains CA1982 Part I. Container sections with numbered subsections have their own nodes; child nodes carry local text. Counts therefore count nodes, not disjoint units of legislation. Heading/Act/Part/schedule containers are separately classified. Legacy numbered lists are paragraphs except the expressly designated s. 91/s. 92 classes and s. 51 rules. Schedule rows and numbered amendment instructions are item/subitem nodes; unnumbered schedule text is retained in stable uN nodes. Printed schedule subheadings are heading nodes. A node hash is SHA-256 over its normalized UTF-8 local text (decoded entities, collapsed whitespace, numbering/marginal notes/endnote callouts excluded); raw file hashes preserve original bytes. Repealed text is not reconstructed from historical endnotes.

The table title, enactment date and statute citation metadata are listed in `data/unassigned-*.json`; marginal-note definitions are stored on their owning nodes. All operative body paragraph and list blocks are assigned. Empty local section text denotes a structural parent with separately represented subsections.

## Exact inventory

| Act / language | Sections | All nodes | In force | Repealed | Spent |
|---|---:|---:|---:|---:|---:|
| CA1867 / en | 155 | 429 | 276 | 12 | 141 |
| CA1982 / en | 65 | 224 | 219 | 5 | 0 |
| CA1982 / fr | 65 | 224 | 219 | 5 | 0 |
| CanadaAct1982 / en | 4 | 6 | 6 | 0 | 0 |
| CanadaAct1982 / fr | 4 | 6 | 6 | 0 | 0 |

Total: **889 language-specific nodes**, **293 section instances**, **224 distinct Act-qualified sections** (155 + 65 + 4).

| Node kind | Count |
|---|---:|
| act | 5 |
| class | 47 |
| heading | 8 |
| item | 153 |
| paragraph | 143 |
| part | 27 |
| preamble | 5 |
| rule | 6 |
| schedule | 8 |
| section | 293 |
| subitem | 12 |
| subsection | 134 |
| unnumbered | 48 |

## Counts by Act, language, part and status

Counts below include every node kind; `data/counts.json` additionally separates every kind within each row.

| Act | Lang | Part | In force | Repealed | Spent | Total |
|---|---|---|---:|---:|---:|---:|
| CA1867 | en | Act / preamble | 2 | 0 | 0 | 2 |
| CA1867 | en | I | 2 | 1 | 0 | 3 |
| CA1867 | en | II | 7 | 0 | 0 | 7 |
| CA1867 | en | III | 9 | 0 | 0 | 9 |
| CA1867 | en | IV | 64 | 4 | 7 | 75 |
| CA1867 | en | IX | 15 | 1 | 4 | 20 |
| CA1867 | en | Schedule 1 | 0 | 0 | 102 | 102 |
| CA1867 | en | Schedule 2 | 0 | 0 | 14 | 14 |
| CA1867 | en | Schedule 3 | 11 | 0 | 0 | 11 |
| CA1867 | en | Schedule 4 | 20 | 0 | 0 | 20 |
| CA1867 | en | Schedule 5 | 6 | 0 | 0 | 6 |
| CA1867 | en | Schedule 6 | 6 | 0 | 0 | 6 |
| CA1867 | en | V | 28 | 2 | 10 | 40 |
| CA1867 | en | VI | 72 | 2 | 0 | 74 |
| CA1867 | en | VII | 9 | 0 | 0 | 9 |
| CA1867 | en | VIII | 22 | 1 | 3 | 26 |
| CA1867 | en | X | 1 | 1 | 0 | 2 |
| CA1867 | en | XI | 2 | 0 | 1 | 3 |
| CA1982 | en | Act / preamble | 1 | 0 | 0 | 1 |
| CA1982 | en | I | 100 | 0 | 0 | 100 |
| CA1982 | en | II | 9 | 0 | 0 | 9 |
| CA1982 | en | III | 7 | 0 | 0 | 7 |
| CA1982 | en | IV | 0 | 2 | 0 | 2 |
| CA1982 | en | IV.1 | 0 | 2 | 0 | 2 |
| CA1982 | en | Schedule modernization | 37 | 0 | 0 | 37 |
| CA1982 | en | V | 40 | 0 | 0 | 40 |
| CA1982 | en | VI | 3 | 0 | 0 | 3 |
| CA1982 | en | VII | 22 | 1 | 0 | 23 |
| CA1982 | fr | Act / preamble | 1 | 0 | 0 | 1 |
| CA1982 | fr | I | 100 | 0 | 0 | 100 |
| CA1982 | fr | II | 9 | 0 | 0 | 9 |
| CA1982 | fr | III | 7 | 0 | 0 | 7 |
| CA1982 | fr | IV | 0 | 2 | 0 | 2 |
| CA1982 | fr | IV.1 | 0 | 2 | 0 | 2 |
| CA1982 | fr | Schedule modernization | 37 | 0 | 0 | 37 |
| CA1982 | fr | V | 40 | 0 | 0 | 40 |
| CA1982 | fr | VI | 3 | 0 | 0 | 3 |
| CA1982 | fr | VII | 22 | 1 | 0 | 23 |
| CanadaAct1982 | en | Act / preamble | 6 | 0 | 0 | 6 |
| CanadaAct1982 | fr | Act / preamble | 6 | 0 | 0 | 6 |

## Frozen semantic scope

s. 91: 31 enumerated classes (one repealed, 30 live) plus a separate residual peace/order/good-government element; s. 92: 16 classes (one repealed, 15 live); all s. 92A clauses; Charter rights by heading; CA1982 s. 41 and s. 42 lists; explicit census population parameters and the seven-of-ten threshold for s. 38; express s. 33 declarations, at-most-five-year expiry and re-enactment; ordinary s. 4 maximum with its express exception; s. 22 ordinary Senate distribution and s. 51A Commons entitlement floor. False unconditional formulations and bilingual reference differences belong in FAULTS.md.

Reproduce the inventory with `python3 tools/extract_corpus.py` and `python3 tools/pdf_inventory.py --html-inventory data/section-inventory.json`; verify source hashes with `python3 tools/source_manifest.py`.
