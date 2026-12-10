# Milestone 20 — M2e transcription and continuity verdict

**Verdict: the wording of RSC 1927 c. 124 ss. 19–20 is the wording of RSC 1906
c. 99 ss. 21–22, unchanged, from the 1927 revision until the 1992 repeal.**
This milestone delivers the evidence. It does not yet admit Manitoba nodes or
change the formal corpus; integration is the next milestone.

- **Transcriptions** (`data/m2e/text/`), each made visually from the pinned
  page images: RSC 1906 c. 99 (all 36 sections), RSC 1927 c. 124 (all 34
  sections, 1943 King's Printer reprint), and the 1978 facsimile of the actual
  1927 print (ss. 5–17).
- **OCR cross-checks:** every disagreement between a transcription and its OCR
  was settled on the image. `tools/m2e_transcription_checks.py` refuses to
  write if a count has moved since that review
  (`data/m2e/transcription-checks.json`).
- **Witness relationships:** the 1948 edition prints c. 124 from the 1943
  setting: identical line breaks, and shared deviations and misprints. It
  confirms the 1943 reading but is not independent. The 1978 facsimile is the
  actual 1927 setting.
- **Reprint fidelity** (ss. 5–17, 1,694 words): no wording deviation. The
  reprint silently corrected one 1927 misspelling (s. 7 *transfered*) and added
  one comma (s. 15).
- **Continuity** (`tools/m2e_continuity.py` → `data/m2e/continuity.{json,md}`):
  - The 1906 → 1927 mapping comes from the 1927 source notes and is checked
    against the p. 4308 disposal table and the p. 4370 concordance.
  - ss. 19–20 have 0 text and 0 marginal-note differences from 1906 ss. 21–22.
  - No amendment appears in the 1942 table, the current table entry (checked
    mechanically) or either reprint.
  - The terminal 1992 repeal is checked mechanically in both official XML
    files.
  - Every 1927 revision change elsewhere in the chapter is listed by section
    and class.
- **Qualification:** the 1927 print of ss. 19–20 itself was not seen. Their
  wording is established at the measured fidelity of the reprint. Their exact
  1927 punctuation is attested through the reprint, where it agrees with 1906
  in every mark.

Narrative review: `M2E-SOURCE-REVIEW.md`. No new raw sources were added in
this milestone; `python3 tools/source_manifest.py` verifies 404 files.
