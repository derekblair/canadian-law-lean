# M2 independent source feasibility review

Date: 2026-12-09. Owner: Derek. Scope: source availability and current-text
qualification only. This is a research record, not a legislative source snapshot.

## Judgment

The checked routes have not yielded a verified complete set of **current
Justice Laws consolidations** for the 29 additional schedule documents required
by `/tmp/brief-canadian-law-m2.md`. This is a source-contract blocker, not a
Lean/toolchain blocker and not a proof that such consolidations cannot exist.

The Department of Justice's French Constitutional Drafting Committee pages
provide historical English texts and proposed French texts. They are valuable
base-source evidence but cannot silently be relabelled current consolidations.
Current Justice amendment instruments and endnotes demonstrate material changes
after the Committee's report. A generated consolidation from official historical
texts plus a comprehensively audited amendment chain is a credible *different
source method*. It does not itself satisfy a requirement to snapshot each
document's published current Justice consolidation. Parent should seek a source
policy change or a supplied verified consolidation set before claiming the
first snapshot/counts milestone complete.

## Routes checked and outcomes

| Route | Exact endpoint | Outcome and limit |
|---|---|---|
| Justice constitutional foreword | https://laws-lois.justice.gc.ca/eng/Const/Const_index.html | Successfully read through web retrieval. The foreword expressly describes its consolidation as CA1867, Canada Act 1982 and CA1982. Other enactments and orders are referred to Appendix II of the RSC1985 and annual statutes. This does not supply separate complete current texts of the additional scheduled documents. |
| Current constitutional text/endnotes | https://laws-lois.justice.gc.ca/eng/Const/FullText.html | Successfully read. Includes schedule inventory, selected historical/current quotations and amendments; not a standalone consolidation of each schedule document. |
| Justice consolidated Acts, M | https://laws-lois.justice.gc.ca/eng/acts/M.html | Successfully read, date modified 2026-11-26. Relevant alphabetic block has Manitoba Claim Settlement Implementation Act, Manitoba Natural Resources Act and Manitoba Supplementary Provisions Act; no Manitoba Act, 1870 entry. |
| Justice consolidated Acts, S | https://laws.justice.gc.ca/eng/acts/S.html | Successfully read through official alternate hostname. Relevant block contains Saskatchewan Natural Resources Act(s) and Saskatchewan Treaty Land Entitlement Act; no Saskatchewan Act entry. |
| Justice consolidated Acts, N and C | https://laws.justice.gc.ca/eng/acts/N.html and https://laws.justice.gc.ca/eng/acts/C.html | Web retrieval succeeded but supplied bounded page excerpts; subsequent text-find calls failed. These were investigated but this review does not claim a complete negative census from them. |
| Justice consolidated Acts, A | https://laws-lois.justice.gc.ca/eng/acts/A.html ; https://laws.justice.gc.ca/eng/acts/A.html ; https://www.laws-lois.justice.gc.ca/eng/acts/A.html | Web retrieval failures on checked host variants. A failed request is not evidence of absence. |
| Justice complete Acts index | https://laws-lois.justice.gc.ca/eng/acts/ and https://laws-lois.justice.gc.ca/eng/acts/index.html | Web retrieval failures; not relied on as an absence proof. |
| Public Statutes table, N | https://laws-lois.justice.gc.ca/eng/TablePublicStatutes/N.html | Current indexed result supplies Newfoundland amendment history, including schedule-wide and Terms 17, 33, 38, 42 and 46 substitutions in 2001. It is a legislative-history table, not the full consolidated Act. |
| Public Statutes tables, A and S | https://laws-lois.justice.gc.ca/eng/TablePublicStatutes/A.html and https://laws-lois.justice.gc.ca/eng/TablePublicStatutes/S.html | Retrieved via web, described as updated through chapter 22 of Statutes 2026 and Gazette II vol.160 no.19; bounded excerpts did not expose target entries, and later finds failed. No complete target amendment census claimed. |
| Public Statutes table, M | https://laws-lois.justice.gc.ca/eng/TablePublicStatutes/M.html | Web retrieval failed in this audit. Parent/other researcher may have independent saved evidence. |
| Direct local retrieval check | The five laws-lois endpoints for Acts A/N/S and Public Statutes A/S above | Python urllib requests with 20-second timeouts each returned connection reset by peer. Independent web results did retrieve some of those pages; local network failure does not negate the web evidence. |
| DOJ Committee enactment pages | https://justice.gc.ca/eng/rp-pr/csj-sjc/constitution/lawreg-loireg/p1t121.html?wbdisable=true | Alberta historical enactment successfully indexed/read. The page reproduces the 1905 enactment and belongs to the Committee report collection, not Justice's current Acts consolidation series. |
| Provincial official sources | Alberta King's Printer, Manitoba Laws and Saskatchewan Publications searches | General official legislation catalogs found, but no verified current full text of the federal province-creating Acts obtained. Provincial legislative catalogs should not be treated as automatically containing those federal Acts. |
| Other official historical source route | UK legislation and RSC1985 appendices | Potential base-source/cross-check routes; neither a UK current-in-UK status nor a 1985 historical reprint establishes current Canadian consolidation. This reviewer did not claim to complete those full-text retrievals. |

