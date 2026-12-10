# M2b source review: Ontario boundary, resources, Newfoundland

Raw sources have adjacent `.metadata.json` files recording the successful URL,
retrieval timestamp, byte length and SHA-256. Files ending `.response.html` are
archive notices, not statutes. Failed acquisitions remain in
`data/m2b/brn-acquisition.json`. The reproducible generator is
`tools/m2b_boundary_resources_newfoundland.py`; reviewed PDF transcriptions and
source decisions are in `data/m2b/brn-transcription.json` and
`data/m2b/brn-source-decisions.json`. No network request or OCR runs during node
regeneration. Reference interpretations are separately maintained in
`tools/m2b_brn_reference_rules.py`.

| Row | Document | Present verdict |
|---:|---|---|
| 10 | Canada (Ontario Boundary) Act, 1889 | Closed: complete English preamble, sections 1–2 and address Schedule; 13 nodes. |
| 16 | Constitution Act, 1930 | Closed: 711 nodes, 357 English and 354 French statutory witnesses. The separate Table S 1930 c. 51 citation is an evidenced index anomaly, described below. |
| 21 | Newfoundland Act | Closed: 248 nodes, 233 English and 15 limited Canadian-enacted French witnesses/containers. All 50 Terms, electoral Schedule and grant table included. |

## Ontario: boundary changes do not erase the original instrument

The complete original Chapter 28 is pinned in
`sources/m2/complex-ontario1889-uk.pdf`; adjoining chapters on the scanned pages
are excluded. The transcription was compared with RSC 1985 Appendix II No. 16,
PDF pages 265–267. The government compilation
`ontario1912-official-compilation.pdf`, PDF pages 186–187, supplies the full
Ontario Boundaries Extension Act, S.C. 1912, c. 40. Its section 2 adds territory
in addition to the existing province; it does not substitute wording of the
1889 Act. The earlier SCC-hosted factum excerpt had an ellipsis and was not
sufficient for that determination.

The complete official annual statutes in `ontario1950-officialprint.pdf`, PDF
pages 117–118 (printed 107–108), supply S.C. 1950, c. 16. This changes the
1912 description. `ontario1954-officialprint.pdf`, PDF pages 39–42 (printed
25–28), supplies S.C. 1953–54, c. 9: its section 2 independently declares the
surveyed Ontario–Manitoba boundary and alters provincial limits accordingly.
Neither Act directs a textual substitution in the 1889 Act or its address.
These two editions are official King's/Queen's Printer editions digitized by
University of Toronto and retrieved from Internet Archive; the download host
is not a government publisher.

Consequently every Ontario node expressly says that the retained 1889 wording
alone does not state the present boundary. Ordinary RSC French translation is
not represented as an authoritative French enactment of this Imperial Act.

## Resources: four agreements and all attached material

The Imperial body is transcribed from RSC 1985 Appendix II No. 26, PDF pages
333–335, applying the bilingual replacement of section 3 enacted by CA 1982
section 53 and Schedule item 16. Its section 1 confirms all four agreements
notwithstanding the 1867 Act, amendments, Canadian Acts and union instruments.
Section 2 supplies Alberta's equal-rights qualification in relation to
Saskatchewan; it is not silently folded into a fabricated agreement paragraph.

The scheduled agreement witnesses come from Justice Canada's federal approval
Acts at immutable repository revision
`855cdfc65207a6906c414e09a77d7f93267c5356`, also used for the M2 source pin:

| CA1930 scope | Justice approval Act | Current numbered agreement census | Attached material |
|---|---|---|---|
| `schedule/1` | Manitoba, T-10.47 | 1–25 | Complete 15 November 1922 Canada–Ontario–Manitoba Winnipeg River agreement, with its nested alternatives and signatures |
| `schedule/2` | Alberta, A-10.6 | 1–25, including 19a | Eight parks/reserves and every associated Order in Council entry |
| `schedule/3` | Saskatchewan, T-10.49 | 1–28, including 20A | No original attached sub-schedule; the 1931 related provision is provenance, not a newly invented 1930 sub-schedule |
| `schedule/4` | British Columbia, T-10.48 | 1–27 | Schedule One: 48 wharf locations, plus initials; Schedule Two: four complete national-park descriptions, plus initials |

