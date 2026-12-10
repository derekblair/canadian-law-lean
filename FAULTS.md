# Fault and qualification catalogue

The original M1 catalogue has **21 numbered findings (F001–F021)**; M2 adds
16 findings, M2b adds 13, M2c adds 5 and M2e adds 7: 62 catalogue findings in total. These counts include
source inconsistencies, retained historical references, translation
differences, false proposed generalizations, and engineering/provenance
limitations. It is **not** a count of invalid laws or judicial conclusions.
No source text is silently corrected.

The primary evidence is the pinned [English Justice office consolidation](sources/semantics/61997ed1.html)
and [French Justice office consolidation](sources/justice/fra-fulltext.html).
Act-qualified keys below identify records in [the extracted corpus](data/corpus.json).
Numbered endnotes are reproduced in [English](data/endnotes-en.json) and
[French](data/endnotes-fr.json); these are provenance evidence, not additional
enacted corpus provisions. Source URLs and hashes are in the
[source manifest](sources/MANIFEST.md).

## F001 — Section 37's listed allocations sum to 309, not its stated 308

**Kind:** confirmed arithmetic inconsistency in the office consolidation.
**Provision:** `CA1867/37`.

The listed counts for Ontario, Quebec, Nova Scotia, New Brunswick,
Manitoba, British Columbia, Prince Edward Island, Alberta, Saskatchewan,
Newfoundland, Yukon, Northwest Territories and Nunavut are respectively
`106, 75, 11, 10, 14, 36, 4, 28, 14, 7, 1, 2, 1`.
Their sum is **309**, whereas the same sentence states **308**. The
Northwest Territories is assigned two and Nunavut one in that text.
Both the HTML snapshot and the official PDF (physical page 23) reproduce
the inconsistency, so it is not introduced by the HTML parser.
The retained `CA1867/51/2` text independently assigns **one** member to
the Northwest Territories, which conflicts with s. 37's displayed two.

Endnote 20 attributes the displayed figures to s. 51 under the
*Constitution Act, 1985 (Representation)*, S.C. 1986, c. 8, Part I,
the *Constitution Act, 1999 (Nunavut)*, S.C. 1998, c. 15, Part 2,
and readjustments under the *Electoral Boundaries Readjustment Act*.
The endnote does **not** identify which editorial revision introduced
the inconsistent combination. This finding makes no claim about the
current number of constituencies or occupied Commons seats.

## F002 — Section 80 has no effect despite remaining in the consolidated body

**Kind:** operative-status qualification and extraction correction.
**Provision:** `CA1867/80`; endnote 36.

Endnote 36 says that *An Act respecting the electoral districts*,
S.Q. 1970, c. 7, provides that s. 80 no longer has effect. A rule that labels
every unrepealed body paragraph `inForce` therefore misclassifies this
section. The retained-node classification has been corrected to `spent`,
with the endnote as its explicit basis. This also changes the
interpretation of the reference candidate discussed in F003: its source
is not a live provision merely because the office consolidation prints it.

## F003 — Both spent electoral schedules remain cited

**Kind:** historical references to spent text; retained, not unresolved.
**Provisions:** `CA1867/40/1 → CA1867/schedule/1` and
`CA1867/80 → CA1867/schedule/2`.

Section 40's Ontario paragraph refers to the First Schedule. Endnote 21
marks s. 40 spent and explains that electoral districts are now established
under later legislation; endnote 78 marks the First Schedule spent and
cites Ontario's *Representation Act*, R.S.O. 1990, c. R.26. Section 80
still cites the Second Schedule, retained as spent under the frozen corpus
decision, while its own non-operative status is established by endnote 36
(F002). The First Schedule citation is thus spent-source to spent-target;
the Second Schedule citation is classified the same way after F002.
Neither citation justifies deleting its target.

## F004 — Section 54 continues to refer to repealed Part IV

**Kind:** expected repeal instruction retained in the consolidation.
**Provisions:** `CA1982/54 → CA1982/part/IV`, both languages.

The English text mentions Part IV twice and the French text once.
Reference records `I0196`, `I0200` and `I0321` therefore identify three
occurrences, not three distinct defects. Endnote 100 explains that Part VII
came into force on 17 April 1982 and Part IV (s. 37) was repealed on
17 April 1983 under s. 54; endnote 106 cites the commencement proclamation
SI/82-97. The retained repeal mechanism is not a failed reference and does
not establish that Part IV remains in force.

## F005 — Modernization instructions intentionally target repealed provisions

**Kind:** expected references that enacted the target's repeal.
**Provisions:** `CA1982/schedule/1/2 → CA1867/20`,
`CA1982/schedule/1/3 → CA1867/91/1`, and
`CA1982/schedule/1/4 → CA1867/92/1`, each in English and French.

These are six occurrence records: `I0227–I0229` and `I0347–I0349`.
All three targets are retained with status `repealed`. Their source
instructions are themselves the repeal provisions of the 1982 Act, so
this pattern is expected rather than evidence of a mistaken legislative
cross-reference. Endnotes 10, 44 and 48 trace the repeals. Endnote 44 also
traces the former federal class 1 to the *British North America (No. 2)
Act, 1949*, 13 Geo. VI, c. 81 (U.K.).

Together F004 and F005 account for nine occurrence-level
live/unmarked-source-to-repealed-target candidates. The additional initial
candidate `I0074` was resolved by the s. 80 status correction in F002–F003;
it is retained as a spent-source reference and excluded from the final
live-source candidate count.

