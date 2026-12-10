# Milestone 19 — M2e source acquisition

**RSC 1906 c. 99 acquired: yes. A witness of RSC 1927 c. 124 ss. 19–20: found.**
Transcription, visual review and the continuity verdict are later milestones;
nothing in this commit admits Manitoba nodes or changes the formal corpus.

What was pinned (64 raw responses under `sources/m2e/`, each with URL, final
URL, retrieval UTC, bytes and SHA-256; ledger `data/m2e/attempts.json`):

- **RSC 1906 c. 99, complete**: Internet Archive `revisedstatuteso02cana`
  (S. E. Dawson print, UCLA copy), leaves n878–n886 = printed pp. 1761–1769,
  plus the blank verso n877, blank p. 1770 (n887) and c. 100's first page
  (n888, p. 1771) proving the chapter boundaries; item metadata, leaf map and
  the volume's OCR text (finding aid only). Leaves n878 and n882–n884 are
  byte-identical to the M2c pins of the same pages.
- **RSC 1927 c. 124, complete, in two official King's Printer reprints**:
  *British North America Act and Amendments … 1867–1943* (Ottawa, Edmond
  Cloutier, Printer to the King, 1943; IA `31761117269662`) pp. 224–231, and its
  1948 edition (IA `31761117269688`) pp. 186–193, each with title page, NOTE and
  table of contents. Both reprint Part III, including ss. 19–20.
- **Amendment-history witnesses**: the official 1942 *Table of Public Statutes
  1907 to 1942* row for R.S. 1927 c. 124 (p. 139/ix; no amendments listed) and
  Bligh's 1919 *Statutory annotations* p. 37 (no c. 99 entry; it also omits the
  known 1912 c. 32 s. 5 repeal, so its silence is weak evidence).
- Catalogue records for every full-text-search candidate, including two
  lending-restricted copies that were **not** opened.

The Internet Archive full-text search response itself is not retained because
the service echoes the requesting client's network identifiers; its query and
hit list are recorded in `data/m2e/fts-searches.json`. Blank front-matter leaves
fetched only to find title pages were discarded. `tools/archival_snapshot.py`
generalizes the M2d snapshot helper (which now delegates to it) and refuses
truncated bodies; `tools/stage_ledger.py` writes the per-stage ledger. The
offline source manifest verifies 404 raw files.