All four English and French XML files are pinned separately. The files declare
current-to dates in July 2025. Their repeated `2003-01-01` metadata is a database
version date, not an asserted commencement or amendment date. Current Justice
HTML and public-statute tables were also acquired where retrievable. Each
source `Text` in these schedules is represented in a node or table cell, except
the three paragraph 7 texts intentionally replaced by the 1961 amendments.
This coverage check excludes editorial footnotes and historical notes, which
remain provenance rather than legislative text.

French authority is deliberately qualified. The French agreement witnesses are
the wording of schedules to bilingual Canadian approval statutes. That is the
statutory source of their inclusion. Their presence does not prove enactment of
a French version of the Imperial Constitution Act, 1930, or independent
constitutional co-authority of that French agreement wording. The French Act
container has no invented translation of sections 1–2 or the Imperial preamble.
The 1961 French federal schedules explicitly label their agreement text
“Traduction”; the corpus preserves the statutory schedule witness and does not
assert that French was the original negotiated language. Only the separately
enacted CA1982 section 3 replacement is asserted as an authoritative French
replacement of an Imperial-body provision. These qualifications are attached to
the French nodes as well as the document ledger.

Justice's Manitoba agreement incorporates the 1938, 1948 and 1951 changes;
Alberta incorporates 1938, 1945 and 1951 changes; Saskatchewan incorporates
1938, 1947, 1948 and 1951 changes. Their source historical notes are retained.
The original approval Acts still print the older school-land paragraph 7.
They cannot alone justify the complete current derivation.

S.C. 1960–61, c. 62 expressly substitutes paragraph 7 through its three
scheduled agreements: A is Manitoba, B Alberta, C Saskatchewan. The generator
uses each agreement's final replacement paragraph 7, not the earlier paragraph
quoted in its recital. Both federal language witnesses are pinned. The
concurrent provincial approval condition is evidenced by:

* Manitoba's current bilingual C.C.S.M. N70, section 1 and Schedule.
* Alberta's official Bill 18, including the exact approval provision, together
  with its official 1962 Journal recording passage and Royal Assent on
  30 March 1962, PDF pages 101 and 103–104.
* Saskatchewan's official 1962 Journal recording Bill 38's Royal Assent on
  14 April 1962, PDF pages 178–180; the closing speech on page 181 identifies
  ratification as the final step giving full control of school lands and fund.
  Official Hansard, 26 March 1962, pages 42–46, identifies Bill 38 as this
  school-land agreement and describes its replacement wording.

Exact locators and source qualifications are in
`data/m2b/ca1930-prairies-research.json` and
`M2B-PRAIRIES-CA1930-FOLLOWUP.md`. Separate provincial annual chapters were not
acquired; the approval conclusion rests on these official records rather than
secondary chapter-number locators.

The complete Alberta 1931 and 1941 supplemental Acts were visually checked in
King's Printer annual editions acquired from Wikimedia mirrors of Internet
Archive scans. The 1931 Act, c. 15, applies an October 1 rather than August 1,
1930 date-reading rule. The 1940–41 Act, c. 22, supplies a separate Minnewanka
and Anthracite licence exception while retaining the area in Banff National
Park. These are qualifications, not instructions replacing numbered original
paragraphs. Their French annual editions and original provincial ratification
chapters were not acquired; no French amendment is invented and no precise
1941 commencement day is asserted. Saskatchewan's 1931 c. 51 date-reading rule
is pinned in both federal languages. The separately listed **1930 c. 51 was researched as a distinct entry**, not silently treated as a typo. The original annual statute, pinned as `canada-statutes-1930-private.pdf`, PDF page 5, is an Act respecting the Algoma Central and Hudson Bay Railway Company, assented to on 30 May 1930. Its title and entire operative section were rendered and read. The September 1930 session table of contents, in `canada-statutes-1931.pdf`, PDF page 11, lists only chapters 1–3, concerning unemployment and customs. Thus the Justice Table S resource-law citation disagrees with the actual annual enactment. This is retained as a source-index fault; no additional resource amendment is invented and no unproved correction of the index is asserted. The actual 1931 c. 51 resource agreement is independently pinned and applied.

