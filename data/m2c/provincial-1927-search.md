# Targeted 1927 Manitoba successor search

Reviewed 2026-12-10 UTC. The narrow target was a primary pre-repeal witness for
**RSC 1927 c.124, Manitoba Supplementary Provisions Act, ss.19–20**. No text
witness for those two clauses was obtained in this bounded independent search.
The finding is limited to the tested routes, not a claim that no public copy
exists.

## What was confirmed

The revision agent has pinned the actual 1927 volume V concordance at printed
p.4370 (`sources/m2c/revisions/rsc1927-v5-PA4370-large.png`). It maps 1906 c.99
s.21 to 1927 c.124 s.19, and s.22 to s.20. Volume V disposal table p.4308 is
also pinned by that agent. These are primary evidence of the link, but neither
is the actual wording of the destination clauses. We did not copy the 1906
text into 1927 coordinates or infer that renumbering proves verbatim identity.

## Routes and actual outcomes

| Route | Actual result |
|---|---|
| Google Books accessible volume V, `XNQuAAAAIAAJ` | Its catalogue and page-view links are accessible. The normal catalogue HTML and purported other-versions link expose only the same scanned volume V; no main-volume scan ID was discovered. The book has appendices/tables, not the c.124 main-volume text. Revision-agent sources already pin this volume. |
| Google Books general search for the exact title and year | Direct search endpoint returned HTTP 429. Ordinary web search repeatedly found volume V or different revisions/provincial sets; those were not misidentified as federal 1927 c.124. |
| OCLC 4353651, identified by the bibliographic record for the five-volume 1927 set | Google's public ViewAPI returns book ID `EwdFAQAACAAJ`, `preview: "noview"`, `embeddable: false`, and `can_download_pdf: false`. Raw response pinned as `google-oclc4353651.js`. This is an explicit catalogue access result, not evidence of c.124 wording. |
| OpenLibrary OCLC 4353651 | Public Books API returns print-set record `OL6712610M`, five volumes, publication 1927, LCCN 28007224. No readable/downloadable scan link is returned. Raw response pinned. |
| HathiTrust public bibliographic API, OCLC 4353651 | HTTP 200 with empty `records` and `items`; raw response pinned. |
| HathiTrust public bibliographic API, alternate electronic OCLC 213273464 | HTTP 200 with empty `records` and `items`; raw response pinned. |
| HathiTrust public bibliographic API, LCCN 28007224 | HTTP 200 with empty `records` and `items`; raw response pinned. The separate normal catalogue search endpoint returned HTTP 403. Empty API matches do not establish that HathiTrust has no copy under another identifier. |
| Internet Archive broad title/creator search | Query `title:(revised statutes) AND creator:(Canada)`, 250-row limit, returned 39 records in total. The returned records include 1906 and 1970 federal sets and other publications, but no 1927 federal main volume. Full raw query result pinned; the result set is not an exhaustive full-text or miscatalogue search. |
| Public legal-history/library guides and exact title/clause searches | Confirmed HeinOnline and LLMC catalogue coverage of the 1927 revision, with institutional/subscription access. No new public primary scan link for c.124 was found. No subscription, credentials or access-control workaround was used. |
| Secondary modern PDF entitled “An Act respecting the Province of Manitoba, R.S.C.1927,c.124” | Search result reproduces only current ss.1–4 and repeal notes for Parts II–III; it does not supply former ss.19–20 and was not promoted to source evidence. |

The six new raw access/catalogue files in `sources/m2c/provincial-1927/` each
have an adjacent metadata JSON recording URL, actual retrieval UTC, final URL,
byte count and SHA256. They are explicitly labelled **catalogue/access findings,
not statutory-text witnesses**. All six hashes were checked after writing.

For reproducible discovery, the catalogue description identifying the two OCLC
numbers and the five-volume set is:
<https://books.lawi.ca/the-revised-statutes-of-canada-1927-proclaimed-and-published-under-the-authority-of-the-act-chap-65-of-the-statutes-of-canada-1924/>.
It describes the LLMC reproduction as subscription access; it is only a finding
aid. The corresponding primary metadata checks are the pinned public Google,
HathiTrust and OpenLibrary API responses.

Firecrawl CLI was checked and reports “Not authenticated”; the research used
ordinary web search and direct public catalogue requests. No package installs,
account setup, outgoing contact messages or global corpus edits were made.

## Remaining documentary link

The exact predecessor text of **1927 c.124 ss.19–20 before their 1992 repeal**
remains unpinned. The official concordance closes the destination-coordinate
question, not the actual-words comparison. This independent pass supplies no
basis to weaken that distinction or turn the known 1906 wording into an
asserted 1927 transcription. It likewise does not undo the completed provincial
1876 chain or the complete 1870 base-witness visual review.