## F006 — Alphabetic insertions and decimal subsections defeat integer numbering

**Kind:** preserved numbering; engineering trap, not invalid drafting.
**Provisions and provenance:**

| Label | Endnote and amendment |
| --- | --- |
| `CA1867/51A` | Endnote 29: *Constitution Act, 1915*, 5–6 Geo. V, c. 45 (U.K.). |
| `CA1867/92A` | Endnote 49: s. 50 of the *Constitution Act, 1982*. |
| `CA1867/93A` | Endnote 51: *Constitution Amendment, 1997 (Quebec)*, SI/97-141. |
| `CA1867/94A` | Endnote 52: originally added in 1951; amended by the *Constitution Act, 1964*, 12–13 Eliz. II, c. 73 (U.K.). |
| `CA1867/51/1.1` | Endnote 27 includes the 2011 re-enactment of s. 51(1.1) by the *Fair Representation Act*, S.C. 2011, c. 26. |

Keys preserve these labels as strings. The section-level PDF check confirms
their presence; subsection `51(1.1)` is below that check's scope.

## F007 — Provincial insertions have province-qualified labels and limited provenance

**Kind:** provincial constitutional additions; no validity adjudication.
**Provisions:** `CA1867/90Q.1`, `90Q.2`, `90S.1`, and `128Q.1`.

Endnote 113 traces ss. 90Q.1–90Q.2 to *An Act respecting French, the
official and common language of Québec*, S.Q. 2022, c. 14. Endnote 114
traces s. 90S.1 to *The Saskatchewan First Act*, S.S. 2023, c. 9.
Endnote 115 traces s. 128Q.1 to *An Act to recognize the oath provided
in the Act respecting the National Assembly as the sole oath required
in order to sit in the Assembly*, S.Q. 2022, c. 30.

The endnotes say these provisions aim to amend the respective provincial
constitution under s. 45 of the 1982 Act. The foreword distinguishes them
typographically and says the province marginal notes are administrative.
The formalization retains the printed provisions and their numbering;
it does not prove the scope or validity of the provincial amendments.

## F008 — Decimal insertions and repealed Parts must remain addressable

**Kind:** non-contiguous numbering and explicit historical tombstones.
**Provisions:** `CA1982/16.1`, `35.1`, `37`, `37.1`, `54.1`,
`CA1982/part/IV` and `CA1982/part/IV.1`.

Endnote 86 traces s. 16.1 to the *Constitution Amendment, 1993
(New Brunswick)*, SI/93-54. Endnotes 98, 101 and 107 trace s. 35.1,
Part IV.1/s. 37.1, and s. 54.1 to the *Constitution Amendment
Proclamation, 1983*, SI/84-102. Section 54.1 repealed Part IV.1 and itself
on 18 April 1987. Part IV was separately repealed on 17 April 1983
(F004). The English heading `IV.I` is normalized to the legal reference
form `IV.1`; the original heading remains in the source text. None of
these nodes is removed or renumbered by the extractor.

## F009 — Section 91 is not a list numbered 1 through 31

**Kind:** enumeration and residual-power modeling trap.
**Provisions:** `CA1867/91`, its classes, and `CA1867/92`.

The 31 printed class labels are `1, 1A, 2, 2A, 3, …, 29`, with class 1
repealed and 30 live. Endnotes 44–45 trace the 1949 insertion and
renumbering of the original class 1 to 1A; endnote 46 traces class 2A
to the *Constitution Act, 1940*, 3–4 Geo. VI, c. 36 (U.K.). The
introductory peace, order and good government power is a separate
residual element, with its provincial-exclusivity condition, not an
extra numbered class. Section 92 has 16 classes, class 1 repealed;
its class 10 subparagraphs do not increase that top-level total.

## F010 — An unconditional Charter five-year legislative maximum is false

**Kind:** rejected overstatement, not a defect in the Act.
**Provisions:** `CA1982/4/1`, `CA1982/4/2`; related `CA1867/50` and `85`.

Subsection 4(1) states the ordinary maximum from the date fixed for return
of the writs. Subsection 4(2) permits continuation in real or apprehended
war, invasion or insurrection when opposition does not exceed one-third
of members. A theorem asserting that every lawful term is at most five
years, without this exception, is therefore false. Endnotes 82–83 link
the provision to s. 50 and the former federal amending class; endnote 40
also warns of the special-circumstances exception for legislative
assemblies. The model must state ordinary and exceptional cases separately.

## F011 — A section 33 declaration need not last exactly five years

**Kind:** rejected overstatement and time-model qualification.
**Provisions:** `CA1982/33/1`–`33/5`.

Subsection 33(3) permits an earlier specified expiry date. Re-enactment
under subsections (4)–(5) is subject to the expiry rule again. An express
declaration concerns s. 2 or ss. 7–15; it is not a blanket override of
every Charter provision. Five years is a ceiling measured from coming
into force, not a guarantee of duration or an unqualified fixed number
of days. These conditions are original 1982 text in the snapshot; no
later amendment is identified by its endnotes.

## F012 — Seven provinces is a specialization, not section 38's literal rule

**Kind:** explicit model parameter and rejected generalization.
**Provisions:** `CA1982/38/1/a`, `38/1/b`; related `38/2`–`38/4` and `47`.

