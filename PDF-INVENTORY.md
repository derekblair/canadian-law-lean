# Official PDF section-inventory cross-check

The owner authorized the official Justice PDF text layer as the cross-check
after CanLII access failed. The failed CanLII attempts remain documented in
`SOURCE-AUDIT.md`; they are not treated as a successful comparison.

## Source and method

Source: Justice Canada's bilingual office consolidation,
[`CONST_TRD.pdf`](https://laws-lois.justice.gc.ca/PDF/CONST_TRD.pdf), saved at
`sources/semantics/ba647721.pdf`. Its SHA-256 is
`9a1589a94f14b74e3d5708f84fec3c89bdb23778f609b23d58a34fcc905657ba`.
The alternate-host download `ffe5159d.pdf` has identical bytes. The PDF has
115 physical pages and explicitly says **current to January 1, 2024**.
Retrieval on December 9, 2026 does not make it a 2026 consolidation.

`tools/pdf_inventory.py` invokes the installed Poppler `pdftotext` on the
pinned PDF. It extracts the English and French columns separately and
retains the physical page, extracted line number and source line for every
section label. The start/end page boundaries are reviewed constants for this
exact SHA-256, not guesses from the HTML inventory. The script rejects a
changed PDF hash and requires another page-boundary review.

The full layout text and both column texts are in `sources/derived/`.
`pdf-inventory.json` records their hashes, commands and Poppler warnings.
Poppler reported source-font weight warnings but exited successfully; a
rendered sample of physical page 63 confirmed the bilingual columns and
section-label extraction. Numeric text that is not a section label is
explicitly retained as a rejected candidate with its reason: footers,
regnal-year citation, and wrapped date/title continuations. No subsection,
paragraph, class or semantic-status equality is inferred from this check.

## Independent PDF inventory

| Act | Language | Sections | Physical pages |
| --- | --- | ---: | --- |
| Constitution Act, 1867 | English | 155 | 16–52 |
| Canada Act 1982 | English | 4 | 62 |
| Canada Act 1982 | French | 4 | 62 |
| Constitution Act, 1982 | English | 65 | 63–79 |
| Constitution Act, 1982 | French | 65 | 63–79 |

CA1867 has the integer labels 1–147 plus `51A`, `90Q.1`, `90Q.2`, `90S.1`,
`92A`, `93A`, `94A` and `128Q.1`. CA1982 has labels 1–61 plus `16.1`,
`35.1`, `37.1` and `54.1`; its Charter portion contains 35 section labels.
Repealed section labels remain present. Canada Act 1982 has labels 1–4.

All six CA1867 schedule headings occur on physical pages 53–61. The CA1982
modernization schedule has exactly 30 item labels in English (pages 80–82)
and French (pages 83–85), with the same item-label sequence. The complete
CA1982 and Canada Act 1982 section-label sequences agree between languages
within the PDF. French CA1867 is not inventoried as corpus material.

## Reproduction and comparison

The comparison against `data/section-inventory.json` with SHA-256
`ee0884f2b795ed5f6d3feb47fa6bee0ed0e26bac5aab968ef573fbe2ade557dd`
found **no missing, additional or reordered section labels** in any of the
five Act/language groups. Each group matched its independent PDF count.

Run `python3 tools/pdf_inventory.py` for the independent inventory.
Run `python3 tools/pdf_inventory.py --html-inventory data/section-inventory.json`
to repeat the comparison. The comparison reports PDF-only and
HTML-only labels, counts and ordering separately for all five Act/language
groups. Its input hash is retained in `pdf-inventory.json`.

The PDF's 2024 currency and the HTML website's later modification date are
different provenance fields. Matching labels alone do not prove matching
wording, matching commencement history, or the absence of later amendments.