## Newfoundland: exact amendments and source corrections

The base is the complete official UK enacted XML, checked against RSC 1985
Appendix II No. 32, PDF pages 393–415. It contains sections 1–3, all 50 Terms,
the twelve-year grant table in Term 28(1), and the complete seven electoral
division descriptions. Current Justice Table N separately identifies section
3, Term 17, the province-name substitution, and Terms 33, 38, 42 and 46.

CA1982 replaces section 3 and updates constitutional short-title references;
the collective reference “Constitution Acts, 1867 to 1940” follows the express
RSC notes concerning the repealed 1943 and 1946 Acts. SI/88-11 renumbers section
3 as 3(1), adds bilingual 3(2), and amends Term 17. SI/97-55 wholly replaces
Term 17; SI/98-25 wholly replaces it again with three paragraphs. Only that
last replacement, with the 2001 name change, is emitted as the current Term 17.
The 1987 and 1997 sources are official bilingual reprint scans hosted by the
non-government PrimaryDocuments mirror; this hosting is disclosed. The 1998
and 2001 sources are actual official Gazette extra PDFs. The regular January
1998 Gazette only points to the extra and is not substituted for it. The
February 1998 erratum changes the 1997 proclamation's introductory formula,
not its education wording. Gazette amendment pages were rendered and inspected.

SI/2001-117 section 1 changes the exact phrase “Province of Newfoundland”
throughout the Terms. Sections 2–5 separately change the single expression in
Term 33(g), veterans in Term 38, merchant seamen/seaman in Term 42, and the first
Newfoundland occurrence in Term 46(2). The generator does not rename every
historical occurrence of “Newfoundland”. French coverage is limited to section
3(1)–(2), Term 17(1)–(3), and six enacted replacement strings from the 2001
amendment, with empty structural containers. No complete French translation of
the UK Act is manufactured.

**Correction of the inherited source ledger:** M2's pending row said that
Statute Law Revision Act 1950 repealed Newfoundland section 2 and that the RSC
source recorded that repeal. RSC page 394 actually prints the complete section
2. The UK repealer is Statute Law (Repeals) Act 1969, c. 52, section 1 and
Schedule Part VI, effective 1 January 1970 under section 7(2), now separately
pinned. That UK repeal is not automatically imported as a deletion from the
Canadian constitutional witness. Section 2's full Canadian wording is retained
and marked `spent` as an explicit editorial classification of its one-time
repeal at Union of the 1933 Newfoundland Act (except its section 3). This is not
a theorem of territorial repeal or of present legal effect.

The following UK XML transcription artifacts were corrected against the RSC
print; corrected substantive nodes cite the RSC source:

| Location | Raw XML artifact | Reviewed reading |
|---|---|---|
| Term 6(3) | Appended “Provincial Constitution” in provision text | Separate heading; removed from the provision |
| Term 14(2) | `re-: establish` | `re-establish` |
| Term 23 | `Act..` | `Act.` |
| Term 24(1) | `thing, pr period` | `thing, or period` |
| Term 28(2) | `Province- of Newfoundland` | `Province of Newfoundland`, then the exact 2001 substitution |
| Term 29 | `the. financial position` | `the financial position` |
| Term 30 | `of the, judges` | `of the judges` |
| Term 38(b) | `of ah Allied country` | `of an Allied country` |
| Term 38(d) | `equal to. the` | `equal to the` |
| Term 28 table | `Eleventh` | `Eleventh year`, confirmed visually on RSC PDF page 405 |

