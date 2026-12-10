# M2d supplementary court and contemporary-report search

Result: **the actual RSC1927 c124 ss19–20 text was not located by these routes.**
This bounded follow-up inspects public filed documents beyond the reasons and
docket already checked in M2c. It does not infer missing words from the original
constitutional Act or from an ordinary successor's repeal marker.

Research performed 2026-12-10 UTC. Exact download URLs, retrieval times, response
status/content type, byte counts and SHA256 values are in adjacent metadata for
every retained raw response under `sources/m2d/court/`. The shared helper was
`tools/m2d_snapshot.py`; no installation, authentication or contact message was
used. Existing court docket source: `sources/m2c/base/scc2013-docket.html`.

## Supreme Court file33880

The official docket identifies *Manitoba Métis Federation Inc. et al. v.
Attorney General of Canada et al.*, resulting in2013SCC14. Its HTML contains
the public document-loader endpoint `/data/case-documents/33880.json` and the
directory `/pdf/case-documents/33880/`. Following that observed endpoint is the
new angle, rather than repeating a search of the judgment alone.

[Official case page](https://www.scc-csc.ca/cases-dossiers/search-recherche/33880/)
and [public document list](https://www.scc-csc.ca/data/case-documents/33880.json).

The returned JSON (`scc33880-documents.json`) lists exactly three factums;
`memorandums` and `condensedBooks` are empty. All three listed PDFs were retrieved
successfully and their whole text layers extracted to ignored scratch using
the existing `pdftotext`. The searches included `supplementary`, `1927`, the
chapter number, and the PartVII legislation indexes.

| Retained PDF | Actual PDF pages | Concrete finding |
|---|---:|---|
| `FM010_Appellants_Manitoba-Métis-Federation-Inc-et-al.pdf` |87| PartVII, printed83–84 / PDF86–87, is a legislation list. Its federal statutes are the1874appropriation Act and1879Dominion Lands Act, alongside the constitutional instruments and orders; c124 is not listed. The downloadable file ends at this list rather than supplying the separately filed legislation volume. No1927 or Supplementary Provisions Act text was located. |
| `FM020_Respondent_Attorney-General-of-Manitoba.pdf` |70| PartVII begins at printed62 / PDF66 with provincial statutes. The remaining PDF67–70, printed63–66, were visually inspected: they are blank except for page numbers. No1927 or Supplementary Provisions Act text was located. |
| `FM030_Respondent_Attorney-General-of-Canada.pdf` |78| PartVII index at printed57 / PDF61 names Manitoba limitation statutes and original Manitoba Act1870ss31–32. The latter are reproduced at printed72–73 / PDF77–78 and were visually checked: they are the bilingual RSC1985AppendixII No8 original constitutional text, not RSC1927c124. The one1927text-search hit concerns the number of commutation grants, not statutory words. |

The docket records a28-volume appellant's record, two-volume appellant's books
of authorities, and a separate PartVII legislation filing on2011-08-05 (copies
completed2011-09-07); it also records respondents' records, authorities and
condensed books. These filing events prove that material was filed, not that
its bytes are available through the public document list. No public download
for those separate volumes appeared in the returned JSON. They are **not**
claimed as inspected. The site's records-request channel was not used because
it sends a request to others; no such communication was authorized.

## Contemporary official-report lead

The official PCO commissions index lists the1928–1929Turgeon inquiry:
[Commissions of inquiry](https://www.canada.ca/en/privy-council/services/commissions-inquiry.html).
The direct machine request to that index timed out after45seconds; the web
retrieval exposed its link to the LAC archive. The link returned a200archival
disclaimer (`turgeon1929-archive.html`); its observed Continue script adds
`nodisclaimer=1`. Following that documented continuation yielded the actual
archive catalogue (`turgeon1929-archive-continued.html`) and its PDF link.

[Archived report catalogue](https://epe.lac-bac.gc.ca/100/200/301/pco-bcp/commissions-ef/turgeon1929-eng/turgeon1929-eng.htm?nodisclaimer=1)
and [actual1929report PDF](https://epe.lac-bac.gc.ca/100/200/301/pco-bcp/commissions-ef/turgeon1929-eng/turgeon1929-eng.pdf?nodisclaimer=1).

`turgeon1929-report-lac.pdf` is a valid47-page PDF (catalogued46printed pages),
2,843,950bytes. The entire OCR text was extracted and searched for the chapter
number, supplementary-provisions title,1927 and appendix/schedule terms. No
c124or ss19–20candidate was located. Its1927statutory references identify the
Inquiries Act c99; it is a financial-readjustment report, with historical
Manitoba boundary/financial quotations. This OCR search is not represented as
a new visual certification of every page.

Two government-publications PDF URLs initially returned200HTML archive notices,
not PDFs. Their raw bytes are preserved with `.html` names and metadata recording
the requested PDF URL and the final archive-notice URL:

- `turgeon1929-report-response.html`: requested
  `https://publications.gc.ca/collections/collection_2016/bcp-pco/Z1-1928-1-eng.pdf`.
  The LAC counterpart above supplied the real report successfully.
- `saskatchewan1935-report-response.html`: requested
  `https://publications.gc.ca/collections/collection_2024/bcp-pco/CP32-142-1935-1-1-eng.pdf`.
  A web finding showed a discussion of the1929Turgeon award; this request did
  not supply the1935report or any chapter124text. No statutory content is
  claimed from the notice.

## Additional constitutional-document collection lead

The [CLIC constitutional-acts index](https://www.clic-icdc.ca/constitutional-acts)
advertises a separate RSC1927c124 document. Both its index
(`clic-constitutional-acts.html`) and the linked
[`clic-manitoba-supplementary.pdf`](https://www.clic-icdc.ca/_files/ugd/855ab7_26f591b44a3048c9a97e6fe440b9c6b0.pdf)
were pinned. The PDF has only one page: title, ss1–4 and PartII/PartIII headings
with1992repeal footnotes. It contains neither former19nor20. A linked document's
1927chapter citation therefore does not by itself make it a pre-repeal witness.

## Scope of the negative result

These searches rule out the **retrieved public files** as witnesses for the
missing clauses. They do not prove that the court's unposted records, another
commission appendix, or an undigitized collection lacks the text. No contents
of unposted or inaccessible material have been reconstructed. No Manitoba node,
source-closure verdict, or full-coverage theorem was changed by this subtask.
