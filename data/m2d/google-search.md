# M2d Google Books follow-up — target located in index, wording not acquired

Reviewed 2026-12-10 UTC. Target: the actual pre-repeal wording of RSC1927
c.124 ss.19–20. This is the **Manitoba Supplementary Provisions Act**,
an ordinary statutory successor, distinct from the scheduled Manitoba Act1870.

The earlier search is `data/m2c/provincial-1927-search.md`. Its known
volumeV scan (`XNQuAAAAIAAJ`), set catalogue (`EwdFAQAACAAJ`) and rejected
general-search/PDF paths were not counted as new statutory witnesses.

## New primary navigation evidence

The public Google Books page wrapper and image for **volumeV, Google page PA4782
(printed Index p.230)** are pinned in `sources/m2d/google/v5-index-PA4782.html` and
`v5-index-PA4782.png`. The image was visually inspected. It expressly identifies:

> MANITOBA SUPPLEMENTARY PROVISIONS, c.124
> [Vol. III, page2731]

The index separately lists **confirmation of grant,19** and, under
**quieting of titles**, **claim to grant,20**. This narrows a future physical
or digital request to **volumeIII, chapter starting at printed p.2731**.
The index does not reproduce either provision. It is not the required
main-volume table-of-contents/title check or the actual text witness.

The page wrapper's page inventory spans the appendix/index volume; its
catalogue `num_pages:4913` is cumulative pagination, not evidence that
the main volumes are contained in the accessible scan. The wrapper presents
the image link used for the retained raw PNG. The PNG is retained exactly as
served, including the host's blue page-number overlay.

## New attempts and exact outcomes

Every raw response below has an adjacent metadata file with exact URL,
retrieval UTC, HTTP status, SHA256 and byte count. No response is treated
as statutory wording merely because HTTP200 was returned.

| Attempt / new angle | Pinned response | Actual outcome |
|---|---|---|
| Google Books public volumes API, `intitle:revised statutes canada 1927` | `api-en.json` | HTTP429, `RESOURCE_EXHAUSTED`; public endpoint reports daily query quota limit0. No items returned. |
| Same API, alternate French title `intitle:statuts revises canada 1927` | `api-fr.json` | Same explicit HTTP429 quota result. |
| Same API, exact chapter title `"Manitoba Supplementary Provisions"` | `api-act.json` | Same explicit HTTP429 quota result. These three independent probes ran together; none was retried after the results. |
| Advertised new Google Books edition interface for known volumeV | `new-edition-v5.html` | HTTP200, returned the legacy catalogue for the same volumeV. No different Google book ID appeared. It exposed a new library identifier, OCLC1295507321. |
| Public ViewAPI for newly discovered OCLC1295507321 | `oclc1295507321.js` | HTTP200, maps only to known volumeV ID`XNQuAAAAIAAJ`, preview`full`, embeddable`true`; does not identify volumeIII. |
| The catalogue's advertised bibliographic-group link | `bibliogroup.html` | HTTP200 but a JavaScript Google Search interstitial, not book results. The web-reader open also reported inaccessible. No challenge was solved or bypassed. |
| WorldCat record for the new OCLC | `worldcat-alternate.html` | HTTP403 challenge response, not inspected catalogue contents. |
| OpenLibrary alternate-title search, English and French, to discover other edition identifiers | `openlibrary-title.json`, `openlibrary-french.json` | Each HTTP200 returned the same four works: the1927 English set, alternate English record, French record, and an unrelated meat/canned-foods Act. All reported`no_ebook`; no IA scan identifiers were supplied. |
| Newly discovered edition record OL16789015M | `OL16789015M.json` | English five-volume1928 Acland catalogue imported from Talis; no scan URL or additional OCLC. |
| Newly discovered edition record OL21831123M | `OL21831123M.json` | English1927 record imported from Laurentian; no scan URL or additional OCLC. |
| Newly discovered edition record OL21831119M | `OL21831119M.json` | French1927 record imported from Laurentian; no scan URL or additional OCLC. |

Indexed web searches used the English/French titles, Acland, volume2/volume3,
chapter124, and the newly established p.2731 pointer. They found known
volumeV, other revisions, Ontario provincial volumes and current repeal-marker
materials, without a new main-volume Google scan ID. The searches do not prove
that no such scan exists. In particular, the Ontario1927 volume3 result is
not the federal1927 volumeIII and was not admitted as a candidate source.

## Verdict

**Actual ss.19–20 text acquired: no.** No transcription or changed Manitoba
closure verdict is supported by this route. The new primary index evidence
improves the retrieval coordinate, and the new catalogue/access snapshots make
the failed alternatives reviewable. The exact missing deliverable remains
the page image/text of the clauses, with main-volume chapter identity context.