The extraction also separates the electoral Schedule's introduction from its
seven descriptions instead of duplicating them in the parent node. Table
headings and cells remain explicit. Hashes cover each final normalized node
text, not OCR output or concatenated descendants.

## Reference audit and limits

An isolated all-closed run of the common extractor reports zero missing
targets and zero unclassified subdivision-keyword candidates. It checks each
exact source span, target identity, language fallback, status and territorial
qualification. Two silent wrong-context resolutions were found and corrected:
“this Act” inside quoted Alberta/Saskatchewan section 21 points to the respective
founding Act, and “paragraphes (1) ou (2)” inside the 1922 Winnipeg River
agreement points to its two alternatives, not the outer 1930 Manitoba and
Alberta agreements. A further bilingual review confirms that “the last preceding clause” / “la clause précédente” in Manitoba paragraph 12 and Alberta/Saskatchewan paragraph 11 points internally to Manitoba paragraph 11 or Alberta/Saskatchewan paragraph 10. The separately incorporated paragraphs 1–6 and 8 belong to the Canada–Ontario agreement of 24 March 1924, confirmed by 14–15 George V, chapter 48, and remain external; the earlier annotation’s 1894 date was incorrect. Foreign statutes and non-scheduled Canadian statutes remain
typed external references; unsupported provision identities are not fabricated.

A second independent token-and-context review found seven omitted Newfoundland
word-number Term citations, now recorded as twelve target relations. The narrower
Term 34 reference to Term 33(j) and eight nested or self-referential paragraph
occurrences retain their precise scope. French Term 17(1)'s “la présente clause”
points to the Term 17 container. Named Terms of Union references in the Act's
long title, preamble, sections 1, 2 and 3(2), and schedule preamble point to the
schedule. The French section 3(2) reference points only to its limited structural
French container, without asserting a complete enacted French translation.
Printed Terms headings are explicitly excluded as self-labels. In the schedule
preamble, descriptions of the earlier proposed terms and negotiations are
excluded with reasons; the final “terms hereinafter set forth” is an internal
schedule reference.

The sixteen English/French CA1930 clause-token occurrences were checked in
context. The six references to clause three in Manitoba, Alberta and Saskatchewan
paragraph 5 concern the Crown–Hudson's Bay Company agreement of 23 December
1924, approved by P.C. 2158 of 19 December 1924, and remain external. British
Columbia paragraph 9's “this clause” resolves to itself, and paragraph 14's
“foregoing clauses” resolves to paragraphs 1–13. The four agreements' later
variation clauses refer to all preceding numbered provisions, including current
Alberta paragraph 19a and Saskatchewan paragraph 20A. The separate park-only
references in Saskatchewan paragraph 17 and British Columbia paragraph 20 resolve
only to paragraphs 14–16 and 14–19 respectively, in both retained languages.

Newfoundland Term 6(2)'s “the foregoing” and Term 24(2)(a)'s “foregoing
restriction” refer to preceding text within their own paragraphs. Term 34(d)'s
“foregoing provisions” refers to paragraphs 34(a)–(c). Term 24(2)'s “following
conditions” is explicitly recorded as a structural introduction to its three
children, already represented by parent-child relations. The final isolated
joined audit scans 1,624 new nodes and records 562 internal occurrences, 982
occurrence-target pairs and 274 external occurrences, with no missing targets or
unclassified candidates. Of those occurrences, 179 internal and 177 external
belong to these three owned documents. The exact counts and fifteen newly
reviewed anaphoric occurrences are recorded in `data/m2b/brn-validation.json`.
These checks bound the reviewed syntax and context; zero candidates is not a
proof that unrestricted natural language contains no other possible references.

The structural census retains unrepealed temporal and conditional wording. It
does not establish present boundary lines, land ownership, continuing election
arrangements, jurisdiction in a concrete case, or judicial interpretation.