Firecrawl's unavailable authentication was established in the parent research.
No installation, authentication alteration, protection bypass, or CanLII retry
was performed by this reviewer.

## Concrete current-text counterexamples

1. **Saskatchewan Act, section 24.** The Justice consolidation of
   [Constitution Amendment, 2022 (Saskatchewan Act)](https://laws-lois.justice.gc.ca/eng/regulations/SI-2022-25/FullText.html),
   SI/2022-25, was successfully read. Its schedule section 1 repeals section 24
   and section 2 makes the repeal retroactive to August 29, 1966. The page
   reports currency through 2026-10-29 and last amendment 2022-05-06. An older
   source's unmarked section 24 must therefore not be loaded as currently in
   force. This gives a concrete status and temporal-rule difference requiring
   integration before exact current counts are meaningful.
   The parallel source researcher verified that
   [the Committee's Saskatchewan enactment page](https://www.justice.gc.ca/eng/rp-pr/csj-sjc/constitution/lawreg-loireg/p1t131.html)
   still prints section 24; see `data/m2-research-notes.md`.

2. **Newfoundland Terms of Union, Term 17.** Current Justice CA1867 endnote 50
   quotes the current three-subsection education term and separately quotes
   earlier 1997 and 1987 versions and the original wording. Its provenance
   attributes the current term to the 1998 amendment, SI/98-25, and 2001
   amendment, SI/2001-117. A Committee-era reproduction cannot be used unchanged
   as the current text. See the
   [Justice full text](https://laws-lois.justice.gc.ca/eng/Const/FullText.html)
   and official PDF endnote discussion
   [CONST_TRD.pdf](https://laws-lois.justice.gc.ca/pdf/const_trd.pdf).

3. **Newfoundland place-name substitutions.** Justice's current Public Statutes
   N table records SI/2001-117 substitutions throughout the schedule and
   separately for Terms 33, 38, 42 and 46. Updating only Term 17 would leave
   the rest of an older version stale. The table is evidence that an amendment
   chain is necessary, not sufficient evidence that all later changes have
   been enumerated. Direct web retrieval of the SI/2001-117 and SI/98-25
   `FullText.html` endpoints failed in this review; their existence and effects
   are independently described by the successful Justice table/endnote reads.

These are differences between historical and current source states, not
accusations of an error in an official publication. Historical versions should
retain their date and provenance labels.

The parallel source research also checked the
[Committee introduction](https://justice.gc.ca/eng/rp-pr/csj-sjc/constitution/lawreg-loireg/intro.html?wbdisable=true),
which distinguishes proposed French redrafts from existing official French
texts even for Canadian enactments already enacted bilingually. Thus obtaining
both languages from the report would not by itself satisfy the brief's
authoritative-parallel-text requirement.

## What can safely proceed

The 30-row schedule inventory can be frozen from the Justice schedule, including
the six entries expressly repealed by the schedule and the Part-I-only scope of
1965, 1974 and 1975 No.1. M1 already represents row 1, leaving 29 additions.
Source snapshots and an honest source-coverage ledger can be preserved. No
complete current provision counts, bilingual force-of-law census, or
section-52(2)(a)+(b) corpus coverage theorem can be certified from the evidence
obtained by this review alone.

To resume within the original source policy, locate or supply the complete
per-document current Justice consolidation set. To resume by reconstruction,
explicitly revise the source method to accept audited derived consolidations
and verify every amendment, repeal, territorial qualification and authoritative
language source before making completeness claims.