The constitutional rule is at least two-thirds of the provinces and at
least half the aggregate provincial population according to the latest
general census. Seven follows when there are ten provinces, as the
consolidation's endnote 6 records; a theorem replacing two-thirds by seven
for every possible province count is false. Census population is an
explicit parameter. The numerical threshold alone does not establish all
federal resolutions, majority/dissent rules or s. 47's Senate-bypass
conditions. Endnote 102 gives the pre-1982 amendment background; no
amendment to the displayed s. 38 wording is identified there.

## F013 — Charter paragraph 23(1)(a) has a territorial commencement exception

**Kind:** status cannot be represented faithfully by a global Boolean.
**Provisions:** `CA1982/23/1/a` and `CA1982/59/1`–`59/3`, both languages.

Endnotes 94, 109 and 110 state that paragraph 23(1)(a) is not in force
in respect of Quebec and that no s. 59 proclamation has been issued.
The general commencement proclamation was SI/82-97. The provision is
retained with an explicit Quebec qualification; it must not be described
as globally uncommenced or unqualifiedly operative throughout Canada.
Reference metadata carries this qualification as well as the base status.

## F014 — Unrepealed wording can be spent or editorially uncertain

**Kind:** operative-status provenance limitation.
**Provisions:** retained CA1867 historical sections.

The consolidation expressly marks these sections spent through the
indicated endnotes: 19 (9), 40 (21), 41 (22), 70 (34), 72–79 (35),
119 (60), 122 (61), 123 (62), 130 (66), 134 (68), 141 (72), 142 (73),
and 147 (77); s. 80 has the separate no-effect statement in endnote 36.
Section 72–79's status is traced to the 1968 Quebec Legislative Council
legislation. Other notes identify later replacement legislation or
completed events, without asserting one universal repeal date.

Spent s. 147 still describes three Senate divisions, a normal total of
76 and a maximum of 82 in the Newfoundland admission scenario, and an
additional-senator mechanism of three or six. The current printed
ss. 21–22 and 26 instead describe four divisions, 105 ordinary members,
and additional appointments of four or eight. Endnote 77 marks s. 147
spent and refers to the amendment histories in endnotes 11–12 and 15–17;
endnote 15 traces the s. 26 change to the *Constitution Act, 1915*.
Resolution of the s. 147 reference to s. 26 does not make their historical
numbers equal.

Endnotes describe ss. 83, 84, 135, 139, 140 and 143 as **probably** spent
(38, 39, 69, 70, 71, 74). The uncertainty is retained in `statusBasis`;
an `inForce` base tag for otherwise unmarked text is not an independent
opinion on current legal effect. Endnote 63 separately says the duties
mentioned in s. 124 were repealed in 1873; that does not by itself state
that the constitutional provision was textually repealed. Endnote 103
records the s. 49 conference in 1996 without marking s. 49 repealed.

## F015 — Sections 50 and 51 have no printed body in this consolidation

**Kind:** consolidation layout and source-hash limitation.
**Provisions:** `CA1982/50`, `CA1982/51`, both languages.

The body contains the section labels and endnote markers. Endnotes
104–105 explain that the amendment text is set out as `CA1867/92A`
and `CA1867/schedule/6`, respectively. Empty local-body hashes on the
retained 1982 section nodes reflect that layout; they do not assert that
the enacted amendments had no text. Parent section containers with
subsections can likewise have no directly owned text because their text
is stored in child nodes. The SHA-256 field hashes the declared local
text, not a recursively reconstructed complete section or an enacted
original. The complete downloaded source has its own manifest hash.

## F016 — Canada Act section 3 has different explicit bilingual reference targets

**Kind:** translation expression difference; strict graph equality is false.
**Provision:** `CanadaAct1982/3`.

English explicitly mentions Schedule B before describing Schedule A;
French describes the part of the French version appearing in Schedule A
without explicitly naming Schedule B. Under the corpus mapping, Schedule B
is `CA1982/act`, so the English target set has this additional target.
Endnote 80 identifies French enactment as Schedule A to the Canada Act.
The difference is original text in the snapshot, not a claim of unequal
authority or a later amendment. A theorem asserting literal reference-set
equality at every bilingual key would be false; the exception is retained
in `data/reference-correspondence.json`.

## F017 — French section 43 adds an explicit self-reference

**Kind:** translation expression difference; strict graph equality is false.
**Provision:** `CA1982/43`.

The French lead-in explicitly refers to the present article, creating
the self-target `CA1982/43`. English introduces the examples with an
inclusive construction without a corresponding explicit self-reference.
The underlying subsection/paragraph numbering corresponds. This is the
second exception in `data/reference-correspondence.json`; it is not
silently removed to obtain an unqualified graph-correspondence theorem.
No later amendment is attached to the displayed provision by the endnotes.

## F018 — The CanLII comparison was unavailable and expressly substituted

**Kind:** source-access limitation, not a source disagreement.

Correct constitutional routes, the index, alternate routes and independent
web retrieval failed; the direct service returned HTTP 403 with DataDome
protection. The attempts are recorded in `SOURCE-AUDIT.md` and secondary
source metadata. No CanLII inventory or agreement is claimed. The owner
subsequently authorized the official PDF text-layer check as the substitute.
No access-control circumvention was attempted.

## F019 — A 2026 retrieval does not make the PDF current to 2026

**Kind:** provenance difference with no detected section-label disagreement.

