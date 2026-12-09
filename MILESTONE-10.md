# MILESTONE 10 — M2b source acquisition and nine-document inventory

Recorded UTC: 2026-12-09T23:36:56.755699+00:00.
Owner: Derek. Author lane: canadian-law-m2b. Base: 01a04743 (merged M2).

All nine pending records have been replaced with explicit M2b source investigations.
The 96 raw snapshots are verified by URL, retrieval timestamp, byte count and SHA-256.
The source milestone does not mark transcription-in-progress documents closed: the corpus still
contains the unchanged 889 M1 and 198 M2 nodes. Closure verdicts follow completed integration.

| Row | Document | Source-stage state |
|---:|---|---|
| 2 | ManitobaAct1870 | Justice Table M expressly records Manitoba ss1,3–5,25,27–34,36 revision/repeal histories, s35 repeal1875 c49 s76, and s32 successor repeal1992 c1 s146 ScheduleIX item35. The corresponding1886/1906 revision/repeal instruments and successor texts have not been pinned and reconciled with the unchanged historical RSC1985 AppendixII text.; The provincial1876 Legislative Council abolition alters the current application of ss9–13; its official enacted text and relationship to the federal constitutional text must be reconciled. Current federal TableM alone does not close provincial changes. |
| 3 | RupertLandOrder1870 | Full provision transcription and audit of the Order, fifteen conditions and Schedules A–C, including the complete post/acreage table, remain to be integrated. The official RSC1985 base and current CA1982 renaming chain are pinned; no direct textual amendment was identified. |
| 4 | BritishColumbiaTerms1871 | Full provision transcription and audit of the Order, first-election districts, fourteen Terms and the complete scheduled address remain to be integrated. |
| 6 | PrinceEdwardIslandTerms1873 | Officially hosted complete bilingual text of SI/94-50 (Canada Gazette Part II vol128 no9, 4 May1994, pp2021–2022) remains unpinned. The complete printed bilingual Gazette scan is pinned from PrimaryDocuments, a secondary host, and the official TableP identifies SI/94-50. Official Intergovernmental Affairs summaries corroborate the fixed-crossing clause but do not reproduce the complete proclamation/toll clause; they do not close the missing promulgated-source link. Justice fulltext/PDF endpoints fail; LAC pre1998 record access returns403. No node is promoted on this weaker chain. |
| 10 | OntarioBoundaryAct1889 | Full Ontario1912 c40 source still required: SCC-hosted Ontario minister factum Appendix excerpts section2 boundary description with ellipsis. Complete1950 c16 and1953-54 c9 original official prints acquired through University of Toronto digitization/Internet Archive; they change independent boundary instruments, not wording of1889 ss1–2/Schedule. Transcription of1889 complete base awaits node stage. |
| 12 | AlbertaAct1905 | Bilingual transcription and provision integration under review; official source chain identified. |
| 13 | SaskatchewanAct1905 | Bilingual transcription and provision integration under review; official source chain identified. |
| 16 | CA1930 | Newly located Justice current Alberta approving Act A-10.6 has amended scheduled agreement; reconcile with CA1930 Schedule(2), obtain authentic French counterpart, and compare separate1961 school-land amendment.; Acquire current federal Manitoba T-10.47 and Saskatchewan T-10.49 scheduled agreements in authentic languages plus British Columbia Railway Belt/Peace River Block agreement, reconcile all with1985 constitutional schedules and their later alterations. Complete schedules/subschedules and current-source qualification required before closure. |
| 21 | NewfoundlandAct1949 | All named amendment texts acquired, but1987/1997 bilingual official reprint scans are held on PrimaryDocuments mirror rather than government host; provenance must be stated and authentic text visually checked. Apply s3 renumbering/new s3(2) (1987), Term17 (1997 then1998),2001 replacements through Schedule and Terms33/38/42/46; check complete electoral Schedule and RSC1950 s2 repeal before emitting nodes. |

Evidence: `sources/MANIFEST.json`, `data/m2-inventory.json`, `PIN-MANIFEST-M2.md`,
`M2B-PRAIRIES-SOURCE-REVIEW.md`, `M2B-UNION-ORDERS-SOURCE-REVIEW.md`, and
`M2B-BOUNDARY-RESOURCES-NEWFOUNDLAND-SOURCE-REVIEW.md`.

Offline source-manifest validation and source assembly both exited 0. No Lean build
is claimed for this source-only milestone. No installation or authentication change occurred.

Source-host distinctions (including university-hosted official scans and secondary Gazette copies)
are retained in the package reviews; they are not silently relabelled official-host consolidations.
