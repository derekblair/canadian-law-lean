# M2b Prairie source review

Source-stage record, 2026-12-09. This is author review, not independent legal certification.

| Row | Instrument | Source-chain finding |
|---:|---|---|
| 2 | Manitoba Act,1870 | Pending. Newly pinned Justice Table M identifies revision/repeal chains that the unaltered RSC1985 historical reprint does not itself consolidate. The official provincial1876 Legislative Council abolition instrument also requires reconciliation. |
| 12 | Alberta Act | Official bilingual RSC1985 AppendixII No20 supplies sections1–25 and all25 electoral divisions. Justice Table A records no direct textual amendments; CA1982 name modernization is applied. CA1930 s1 supplies an overriding rule, without directing deletion or textual substitution of original s21. Transcription complete; DERIVED closure, with the qualifications below. |
| 13 | Saskatchewan Act | Official bilingual RSC1985 AppendixII No21 supplies sections1–25 and all25 electoral divisions. Both authoritative languages of SI/2022-25 are now pinned; Schedule s1 repeals s24, with the s2 retroactive date1966-08-29. CA1930 qualification as for Alberta. Transcription complete; DERIVED closure, with the qualifications below. |

The former pending ledger's `ss.1–27` description for Alberta and Saskatchewan was incorrect. Both source texts end with section25, then their electoral Schedule. This is a source-census correction, not a deletion of provisions.

## Manitoba: why the historical reprint is insufficient

The Justice Table M entry records: ss1,4,5,25,27–29,31,33,36 omitted and repealed by RSC1886; s3 consolidated in RSC1886 c12 s1 and omitted/repealed by RSC1906; ss30 and34 consolidated in RSC1886 c47 s3 and omitted/repealed by RSC1906; s32 consolidated through RSC1886 c48 s2, RSC1906 c99 ss21–22 and RSC1927 c124 ss19–20, with successor repeal1992 c1 s146, ScheduleIX item35; s35 repealed1875 c49 s76; s20 repealedCA1982 Schedule row2. RSC1985 nevertheless prints the historical wording. An unqualified copy of that appendix would therefore overstate current textual closure.

The final follow-up pinned the general 1886/1906/1927 revision authorities,
the current bilingual statutory-successor repeal, and current provincial
legislation. The 1886 repeal is expressly qualified by Parliament’s legislative
authority and savings. Manitoba-specific disposition and successor clauses
and their constitutional effect still require reconciliation. An English
1876 scan was acquired from a labelled secondary host; its complete authentic
bilingual transformation chain remains unclosed. See
`data/m2b/manitoba-followup.md` and the live inventory for the exact residual
work; the follow-up supersedes the earlier acquisition-stage account below.

The federal table also cannot by itself settle the provincial1876 abolition of the Legislative Council and its effects on ss9–13. The search identified that issue in historical and academic materials, but no authoritative enacted1876 text has yet been pinned. No nodes are emitted for Manitoba while these links remain unresolved. This states an exact unclosed chain, not a claim that the material does not exist.

The later author-team follow-up in `data/m2b/manitoba-followup.md` now pins
official general revision authorities for1886,1906 and1927, the bilingual
1992 repeal endpoint of the ordinary successor, and current bilingual
provincial Assembly legislation. The1886 repeal is expressly limited by
Parliament's legislative competence. Exact Manitoba disposition entries and
successor clauses, their reconciliation with CA1871s6 and the original
constitutional text, and an authenticated bilingual1876 enactment remain
unclosed. The expanded evidence and precise gaps are propagated from row2
of the source-decision record; they do not change its pending status.

## Natural-resources override

CA1930 s1 (RSC1985 physical PDF p334) gives the scheduled agreements force of law notwithstanding earlier constitutional Acts, Canadian legislation, Orders in Council and terms of union. Its wording does not replace Alberta/Saskatchewan s21. The source-derived original instrument clauses can be retained only with an explicit qualification that their continuing text is subject to the later agreements; they must not be presented as today's allocation of provincial resources. Detailed agreement changes belong to the CA1930 package.

