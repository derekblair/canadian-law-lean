# BLOCKED — canadian-law-m2d source acquisition

> **Resolved by M2e (2026-12-10); kept as the M2d record.** RSC 1906 c. 99 and
> official King's Printer reprints of RSC 1927 c. 124 supplied the missing
> ss. 19–20 wording, and the Manitoba Act, 1870 is now closed. The current
> state is in `DONE-canadian-law-m2e.md` and `M2E-SOURCE-REVIEW.md`.

**The actual pre-repeal wording of RSC 1927 c.124 ss.19–20 was not acquired.**
Manitoba Act, 1870 remains pending, with 0 admitted provision nodes. Tasks 2–3
were conditional on that text and were not performed. Full section 52(2)(a)+(b)
coverage is not claimed.

The new primary volume V index pins the retrieval location: **volume III,
chapter 124 beginning at printed p.2731**, titled *Manitoba Supplementary
Provisions*. It indexes confirmation of grant as s.19 and claim to grant as
s.20. It supplies neither clause. The requested volume III table-of-contents
and chapter-title check also remains incomplete. The ordinary 1927 successor
must not be confused with the scheduled 1870 constitutional instrument.

The required routes were investigated in order, with new angles beyond M2c:

| Route | Exact failure or negative outcome |
|---|---|
| Canadiana | Corrected legacy queries, complete finite beta/legacy title censuses and five visually inspected Héritage phrase hits yielded no 1927 chapter witness. Ignored-query and Unicode false negatives were investigated and not relied upon. |
| Internet Archive | Four complete finite searches, broadening language/creator/year/metadata filters, returned no 1927 federal main volume. Provincial Ontario volumes and criminal-code-only material were not substituted. |
| HathiTrust | English/French title searches and newly discovered OCLC 1295507321 lookup returned HTTP 403, with raw error bodies retained. |
| LAC | Collection Search returned 403; Aurora returned a JavaScript shell and the configured browser host was unavailable. The supplementary official publications catalogue's 50 revised-statutes results and exact-title/control-number queries supplied no 1927 main volume. A recovered 1929 commission report supplied no missing-clause candidate. |
| Google Books | Alternate interface/edition records gave only known volume V or no scan; public volumes API returned 429 quota 0; bibliographic-group link returned an interstitial. The newly pinned volume V index narrows location but not wording. |
| Additional public court/HeinOnline routes | All three publicly listed SCC 33880 factums failed to supply c.124 ss.19–20; separate filed volumes were not publicly listed. HeinOnline exposed a volume III title-page preview, while normal reader/index requests returned 403. |

All 93 new raw responses have exact requested/final URLs, retrieval UTC,
SHA256 and byte counts. `M2D-SOURCE-REVIEW.md`, `data/m2d/attempts.json` and
the four route reviews record what was and was not inspected. 340 total pinned
raw files verify offline. No words were inferred from 1906 text, transfer tables,
index entries, current repeal markers or memory. No global absence claim is made.

To unblock: obtain volume III's relevant contents/title context and page images
containing c.124 ss.19–20, transcribe exactly, resolve OCR ambiguity visually,
and compare with the pinned 1906 predecessor and 1992 repeal endpoint. A source
supplier can use the chapter-start locator above; no library/court request
has been sent from this lane.

The existing theorem
`CanadianLaw.ScheduledCoverage.section52_ab_exact_closed_subset_coverage`
retains its scope: schedule rows 1 and 3–30 closed, row 2 pending, plus M1 roots.
All 13 pending-document mentions remain individually fault-reported. Existing
formal data and the paper are preserved. Kernel checking covers structure,
recorded references and arithmetic; interpretation and source closure remain
human. Final verification is in `DONE-canadian-law-m2d.md` and
`verification/m2d/`; the prior blocker is preserved at
`data/m2d/prior-m2c-blocked.md`.