The PDF states that it is current to **1 January 2024**, while the HTML
website carries a later modification date. The independent PDF/HTML
inventory check found identical section labels and order in all five
Act/language groups (155, 65, 65, 4, 4). That is narrower than full textual
identity or a verified history of every later amendment. The s. 37
arithmetic problem in F001 is present in both formats.

## F020 — French 1867 cannot be silently treated like the bilingual 1982 Acts

**Kind:** authority boundary and deliberate corpus exclusion.
**Provisions:** `CA1982/55`–`57`, `CanadaAct1982/3`; Justice forewords.

The conventional French 1867 translation has documentary status. The
1990 committee text has not been enacted as the French consolidated
version under s. 55; the foreword qualifies this for some bilingual
amendments. The English-only 1867 boundary therefore cannot be extended
by assuming the same equal-authority rule as s. 57 of the 1982 Act or
s. 3 of the Canada Act. The excluded French translation may appear in
downloaded bilingual source files, but it is not a formalized corpus
witness. This is a scope decision, not a discovered repeal.

## F021 — Bare section numbers and checked finite data do not establish source completeness

**Kind:** prevented identity collision and extraction trust boundary.
**Examples:** `CA1867/33` versus `CA1982/33`; each Act's s. 1.

Keys must include the Act. Language is a separate textual-witness field,
and schedules/parts use explicit paths. The formal data cannot be flattened
to a map from integer section numbers without collisions and omitted
insertions. This is an engineering requirement satisfied by qualified keys,
not a defect in the constitutional numbering.

The residual HTML audit found no unassigned numbered provision. Its three
English residuals are the regnal citation, enactment date and modernization
table title; its sole French residual is the modernization table title.
Defined-term marginal notes are attached to their provisions and excluded
from the residual lists. Editorial endnotes are not treated as a second enacted corpus.
The reference extractor's recognized syntax and manual classifications
remain reviewable source-processing choices: proving every stored target
resolves does not, by itself, prove that every possible natural-language
allusion was extracted. The same limitation applies to hashing normalized
local text and to the PDF section-level cross-check.

## M2-S001 — Historical scheduled texts do not establish current provision status

**Kind:** source-gate finding; not a newly proved legislative defect.
**Status:** source-method gate superseded by the2026-12-09 steer. Twenty closed additions are now derived; nine exact per-document gaps remain pending. Later: M2b closed eight of the nine and M2e the ninth (Manitoba); none remains pending.

