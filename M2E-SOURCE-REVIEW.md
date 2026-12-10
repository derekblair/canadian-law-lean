# M2e source review — RSC 1906 c. 99 and the 1927 wording of c. 124 ss. 19–20

**RSC 1906 c. 99 acquired: yes. Verdict: the wording of RSC 1927 c. 124
ss. 19–20 is the wording of RSC 1906 c. 99 ss. 21–22, unchanged.** This
closes the one missing link that kept the Manitoba Act, 1870 (schedule row 2)
pending after M2c and M2d. The verdict rests on an official reprint of the
1927 text, measured against the actual 1927 print. It is not an inference
from the 1906 text.

Generated evidence: `data/m2e/continuity.md` (full collation and verdict),
`data/m2e/continuity.json`, `data/m2e/transcription-checks.json`.

## Sources

All raw files are pinned under `sources/m2e/` with URL, final URL, retrieval
time, bytes and SHA-256 (ledger `data/m2e/attempts.json`; MILESTONE-19).

| Witness | Pinned images | What it is |
|---|---|---|
| RSC 1906 c. 99, complete | `sources/m2e/rsc1906/v2-n878.jpg` … `v2-n886.jpg` (pp. 1761–1769), with the blank leaves and the first page of c. 100 that bound the chapter | S. E. Dawson's original 1906 print, Internet Archive `revisedstatuteso02cana` (UCLA copy) |
| RSC 1927 c. 124, complete | `sources/m2e/compilations/bna1943-n227.jpg` … `n234.jpg` (pp. 224–231), title page n4, NOTE n6, contents n8 | *British North America Act and Amendments 1867–1943*, Edmond Cloutier, Printer to the King, 1943, compiled by Dr. Maurice Ollivier, Joint Law Clerk of the House of Commons (IA `31761117269662`) |
| The same, 1948 edition | `bna1948-n191.jpg` … `n198.jpg` (pp. 186–193) | IA `31761117269688` |
| RSC 1927 c. 124 ss. 5–17, actual 1927 print | `sources/m2b/boundary-resources-newfoundland/ontario1912-official-compilation.pdf`, PDF pp. 353–356 (printed 338–341) | Photographic facsimile in *Consolidation of Indian Legislation*, vol. I (Department of Indian and Northern Affairs, 1978), pinned in M2b |

Amendment evidence: the official *Table of Public Statutes 1907 to 1942*,
p. 139, lists c. 124 with no amendment (`sources/m2e/tables/index1942b-n142.jpg`).
The current Justice Table entry lists only the 1992 repeal of Parts II and III.
The RSC 1927 disposal table (p. 4308) and concordance (p. 4370) were pinned in
M2c. The current bilingual XML (M2b) marks ss. 19–34 repealed by 1992, c. 1,
s. 146 (Sch. IX, item 35).

## Transcription

The three witnesses are transcribed in `data/m2e/text/`, one JSON file each.
Each was read from the page images in overlapping crops; doubtful marks were
zoomed. The files carry the same fields: text, marginal notes, headings, source
notes, printed pages and the image for each page. Misprints are kept as printed
and listed with their reading. A line-end hyphen is kept only where the print
hyphenates the word mid-line elsewhere.

The item OCR was used only as a finding aid and as an independent check.
`tools/ocr_crosscheck.py` aligns each transcription with its OCR token by token.
`tools/m2e_transcription_checks.py` re-runs every check and refuses to write
`data/m2e/transcription-checks.json` if a disagreement count has moved since
the hand review (`data/m2e/transcription-review.json`). The checks:

| Transcription | OCR | Disagreements | Settled on the image |
|---|---|---|---|
| 1906 | its own volume OCR | 77 replace, 1 delete, 98 insert | all OCR errors, marginal notes, heads or specks; no transcribed word unsupported |
| 1943 | its own item OCR | 49 replace, 5 delete, 52 insert | the same |
| 1943 transcription | the 1948 item's OCR | 57 replace, 3 delete, 16 insert | the same; the two text readings in question (`provinec`, `opened`) were read on the 1948 images and agree with 1943 |

## How the witnesses relate

**The 1948 edition is not independent of 1943.** Every passage compared has
identical line breaks (s. 7, ss. 12–15, ss. 18(b)–20). It also shares the 1943
setting's departures from the 1927 print and its three misprints. Only page
breaks, running heads and the editor's footnotes differ; the 1948 footnote
corrects the 1943 "55-59 V." to "58-59 V.". The 1948 text therefore confirms how
the 1943 text reads, but it is not a second witness to the 1927 print.