## Acquisition and provenance

New raw files and individual URL/retrieval/SHA256 records are in `sources/m2b/prairies/`. Existing RSC1985, TableA, TableS and CA1982 sources retain their original M2 manifests. HTTPS connections from the local client repeatedly reset; successful official HTTP endpoints are recorded with their actual scheme. Source text was also checked using web retrieval. No archive response is treated as legislation.

`data/m2b/prairies-transcription.json` and `*-bbox.html` are derived text-layer working records, not downloaded source snapshots. The generation script keeps bilingual page/column boundaries separate. The final emitted Alberta and Saskatchewan rows are now reviewed and closed at the stated derived-instrument scope. Manitoba remains pending.


## Completed transcription and emission

All36 physical RSC1985 pages281–299 and301–317 were rendered and visually inspected, including every electoral description in both languages. The extractor separates main text from marginal notes by word coordinates and type size; this matters because the PDF text layer sometimes merges both columns or appends marginal-note words to a body line. Exact source pages accompany each node. Printed section25 is the final section of each Act. Each Schedule contains25 separately represented descriptions.

| Instrument | Nodes | English / French | inForce / repealed / spent |
|---|---:|---:|---:|
| Alberta Act |138|69 /69|68 /0 /70|
| Saskatchewan Act |138|69 /69|66 /2 /70|

Each language has one root, long title, preamble,25 sections,11 numbered subclauses,4 lettered paragraphs and26 Schedule nodes. Numbered parent nodes with children have empty container text; the statutory text occurs in their child fragments rather than being counted twice. Section17's first clause includes its quoted substitute for CA1867s93(1), distinct from that host provision.

Saskatchewan24 contains the exact authoritative repeal sentence in each language, and retains the obsolete provision under historical provenance only. The1966-08-29 retroactive date is separate metadata and status evidence. It does not create a current CPR exemption node.

The stated current text is the surviving wording of each scheduled instrument, qualified by later independent laws. `inForce` means unrepealed instrument text; it does not make1905 grant amounts, initial Senate numbers, electoral divisions, or federal land ownership present facts. Initial and explicitly time-limited arrangements use editorial `spent`: sections4,5,7,13–15,25;6(1);20(2); and the founding electoral Schedule. Independent CA1907 grants and CA1930 natural-resources overrides are recorded without rewriting the original text. These statuses are editorial classifications, not judicial conclusions.

## Preserved bilingual source differences

The corpus does not claim bilingual semantic equivalence or geometric closure. Visual checks found substantive differences in the printed bilingual source which were retained:

- Alberta3 French does not reproduce the English express exception for variation by this Act (physical p282).
- Saskatchewan2 French contains the printed phrase `en conformité du méridien` around its second-meridian description and later refers to `le dit parallèle`; this is not silently repaired to match the English (p302).
- Alberta Schedule8 (Rosebud), French prints38es townships where the corresponding English segment has28th townships (p293).
- Saskatchewan Schedule7 (Saltcoats), French lacks the English east-boundary phrase in the segment leading north to township34 (p311).

These are transcription findings, not determinations that one language prevails. Cadastral references to survey sections and geographic parts are explicitly excluded from statutory cross-reference extraction. The statutory Schedule heading's reference to section13 remains resolvable.

OCR-only corrections and normalization rules are recorded in `data/m2b/prairies-corrections.json`. The correction log includes termination, Pacific, province, liabilities, mutatis and quotation-mark errors verified on rendered pages; ordinal I/l/1 confusions and line-wrap spacing are normalized. Original source wording differences remain unchanged. Reproduce with `python3 tools/m2b_prairies.py`; it reads frozen source decisions, hashes every normalized emitted text and checks the complete1–25 section and1–25 electoral censuses in both languages.