The DOJ French Constitutional Drafting Committee collection is a historical
source. Its Saskatchewan Act text prints section 24, whereas the official
[Constitution Amendment, 2022 (Saskatchewan Act)](https://laws-lois.justice.gc.ca/eng/regulations/SI-2022-25/FullText.html)
repeals that provision retroactively to 1966-08-29. The amendment and current
Public Statutes S table are preserved under `sources/m2/`. Newfoundland's
Terms also have later replacement text and schedule-wide substitutions.

This is an expected difference between historical and current source states,
not an error allegation against the historical publication. Loading historical
unmarked text as currently in force would produce false status counts and
misleading reference-status checks. No complete current-document set meeting
the frozen source policy was verified. See `BLOCKED.md` and the source reviews.

## M2-S002 — Committee French redrafts are not the authentic Canadian enactments

**Kind:** authority distinction; prevented unsupported parallel-text inclusion.
**Status:** authentic French bases acquired in the official RSC1985 volume; closed Canadian instruments represented bilingually. Manitoba, Alberta and Saskatchewan remain pending for document-level integration. Later: M2b integrated Alberta and Saskatchewan and M2e Manitoba, each bilingually from the official RSC1985 base.

The [committee introduction](https://justice.gc.ca/eng/rp-pr/csj-sjc/constitution/lawreg-loireg/intro.html?wbdisable=true)
explains that its work includes proposed redrafts of Canadian enactments that
already have official French versions. Schedule rows 2, 12, 13, 24, 27, 28, 29
and 30 are Canadian enactments. Their authentic French texts must not be
replaced with the report's proposed versions. Original UK enactments/orders
and any later bilingual amendments require separate authority treatment under
CA1982 ss.55–57. `PIN-MANIFEST-M2.md` records the original-language distinction
for all 30 rows without asserting complete current bilingual coverage.

M2 source findings extend the21 M1 findings. The original source-gate limitation is retained as history; the current subset is recorded in PIN-MANIFEST-M2.md.

## M2-S003 — official UK XML rejected by push protection

GitHub rejected two CA1940 official UK XML snapshots because their metadata contained
a credential-like Mailgun pattern. The files and their metadata were removed before
the initial commit was published; no bypass was used. CA1940 derives from the separately
pinned official original PDF and RSC reprint. The rejected bytes are not required for
reproduction and are not distributed. No claim is made about the flagged value’s validity.

## M2-UK-1886-DATE

UK enacted XML1886 DateText reads25June1880; official RSC1985 AppendixII No15 and UK metadata identify1886. DateText is not imported into provision text.

## M2-UK-1940-METADATA

UK metadata pending-effects table associates a2003 Northern Ireland article with nonexistent s5 of the two-section1940Act. No Canadian amendment inferred from it. The diagnostic XML was omitted from the published snapshot after push protection rejected its unrelated metadata value (M2-S003); CA1940 uses its original PDF and RSC sources.

## M2-UK-1907-LABELS

DOJ web rendered historical text turns the1907 schedule printed letters A–D/a–f into numeric HTML list labels. Original UK PDF and RSC source preserve actual letters; corpus uses those letters.

## M2-UK-1915-REPEAL

CA1915 s1(2) was repealed by Statute Law Revision Act1927, before1982. Historical as-enacted XML retains it; derived corpus carries an explicit repeal marker.

## M2-UK-WESTMINSTER-SCOPE

Current UK XML differs from Canadian RSC text through UK-only SouthAfrica1962, Interpretation1978 and MerchantShipping1995 changes. It also does not encode Canadian1982s4/s7(1) repeal. UK revision status is not Canadian consolidation status.

## M2-UK-TRANSCRIPTION

UK PDF1875 OCR reads section3 as8; original visual glyph and RSC verify3. Original1871 XML embeds line-start quote artifacts in s5; curated normalized transcription removes them and applies Manitoba Act1870 statutory-name replacement.

## M2-UK-EMBEDDED-AMENDMENTS

Original amendment quotations retain the historical wording enacted then; they do not purport to be present target-Act text. E.g1915 original96senator count is not the current CA1867 Senate total.

## M2-UK-1915-TITLE

UK enacted XML1915 long title contains British. North America with an extraneous full stop. Original printed UK PDF and official RSC1985 omit it. Curated normalization records the correction before applying the1982statutory-name replacement.

## M2-F001 — nine pending documents are excluded from completeness

All30 schedule rows are present in the inventory. Nine additional documents lack a closed
integration/amendment audit and supply no provision nodes. Their precise missing links are
in `PIN-MANIFEST-M2.md` and `M2-SOURCE-REVIEW.md`. The headline theorem covers M1 and the
20 closed additions, not all s.52(2)(b) documents. Pending does not mean zero legal provisions.

Resolved: M2b closed eight of the nine documents and M2e the ninth, the
Manitoba Act, 1870 (M2E-F001). No document remains pending; the headline
theorem is now `section52_ab_full_document_coverage` (M2B-F010).

## M2-F002 — schedule provenance references target the1977 amending Act

Six M1 occurrences in schedule rows28–29 concern the1976-77 c.28 amendments (s.38(1),
s.31, and two French mentions of that Act). Their old scheduled-document/provision
classification cannot justify a target in CA1974 or CA1975No1. The joined reference
inventory retains them as external statute provenance, with exact reasons.

## M2-F003 — status labels record source-specific editorial decisions

UK directives retained as unrepealed text have `inForce` with express historical-operation
qualifications; Canadian executed directives may have `spent`. CA1974 s.2 retains the
published `[Amendment]` marker. These labels are not a uniform adjudication of current
legal operation. Quoted1915/1975 Senate numbers are enactment-time numbers, not current totals.
The source-linked semantic slice checks historical arithmetic under that explicit scope.

## M2-F004 — marked targets and residual external mentions

The joined fault hunt lists every extracted edge to repealed or spent targets in
`M2-FAULT-DETAILS.md`, with exact occurrence/source/target/status. Repeal instructions
correctly point to repealed markers; such edges are not automatically defects. All
remaining external or pending mentions and reasons are in `M2-REFERENCE-REVIEW.md`.
No missing target is given an invented kernel witness. Westminster’s Canada-only repeal qualification is printed beside each marked target and now carried by a checked reference field; a foreign-context reference asserts no repeal in another jurisdiction.

## M2-F005 — finite coverage and text hashes have an external trust boundary

The kernel checks frozen-row witnesses, root presence for the closed subset, node
provenance, absence of pending nodes, parent links, distinct coordinates, references
and explicit arithmetic. It does not prove that historical transcription captured every
statutory constituent, that the amendment search was exhaustive, or that interpretation
is correct. SHA verification and exact occurrence-span checks run outside Lean; recorded
hash strings alone do not certify source bytes. The reproducible finite checks find no
duplicate coordinates, missing parents or pending-node leakage.


## M2B-F001 — Manitoba revision entries require constitutional reconciliation

Justice Table M records numerous 1886/1906 revision/repeal chains, the 1875
repeal of s35, and a 1992 terminal repeal in the s32 successor chain. The
acquired 1886 revision Act expressly limits repeal to Parliament's legislative
authority and preserves prior matters and rights. The RSC1985 constitutional
appendix nevertheless prints historical wording. Provincial abolition of the
Legislative Council also affects the application of ss9–13. Neither copying
that appendix unqualified nor simply deleting every federal-table entry
establishes current constitutional text. The follow-up acquired general
revision authorities, current successor repeal text and provincial sources;
the Manitoba-specific disposition clauses and constitutional reconciliation
remain incomplete. Exact missing links are in the live inventory and
`data/m2b/manitoba-followup.md`. This is a source-closure finding, not a ruling
on constitutional validity.

M2c follow-up: primary Manitoba-specific1886/1906 entries and the authentic
1876French witness are now obtained. Qualified constitutional retention is
recorded; the remaining exact documentary gap is the pre-repeal wording of
1927c124ss19–20. See M2C-F001 and M2C-F005 below.

M2e follow-up: that gap is closed (M2E-F001). The constitutional
reconciliation is applied node by node in `data/m2e/manitoba-decisions.json`,
under the M2c status principle, with a recorded basis for every status
(M2E-F005 to M2E-F007).

## M2B-F002 — A current approval-Act display may omit a separate agreement change

The official resource-agreement displays retain a school-lands paragraph7
whose replacement is specified by the separate1961 school-lands instrument.
All four1930 agreements require their own subsequent-instrument audit;
provincial approval conditions must be checked before applying the1961
replacement. Original federal approval text, modified agreement text and
independent later grants are distinct objects. The derivation records these
separately; a website currency label alone is not a complete amendment audit.

## M2B-F003 — PEI amendment identity and wording require more than a summary

The official Justice table and printed Gazette identify SI/TR/94-50; some
secondary references instead give94-45. The complete adopted bilingual House
resolution includes both crossing and toll/private-operation clauses. Its
words agree with the labelled secondary-host Gazette copy; the English
terminal period versus semicolon is explicitly recorded. No official-host
proclamation PDF was obtained. The source chain is an audited DERIVED chain,
not a government consolidation. The official explanatory French summary
uses `annexe`, whereas the adopted/promulgated clause says `cédule`.
See the union-Order and integration reviews for exact pages and limits.

## M2B-F004 — The previous Alberta/Saskatchewan section census was wrong

The official bilingual RSC1985 originals end at section25 and each contain
25 electoral divisions. M2's pending notes said ss1–27. M2b represents the
actual1–25 section census in each language; no sections26–27 are invented.
Structural and subordinate nodes are counted separately.

## M2B-F005 — Printed bilingual founding-Act differences are preserved

The Prairie author visually checked all36 source pages. Alberta s3 French
omits the English express exception for variations by this Act (physical
p282). Saskatchewan s2 French has the printed second-meridian phrasing
`en conformité du méridien` and later `le dit parallèle` (p302). Alberta
Schedule8 French prints38es where the corresponding English segment says
28th (p293). Saskatchewan Schedule7 French omits an English east-boundary
phrase (p311). These are preserved source differences, distinct from logged
OCR corrections. No theorem claims bilingual semantic or geometric equality.

## M2B-F006 — Survey sections and nested agreement paragraphs are different scopes

Alberta/Saskatchewan electoral descriptions cite cadastral sections; they
must not resolve to similarly numbered Act sections. Their s17 host references
point to CA1867s93 paragraphs; Alberta s24 cites the external1881CPR contract
s16. Resource agreements, surrender terms, nested schedules and Newfoundland
Terms each have their own numbered scope. Source-specific reviewed rules run
before generic syntax parsing, with exact spans retained. Successful lookup
of an identically numbered but unrelated node would be a false resolution.

## M2B-F007 — Every retained M2 pending mention needs an individual outcome

The frozen baseline contains exactly53 occurrences, not53 distinct Acts.
M2b matches them by source key, language, exact quotation and span, preserving
identity even when generated reference ordinals change. Each is either
resolved with checked target identity/language/status/territory or retained
with an individual source-closure fault. A collective three-Act reference
is not called resolved when only some members are closed. The complete
outcome ledger is `M2B-MENTION-REVIEW.md` and
`data/m2b/mention-dispositions.json`; catalogue and occurrence-fault counts
are deliberately separate.

## M2B-F008 — Source XML and PDF text layers are not lossless transcriptions

The Newfoundland source review found OCR artifacts, a numeric grant table
requiring separate cell nodes, and a nested electoral introduction that could
duplicate district bodies if extracted recursively. These were checked
against the printed RSC/Gazette sources and corrected as extraction defects,
with provenance retained. Cryptographic hashes establish the identity of
retrieved bytes and normalized text; they do not establish transcription
accuracy by themselves.

## M2B-F009 — Independent later boundary and resource rules are not textual substitutions

The Ontario1912,1950 and1953–54 boundary instruments operate independently
of the1889 instrument wording. Likewise later support grants, representation
and resource transfers can supersede the application of early union terms
without instructing a literal replacement in those terms. Derived nodes
retain both their source text and explicit historical/territorial qualifications.
No theorem equates surviving instrument words with today's boundaries,
representation totals, grants or land ownership.

## M2B-F010 — Exact document coverage retains the M1/M2 trust boundary

The upgraded generator exposes exact closed and pending schedule-row lists,
or full scheduled-document identity coverage when none remain pending.
Document-root presence and traceability of every joined node do not prove
exhaustive provision transcription or correctness of source-closure decisions.
Every pending identity contributes zero corpus nodes; draft transcription data
is not formal provision data. The final scope is recorded in
`M2B-COVERAGE.md` and the DONE token. Interpretation remains human.

## M2B-F011 — Newfoundland section 2 has a qualified territorial repeal history

M2's pending note attributed repeal of Newfoundland Act section 2 to a 1950
revision measure. The acquired UK Statute Law (Repeals) Act 1969, c52,
section 1 and Schedule Part VI instead identify the UK repeal, effective
1 January 1970 under section 7(2). The Canadian RSC1985 constitutional
appendix still prints the full section 2, and Justice Table N does not
record the asserted 1950 repeal. M2b retains the Canadian printed wording
and classifies its completed 1949 repeal direction as editorially spent.
The UK repeal is separate provenance; no automatic Canadian territorial
effect is inferred. A blank Canadian repeal tombstone would assert more
than the acquired sources establish.

## M2B-F012 — Justice Table S contains a Saskatchewan citation anomaly

Table S separately lists the Saskatchewan Natural Resources Act, No. 2 as
1930 c51. The acquired 1930 annual statute at chapter 51 is instead an Act
respecting the Algoma Central and Hudson Bay Railway Company, assented to
30 May 1930. The later 1930 session (first session, Seventeenth Parliament)
contains only chapters 1–3. The separately acquired bilingual Saskatchewan
1931 c51 identifies the resource amendment and its date-reading rule.
The source audit therefore records a table citation anomaly, supported by
the primary printed annual editions; it does not invent a second 1930
resource amendment or silently treat a finding aid as infallible. The
incorrect table entry is retained as retrieved evidence.

## M2B-F013 — Numbered Term and clause references need a wider candidate audit

A second author-team review found explicit Newfoundland references written
as word-numbered Terms which the inherited subdivision grammar did not flag.
It also found agreement-clause and preceding/foregoing-provision references
requiring local scope. Successful target resolution for the extracted set
did not establish that these additional phrases had been captured. The
reviewed rules now give every identified case an explicit disposition,
including inserted resource paragraphs 19a/20A in applicable foregoing ranges.
The candidate scan additionally checks capitalized Term/Terms and clause
tokens; own headings and generic legislative descriptions have explicit
exclusions. Exact spans and reviewed target sets remain in the data. This
repairs a known extraction gap without claiming exhaustive natural-language
reference discovery.

## M2C-F001 — Revision deletion is not an unrestricted constitutional repeal

The Manitoba-specific 1886 Schedule A row is now pinned in English and French,
along with the actual c12s1, c47s3 and c48s2 transfer texts. The 1906 disposal
table calls the Senate chapter an Imperial Act and says parts of c47 were
omitted as beyond Parliament's competence and recommended for repeal. These
statements qualify Justice Table M's shorthand repeal descriptions. The
1886 enabling Act s5(2), its savings clauses and CA1871 ss5–6 supply a named,
source-grounded retention rationale for the constitutional originals; a new
judgment on each entry is not an additional source-closure requirement.
The ordinary successors and their terminal repeal must remain distinct.
See `data/m2c/revision-chain.md`. SCC2013SCC14 is now pinned from the Court in
both languages; its constitutional-promise discussion is not a general ruling
on the1886 revision. No current individual land entitlement is asserted.

## M2C-F002 — Authentic1876 French closes a witness gap, not by harmonization

The Queen's Printer French annual volume, archived by Harvard/Google Books,
supplies all of Manitoba39Victc28. Its sI overrides bicameral government after
prorogation; sII abolishes the Council and offices upon passage; sIII continues
Assembly law. There is no numbered repeal of originalss9–21. The English sI
expressly repeats future24-member composition; French states present24-member
composition without a distinct counterpart of that future phrase. The printed
asymmetry is preserved. Current bilingual provincial successors provide named
qualifications for membership, quorum, franchise, procedure and duration.
Neither a silent translation repair nor treating the original rules as today's
operating rules is justified. See `data/m2c/provincial-chain.md`.

## M2C-F003 — The1877 boundary substitution has precise scope and a French anomaly

The bilingual original1877c6 replaces the boundary-description portion of
ManitobaAct1870s1, not all of that section. The later1881 and1912 enlargements
must be distinguished from that textual instruction. In the1877 French
description, printedp34 uses "parallèle de longitude nord" where the English
printedp33 uses north latitude; the French continuation returns to latitude.
The French marginal citation to32Vict contrasts with33Vict in the body.
These are source findings, not permission to invent corrected enacted French
or decide boundary geometry. The separate1875s35 repeal now has exact bilingual
clauses and a pinned1876 commencement record.
See `data/m2c/federal-amendments.md`.

## M2C-F004 — Reviewed historical text is not current-law closure

The official RSC1985 Manitoba base has36 sections per language and21 explicit
numbered subordinate clauses. A ten-page visual review records ten corrections
to OCR digits, letters and lost lexical hyphens. Printed oddities, including
Frenchs19's "plut tôt", are preserved. The50 bilingual marginal-note pairs and
the first-election proviso's attachment to17(4) are recorded separately.
`data/m2c/manitoba-reviewed-base.json` is a reviewed historical witness, not an
admitted current consolidation. Its59 research coordinates (including title
and preamble) must not be advertised as formal-node additions. The review and
exact corrections are in `data/m2c/manitoba-transcription-review.md` and its JSON.

M2e follow-up: the reviewed base, unchanged, is now the source of Manitoba's
admitted DERIVED consolidation. Its 59 coordinates, plus the Act root, become
60 formal nodes per language, each with a status and basis decided in
`data/m2e/manitoba-decisions.json`; the reviewed witness itself is still not
the current text.

## M2C-F005 — A concordance cannot substitute for the missing1927 clauses

The primary1927tables establish1906c99ss21–22 →1927c124ss19–20, but their
actual pre-repeal wording remains unpinned after the documented public-source
search. Current repeal markers and the1978extract ofss5–17 do not fill that
gap. No unchanged wording is inferred merely from renumbering. Row2 remains
pending and contributes no formal nodes; all13retained mentions are individually
re-reported in `M2C-MENTION-REVIEW.md`. The full-coverage target is unsupported
at the required source standard, so the exact-subset theorem is preserved.
See `M2C-SOURCE-REVIEW.md` and `data/m2c/provincial-1927-search.md`.

Resolved in M2e (M2E-F001): RSC 1906 c. 99 is openly digitized, and the
official 1943/1948 reprints of RSC 1927 c. 124 supply ss. 19-20, so the
wording comparison was made from page images rather than inferred from
the concordance. Row 2 is now closed.

## M2E-F001 — The 1927 wording of ss. 19-20 is established through an official reprint

RSC 1906 c. 99 (Internet Archive revisedstatuteso02cana) and RSC 1927 c. 124
were transcribed from page images; OCR served only as a finding aid. The 1927
text comes from the King's Printer reprint of 1943, reissued from the same
setting in 1948, and for ss. 5-17 from a photographic facsimile of the 1927
print itself. RSC 1927 c. 124 ss. 19-20 agree with RSC 1906 c. 99 ss. 21-22
word for word and mark for mark, marginal notes included. The 1927 print of
ss. 19-20 was not seen. Against the 1927 print of ss. 5-17 (1,694 words) the
reprint has no wording deviation; it silently corrects one misspelling
(transfered, s. 7) and adds one comma (s. 15). The wording of ss. 19-20 is
therefore established at that measured fidelity, and their exact 1927
punctuation and spelling are attested only through the reprint. This closes
M2C-F005. See `data/m2e/continuity.md` and `M2E-SOURCE-REVIEW.md`.

## M2E-F002 — The 1927 text of sixteen other sections differs from 1906

Continuity is section-specific. In 16 of the 34 compared sections the 1927
text differs from 1906: the comparison records 11 wording, 11 punctuation,
5 capitalization and 5 hyphenation differences and 2 misprints. For example,
"block lines" became "base and meridian lines" (s. 5), the 1871 Manitoba
statute is dated by calendar year (s. 7), "Parliament of the United Kingdom"
became "Parliament of Great Britain" (s. 4), and the definitions of s. 2 were
reordered. Agreement in ss. 19-20 says nothing about the rest of the
chapter, and none of these changes is carried into the constitutional text:
the successor chapter remains provenance for s. 32 only.
See `data/m2e/continuity.md`.

## M2E-F003 — Printed misprints in the 1927 witnesses are preserved, not corrected

The 1927 print misspells *transfered* (s. 7). The 1943 reprint, and the 1948
reissue from the same setting, print *provinec* (s. 2) and *suprise* (s. 33);
whether either comes from the 1927 print cannot be determined, because the
facsimile covers ss. 5-17 only. The 1948 footnote corrects the 1943
"55-59 V." to "58-59 V.". The transcriptions keep each witness as printed, and
the comparison classifies such points separately from wording changes. None
falls in ss. 19-20.

## M2E-F004 — The 1877 boundary description is spliced at an editorial cut

S.C. 1877, c. 6, s. 1 repeals "[a]ll that portion of section one ... setting
forth, as therein described, the boundaries" without quoting the words it
repeals. The derived s. 1 keeps the 1870 words that create and name the
Province, through "be bounded as follows: that is to say," and "et bornée
comme suit, savoir:", and inserts the 1877 description verbatim from
"Commencing at the intersection" and "Commençant à l'intersection". The
spliced English therefore reads "that is to say, Commencing", with the 1877
capital. The 1870 text is kept as historical_text. The French description's
printed "parallèle de longitude nord" (M2C-F003) is preserved. The 1881 and
1912 enlargements remain independent enactments (M2B-F009), so the node states
no present boundary. The English transcription was checked against a local OCR
(10 replace, 0 delete and 10 insert disagreements, all OCR noise confirmed on
the images). No French OCR model is installed, so the French was checked
against the English instead: the two descriptions name the same 134 numerals,
ordinals and directions in the same order.

## M2E-F005 — Section 27 is spent on its express three-year term

M2c left s. 27 pending, cautioning that the historical revenue character of a
clause does not by itself make it spent. M2e marks it spent on the clause's own
words: the customs duties were continued "for the period of three years from
and after the passing of this Act" (assented 12 May 1870), and the proceeds
rule concerns "such duties". This applies the M2c status principle that text
whose own temporal limit is exhausted is spent. It is not a repeal, and the
1886 Schedule A listing is not applied (M2C-F001).

## M2E-F006 — Schedule-based repeals carry a marker, not a repeal sentence

Section 20 carries the exact repeal sentence of CA1982 Schedule item 2(2) in
each language, as Saskatchewan Act s. 24 carries SI/2022-25's. Sections 35 and
36 were repealed by general clauses read with schedules: 1875 c. 49 s. 76 and
Schedule A ("if not already expired", in force 7 October 1876), and 1886 c. 4
s. 5(2) and Schedule A (in force 1 March 1887 by proclamation of 24 January
1887). Neither instrument has a sentence about the section alone, so these
nodes carry "Repealed." / "Abrogé.", as CA1915/1/2 does, with the 1870 text as
historical_text. Section 36 continued the 1869 temporary-government Act for
the territory outside the Province, so the CA1871 s. 6 limit that retains the
Province's own provisions does not apply to it (`data/m2c/revision-chain.md`).

## M2E-F007 — Superseded but unconditional text keeps the inForce label

Several Manitoba sections are superseded in operation without being repealed:
for example, the Senate formula of s. 3 (CA1915 gives six senators), the
24-member Assembly of s. 14 (C.C.S.M. c. L110 gives 57), the founding
franchise of s. 17 and the grant of s. 25 (CA1907 s. 1). They keep the
editorial label inForce, with the superseding law named in statusBasis. Spent
is reserved for text whose own limit is exhausted (ss. 16, 17(4), 18, 27) or
whose institution was expressly abolished (the Legislative Council, ss. 10-13).
Alberta Act s. 4 is spent while Manitoba s. 3 is not because the Alberta clause
itself provides for the increase to six. The labels are text-status labels,
not findings of present legal operation.
See `data/m2e/manitoba-decisions.json`.