**The 1978 facsimile is the actual 1927 setting.** It has different line breaks
and marginal-note placement from the 1943 setting, the 1927 typeface, and only
a typed running head added by the 1978 compiler. Its 1-bit reproduction prints
comma tails as bare dots. Comma against full stop and semicolon against colon
are therefore not evidence in it. Two such points are listed as ambiguities
(s. 9(b) end; the s. 17 source note). Letters, words and the presence or
absence of a mark are reliable.

## Fidelity of the 1943 reprint to the 1927 print

On ss. 5–17 (1,694 words: text, marginal notes and source notes) the reprint
has **no wording deviation**. It differs from the 1927 print twice:

- s. 7: the 1927 print's misspelling *transfered* is silently corrected to
  *transferred*.
- s. 15: the reprint adds a comma in "on the report of the Minister, transfer".
  The 1927 print (confirmed at 300 dpi) and the 1906 text have no comma.

The reprint's ss. 1–4 also agree in wording with the current Justice Laws text
of those unrepealed sections. The only exceptions are the reprint's misprint
*provinec* and the current consolidation's style of printing defined terms
without quotation marks.

## Verdict on ss. 19–20

The 1927 source notes cite R.S. c. 99 s. 21 and s. 22, matching the p. 4370
concordance. The reprinted 1927 ss. 19–20 agree with 1906 ss. 21–22 word for
word and mark for mark, marginal notes included. That includes the unusual
commas in "was, or, that" and "eighty-six, or, if" and the capital in
"Commissioners".
The 1942 and current tables record no amendment before the 1992 repeal, and
neither reprint notes one.

**Established:** from the 1927 revision until the repeal by 1992, c. 1,
s. 146 (Sch. IX, item 35), assented 28 February 1992, ss. 19–20 read as 1906
ss. 21–22.

**Qualification, carried into the formal layer:** the 1927 print of ss. 19–20
itself was not seen. Their wording is established at the fidelity measured
above. Their exact 1927 punctuation and spelling are attested only through the
reprint, where they agree with 1906 in every mark.

## What the 1927 revision changed elsewhere

`data/m2e/continuity.md` lists every difference by section, field and class.
In summary:

- **Read from the actual 1927 print (ss. 5–17):**
  - s. 5: "block lines" became "base and meridian lines", twice.
  - s. 7: the 1871 Manitoba statute is dated "in the year one thousand eight
    hundred and seventy-one" instead of "in the thirty-fourth year of Her late
    Majesty's reign", with the parentheses around the width clause removed.
    The 1927 print also misprints *transfered* here.
  - ss. 6, 10, 11, 14, 15: "Lieutenant Governor" became "Lieutenant-Governor".
  - s. 8: capitals begin the paragraphs.
  - s. 9: two commas and a dash were dropped.
  - s. 14 and s. 15: "Revised Statutes of Manitoba" became "Revised Statutes
    of Manitoba 1891".
  - s. 15: "hereafter" was dropped from "hereafter prepared".
  - s. 5: the marginal note's "province" became "Province".
- **Read from the reprint:**
  - s. 2: the definitions are reordered alphabetically, the quotation marks
    become double, "and," is dropped, and per-definition marginal notes are
    added. *provinec* is a misprint.
  - s. 4: "Parliament of the United Kingdom," became "Parliament of Great
    Britain". The current Justice text agrees.
  - Punctuation only: s. 18 (also "City" → "city"), s. 21, s. 24(3), s. 26.
  - s. 33: *suprise* for "surprise". This misprint repeats in 1948; whether it
    comes from the 1927 print or the 1943 setting cannot be determined.
- **Structure:** headings are unchanged. Part I now stands over s. 3 because
  1906 s. 3 was repealed in 1912 (1912, c. 32, s. 5). 1906 s. 5 was neither
  repealed nor consolidated.

## Legal boundary (unchanged from M2c)

c. 124 ss. 19–20 are the ordinary statutory successors, through 1886 c. 48 s. 2
and 1906 c. 99 ss. 21–22, of parts of Manitoba Act, 1870 s. 32. Their wording
and their 1992 repeal are recorded as provenance. They do not replace,
rewrite or delete constitutional s. 32: CA 1871 ss. 5–6, the 1886 revision
Act's s. 5(2) competence limit, and the 1906 table's dispositions support
qualified constitutional retention (`data/m2c/revision-chain.md`).

## Reproduce

```
python3 tools/m2e_transcription_checks.py
python3 tools/m2e_continuity.py        # exits non-zero unless ss. 19-20 are established
python3 tools/source_manifest.py
```
