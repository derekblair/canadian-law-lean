# Fault and qualification catalogue

The original M1 catalogue has **21 numbered findings (F001–F021)**; M2 adds
16 findings, M2b adds 13, M2c adds 5 and M2e adds 7: 62 catalogue findings through M2e.
M3 (Criminal Code) findings are generated from `data/m3/` into the delimited
blocks at the end of this file, one per built tranche, each of which states its
own count. These counts include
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

<!-- M3 findings: generated by tools/m3_faults.py; do not edit by hand -->

## M3 tranche-1 findings (Criminal Code)

M3 tranche 1 adds **34 findings** (M3-F001–M3-F034), generated from `data/m3/`. They are catalogue observations about the pinned consolidation and its encoding, not conclusions about the validity or meaning of any provision.

## M3-F001 — Currency metadata differs between the XML and HTML renderings

**Kind:** source metadata inconsistency (not resolved).
**Provision:** `CriminalCode/act`.

Both XML files carry `lims:pit-date` and `lims:lastAmendedDate` 2026-07-18, `lims:current-date` 2026-07-21 and a consolidation stage date of 2026-07-22; `C-46-eng-fulltext.html` prints currency date 2026-11-12 and last-amended date 2026-07-18; `C-46-fra-textecomplet.html` prints currency date 2026-11-12 and last-amended date 2026-07-18; `C-46-eng-index.html` prints currency date 2026-11-12 and last-amended date 2026-07-18; `C-46-fra-index.html` prints currency date 2026-11-12 and last-amended date 2026-07-18. The last-amended dates agree, so the formats appear to carry the same text version with different currency statements. M3 records the XML point-in-time date as the consolidation date and the retrieval date separately; neither makes the text current to the retrieval date.

## M3-F002 — Section 52.1: encoding asymmetry at `52.1/2`

**Kind:** markup inconsistency between language versions.
**Provision:** `CriminalCode/52.1/2`.

English XML only: Definition element without a leading defined term; its children are inventoried under the enclosing unit. The other language encodes the same paragraphs directly under the subsection. Inventory is unaffected; the anomaly is recorded, not normalized away.

## M3-F003 — Section 84: duplicate printed label at `84/1/def/prohibited-firearm/e`

**Kind:** source labelling defect (not corrected).
**Provision:** `CriminalCode/84/1/def/prohibited-firearm/e`.

English and French XML: Printed label '(e)' repeats an earlier sibling label; occurrence suffix added to the path; Printed label 'e)' repeats an earlier sibling label; occurrence suffix added to the path. Two sibling units carry the same printed label, so the label alone does not identify a unit. The census keys the second occurrence with `#2` and never renumbers source text. Section 2.1 gives “prohibited firearm” in the whole Act the meaning in subsection 84(1), so this defect is inherited by the tranche-1 definition graph through that forward definition reference.

## M3-F004 — Section 97: repeal marker without repeal markup

**Kind:** markup inconsistency.
**Provision:** `CriminalCode/97`.

The text “[Repealed before coming into force, 2008, c. 20, s. 3]” is a repeal-before-commencement marker but is not wrapped in a `Repealed` element (both languages). M3 classifies it as repealed by an explicit, documented rule in `tools/m3_xml.py`, not by the markup.

## M3-F005 — Part I heading is encoded unlike every other Part

**Kind:** markup irregularity (structure unaffected).
**Provision:** `CriminalCode/part/I`.

Every other Part heading has a `PART n` label and a descriptive title; Part I has no label and the title text “Part I”, with its descriptive heading “General” encoded one level down. M3 keeps the printed encoding: the Part node carries the title “Part I” and “General” is a level-2 heading node.

## M3-F006 — Citation of repealed text from `3.01/2/d`

**Kind:** reference to repealed text.
**Provision:** `CriminalCode/3.01/2/d`.

EN “subsection 718.3(8)”; FR “paragraphe 718.3(8)”. The census records the target `718.3/8` (division XXIII, tranche 10) as repealed in the pinned consolidation, while the citing provision is in force and still lists it. The edge is kept as a typed forward reference with the target status recorded, not dropped.

## M3-F007 — Section 2: a citation in one language version only

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/2/def/criminal-organization-offence/b`.

The English text of `2/def/criminal-organization-offence/b` cites `2/def/criminal-organization-offence/a` (“an offence referred to in paragraph (a)”); the other version says “une telle infraction”, which cites nothing. The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F008 — Section 3.01: a citation in one language version only

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/3.01/2`.

The English text of `3.01/2` cites `3.01/1` (“Subsection (1) applies with respect to”); the other version says “Les dispositions sont les suivantes”, which cites nothing. The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F009 — Citations placed in different units in the two versions

**Kind:** bilingual citation placement.
**Provision:** `CriminalCode/2`.

Per section, both versions cite the same targets, but these citations sit in different units because the versions divide the text differently (see the unit-structure findings):

| Node | English only | French only |
|---|---|---|
| `2/def/weapon` | — | `267`, `272`, `88` |
| `7/2.2` | — | `7/2.1/b`, `7/2.1/c`, `7/2.1/d`, `7/2.1/e`, `7/2.1/f`, `7/2.1/g` |
| `7/2.2/a` | `7/2.1/b`, `7/2.1/c`, `7/2.1/d`, `7/2.1/e`, `7/2.1/f`, `7/2.1/g` | — |

## M3-F010 — Unit structure differs between the versions at `2/def (French-only repealed definitions)`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/2/def`.

French only: `2/def/fr-acte-de-gangsterisme`, `2/def/fr-gang`. The French version keeps repealed definitions that the English version no longer prints; they are kept as marked repealed nodes.

## M3-F011 — Unit structure differs between the versions at `2/def/associated-personnel`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/2/def/associated-personnel`.

English only: `2/def/associated-personnel/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F012 — Unit structure differs between the versions at `2/def/justice-system-participant`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/2/def/justice-system-participant`.

English only: `2/def/justice-system-participant/c/i`, `2/def/justice-system-participant/c/ii`, `2/def/justice-system-participant/c/iii`, `2/def/justice-system-participant/c/iv`, `2/def/justice-system-participant/c/v`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F013 — Unit structure differs between the versions at `2/def/offence-related-property`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/2/def/offence-related-property`.

English only: `2/def/offence-related-property/a`, `2/def/offence-related-property/b`, `2/def/offence-related-property/c`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F014 — Unit structure differs between the versions at `2/def/railway-equipment`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/2/def/railway-equipment`.

English only: `2/def/railway-equipment/a`, `2/def/railway-equipment/b`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F015 — Unit structure differs between the versions at `2/def/weapon`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/2/def/weapon`.

English only: `2/def/weapon/a`, `2/def/weapon/b`, `2/def/weapon/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F016 — Unit structure differs between the versions at `22.1/a`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/22.1/a`.

English only: `22.1/a/i`, `22.1/a/ii`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F017 — Unit structure differs between the versions at `6/3`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/6/3`.

English only: `6/3/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F018 — Unit structure differs between the versions at `7/11`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/7/11`.

English only: `7/11/a`, `7/11/b`, `7/11/c`, `7/11/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F019 — Unit structure differs between the versions at `7/2.2`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/7/2.2`.

English only: `7/2.2/b/i`, `7/2.2/b/ii`. The two versions divide subsection 7(2.2) differently. In English, paragraph (a) is the condition “if it is committed as described in any of paragraphs (2.1)(b) to (g)”, and (b) is the condition that the offender is found in a state party to (i) the Convention or (ii) the Protocol. In French, the lead-in states both conditions, and paragraphs (a) and (b) are the Convention and the Protocol. Pairing by key therefore pairs English 7(2.2)(a) with French 7(2.2)(a) although they are not parallel texts, and English (b)(i)–(ii) have no French units. The node pairs are recorded as the source keys them; the misalignment is not resolved.

## M3-F020 — Unit structure differs between the versions at `7/2.3`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/7/2.3`.

English only: `7/2.3/a`, `7/2.3/b`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F021 — Unit structure differs between the versions at `7/2.35`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/7/2.35`.

English only: `7/2.35/a`, `7/2.35/b`, `7/2.35/c`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F022 — Unit structure differs between the versions at `7/9`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/7/9`.

English only: `7/9/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F023 — Part I definitions used nowhere in Part I

**Kind:** defined-but-unused (catalogue).
**Provision:** `CriminalCode/2`.

42 tranche-1 English term nodes govern no use in Part I text. Most serve other Parts (their Act-wide scope reaches them); the last columns count occurrences of their surface forms in the whole Code and within the stated scope.

| Term | Definition | Status | Code occurrences | In scope |
|---|---|---|---|---|
| audioconference | `2/def/audioconference` | inForce | 35 | 35 |
| bank-note | `2/def/bank-note` | inForce | 11 | 11 |
| court of appeal | `2/def/court-of-appeal` | inForce | 20 | 20 |
| court of criminal jurisdiction | `2/def/court-of-criminal-jurisdiction` | inForce | 23 | 23 |
| document of title to goods | `2/def/document-of-title-to-goods` | inForce | 3 | 3 |
| feeble-minded person | `2/def/feeble-minded-person` | repealed | 0 | 0 |
| Her Majesty’s Forces | `2/def/her-majestys-forces` | inForce | 0 | 0 |
| highway | `2/def/highway` | inForce | 5 | 5 |
| intimate partner | `2/def/intimate-partner` | inForce | 40 | 40 |
| justice system participant | `2/def/justice-system-participant` | inForce | 24 | 24 |
| magistrate | `2/def/magistrate` | repealed | 0 | 0 |
| motor vehicle | `2/def/motor-vehicle` | inForce | 61 | 61 |
| newly-born child | `2/def/newly-born-child` | inForce | 3 | 3 |
| night | `2/def/night` | inForce | 5 | 5 |
| nuclear facility | `2/def/nuclear-facility` | inForce | 3 | 3 |
| offence-related property | `2/def/offence-related-property` | inForce | 19 | 19 |
| offensive weapon | `2/def/offensive-weapon` | inForce | 3 | 3 |
| public stores | `2/def/public-stores` | inForce | 4 | 4 |
| steal | `2/def/steal` | inForce | 41 | 41 |
| street racing | `2/def/street-racing` | repealed | 0 | 0 |
| superior court of criminal jurisdiction | `2/def/superior-court-of-criminal-jurisdiction` | inForce | 75 | 75 |
| testamentary instrument | `2/def/testamentary-instrument` | inForce | 12 | 12 |
| valuable mineral | `2/def/valuable-mineral` | inForce | 16 | 16 |
| videoconference | `2/def/videoconference` | inForce | 45 | 45 |
| wreck | `2/def/wreck` | inForce | 17 | 17 |
| ammunition | `2.1` | inForce | 63 | 63 |
| antique firearm | `2.1` | inForce | 5 | 5 |
| automatic firearm | `2.1` | inForce | 8 | 8 |
| cartridge magazine | `2.1` | inForce | 5 | 5 |
| cross-bow | `2.1` | inForce | 27 | 27 |
| firearm part | `2.1` | inForce | 52 | 52 |
| handgun | `2.1` | inForce | 10 | 10 |
| imitation firearm | `2.1` | inForce | 7 | 7 |
| prohibited ammunition | `2.1` | inForce | 87 | 87 |
| prohibited device | `2.1` | inForce | 94 | 94 |
| prohibited firearm | `2.1` | inForce | 54 | 54 |
| prohibited weapon | `2.1` | inForce | 72 | 72 |
| replica firearm | `2.1` | inForce | 6 | 6 |
| restricted firearm | `2.1` | inForce | 51 | 51 |
| restricted weapon | `2.1` | inForce | 70 | 70 |
| licence | `2.1` | inForce | 94 | 94 |
| registration certificate | `2.1` | inForce | 45 | 45 |

## M3-F024 — “Her Majesty’s Forces” is defined but used nowhere in the Code

**Kind:** defined-but-unused (whole Code).
**Provision:** `CriminalCode/2/def/her-majestys-forces`.

The in-force definition at `2/def/her-majestys-forces` (scope: the Act) defines a term whose surface forms occur nowhere else in the English text of the pinned Code. The definition is kept as a node; nothing is inferred about its purpose.

## M3-F025 — “Convention” used in Part I outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/7/2.02`.

1 occurrence at `7/2.02`. The Code defines “Convention” at `7/2.02` (scope: `7/2.01`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. One occurrence lies in the defining provision itself, outside the scope that provision states for its own definition. Contexts: “…ne at The Hague on May 14, 1954. Article 1 of the Convention is set out in the schedule to the Cultural Proper…”

## M3-F026 — “competent authority” used in Part I outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/2.3/2/e`.

1 occurrence at `2.3/2/e`. The Code defines “competent authority” at `25.1/1/def/competent-authority` (scope: `25.1`, `25.2`, `25.3`, `25.4`); `113/5` (scope: `113`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…e release of a person by a peace officer or other competent authority — including a condition to appear at a specified …”

## M3-F027 — “flight” used in Part I outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/25/4/c`.

2 occurrences at `25/4/c`, `25/4/e`. The Code defines “flight” at `7/8` (scope: `7`, `2/def/peace-officer`, `27.1`, `76`, `77`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…the person to be arrested takes flight to avoid arrest;…” / “…the flight cannot be prevented by reasonable means in a less…”

## M3-F028 — “judge” used in Part I outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/2/def/audioconference`.

12 occurrences at `2/def/audioconference`, `2/def/court-of-criminal-jurisdiction/a`, `2/def/court-of-criminal-jurisdiction/b`, `2/def/justice-system-participant/b/iii`, `2/def/recognizance`, `2/def/summons`, `2/def/videoconference`, `3.1/1`, `3.1/2`, `9/continued`, `10/1`, `10/2`. The Code defines “judge” at `83.039/4` (scope: `83.039`); `83.05/11` (scope: `83.05`); `83.222/8/def/judge` (scope: `83.222`); `83.223/11/def/judge` (scope: `83.223`); `164/8/def/judge` (scope: `164`); `164.1/10` (scope: `164.1`); `320/8/def/judge` (scope: `320`); `462.3/1/def/judge` (scope: Part XII.2); `487.011/def/judge` (scope: `487.011`, `487.012`, `487.013`, `487.0131`, `487.014`, `487.0141`, `487.015`, `487.016`, `487.017`, `487.018`, `487.019`, `487.0191`, `487.0192`, `487.01921`, `487.0193`, `487.0194`, `487.0195`, `487.0196`, `487.0197`, `487.0198`, `487.0199`); `488.1/1/def/judge` (scope: `488.1`); `490.2/5` (scope: `490.2`, `490.5`, `490.8`); `492.1/8/def/judge` (scope: `492.1`); `492.2/6/def/judge` (scope: `492.2`); `493/def/judge` (scope: Part XVI); `552/def/judge` (scope: Part XIX); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ns any means of telecommunication that allows the judge or justice and any individual to communicate oral…” / “…the peace, when presided over by a superior court judge,…” / “…a provincial court judge or judge acting under Part XIX, and…” / “…a judge and a justice,…” / …

## M3-F029 — Terms the Code defines only for other Parts, used in Part I

**Kind:** used-but-undefined (catalogue).
**Provision:** `CriminalCode/part/I`.

72 surface forms occur in Part I text (637 occurrences) that the Code defines only in provisions whose stated scope does not reach Part I. In Part I they bear their ordinary meaning; the list is a catalogue of shared vocabulary, not a claim of error. Occurrence sites are in `data/m3/definitions.json`.

| Surface | Part I occurrences | Defined at (division) |
|---|---|---|
| Canadian | 30 | `83.01/1/def/canadian` (II.1) |
| Minister | 7 | `672.68/1` (XX.1), `696.7/def/minister` (XXI.2) |
| Proceedings | 1 | `785/def/proceedings` (XXVII) |
| accused | 7 | `493/def/accused` (XVI), `672.1/1/def/accused` (XX.1), `716/def/accused` (XXIII) |
| agent | 5 | `426/4` (X) |
| aircraft | 41 | `214/def/aircraft` (VIII) |
| association | 5 | `204/11` (VII) |
| chairperson | 2 | `672.1/1/def/chairperson` (XX.1) |
| child | 1 | `172/3` (V), `214/def/child` (VIII) |
| company | 2 | `400/2` (X) |
| consent | 9 | `153.1/2` (V), `273.1/1` (VIII) |
| conveyance | 2 | `320.11/def/conveyance` (VIII.1) |
| court | 22 | `164.1/10` (V), `164/8/def/court` (V), `320/8/def/court` (VIII), `492.21/def/court` (XV.1), `601/10` (XX), `672.1/1/def/court` (XX.1), `715.3/1/def/court` (XXII.1), `716/def/court` (XXIII), `752/def/court` (XXIV), `83.222/8/def/court` (II.1), `83.223/11/def/court` (II.1) |
| courts | 1 | `164.1/10` (V), `164/8/def/court` (V), `320/8/def/court` (VIII), `492.21/def/court` (XV.1), `601/10` (XX), `672.1/1/def/court` (XX.1), `715.3/1/def/court` (XXII.1), `716/def/court` (XXIII), `752/def/court` (XXIV), `83.222/8/def/court` (II.1), `83.223/11/def/court` (II.1) |
| current | 1 | `448/def/current` (XII) |
| device | 2 | `327/4` (IX), `342.2/4` (IX), `52.2/3` (II), `82.2` (II) |
| disposition | 1 | `672.1/1/def/disposition` (XX.1) |
| document | 6 | `321/def/document` (IX), `487.011/def/document` (XV), `488.01/1/def/document` (XV), `488.1/1/def/document` (XV) |
| documents | 1 | `321/def/document` (IX), `487.011/def/document` (XV), `488.01/1/def/document` (XV), `488.1/1/def/document` (XV) |
| duties | 13 | `219/2` (VIII) |
| duty | 7 | `219/2` (VIII) |
| entity | 1 | `83.01/1/def/entity` (II.1) |
| escape | 2 | `149/2` (IV) |
| evidence | 9 | `118/def/evidence` (IV), `136/2` (IV) |
| evidences | 3 | `118/def/evidence` (IV), `136/2` (IV) |
| fixed platform | 4 | `78.1/5/def/fixed-platform` (II) |
| functions | 7 | `342.1/2/def/function` (IX) |
| goods | 6 | `379` (X) |
| government | 7 | `118/def/government` (IV) |
| guardian | 1 | `150/def/guardian` (V), `214/def/guardian` (VIII), `280/2` (VIII) |
| informant | 4 | `785/def/informant` (XXVII) |
| information | 11 | `785/def/information` (XXVII) |
| interest | 9 | `347.1/1/def/interest` (IX), `347/2/def/interest` (IX) |
| keeper | 2 | `197/1/def/keeper` (VII) |
| lawyer | 1 | `488.1/1/def/lawyer` (XV) |
| offence | 196 | `183/def/offence` (VI), `715.3/1/def/offence` (XXII.1) |
| offences | 4 | `183/def/offence` (VI), `715.3/1/def/offence` (XXII.1) |
| office | 3 | `118/def/office` (IV) |
| officer | 19 | `488.01/1/def/officer` (XV), `488.1/1/def/officer` (XV) |
| officers | 2 | `488.01/1/def/officer` (XV), `488.1/1/def/officer` (XV) |
| official | 7 | `118/def/official` (IV), `269.1/2/def/official` (VIII) |
| officials | 3 | `118/def/official` (IV), `269.1/2/def/official` (VIII) |
| order | 12 | `462.371/1` (XII.2), `785/def/order` (XXVII) |
| orders | 1 | `462.371/1` (XII.2), `785/def/order` (XXVII) |
| pardon | 1 | `490.011/1/def/pardon` (XV) |
| parties | 4 | `672.1/1/def/party` (XX.1) |
| party | 25 | `672.1/1/def/party` (XX.1) |
| place | 18 | `197/1/def/place` (VII), `244.2/2` (VIII), `286.1/5` (VIII), `348/3` (IX), `98/2` (III) |
| police officer | 2 | `183/def/police-officer` (VI), `462.48/17` (XII.2) |
| prescribed | 2 | `672.1/1/def/prescribed` (XX.1), `84/1/def/prescribed` (III) |
| proceedings | 32 | `785/def/proceedings` (XXVII) |
| record | 1 | `278.1/def/record` (VIII) |
| registrar | 1 | `673/def/registrar` (XXI) |
| report | 5 | `107/3` (III) |
| schedule | 1 | `762/2/def/schedule` (XXV) |
| sentence | 4 | `673/def/sentence` (XXI), `785/def/sentence` (XXVII) |
| ship | 11 | `477/1` (XIV), `78.1/5/def/ship` (II) |
| solicitor | 1 | `183/def/solicitor` (VI) |
| solicitors | 1 | `183/def/solicitor` (VI) |
| stamp | 4 | `376/3/def/stamp` (IX) |
| statement | 4 | `107/3` (III), `118/def/evidence` (IV) |
| superior court | 1 | `84/1/def/superior-court` (III) |
| supervisor | 1 | `742/def/supervisor` (XXIII) |
| the court of appeal | 1 | `696.3/1` (XXI.1) |
| third party | 1 | `278.11/2` (VIII) |
| transfer | 2 | `84/1/def/transfer` (III) |
| vehicle | 5 | `269.01/2/def/vehicle` (VIII) |
| vessel | 6 | `214/def/vessel` (VIII), `320.11/def/vessel` (VIII.1) |
| warrant | 17 | `493/def/warrant` (XVI) |
| witness | 3 | `118/def/witness` (IV) |
| witnesses | 2 | `118/def/witness` (IV) |
| young persons | 1 | `153/2` (V), `169.1/5` (V), `487.04/def/young-person` (XV) |

## M3-F030 — Homonym definitions: “counsel” (noun, s. 2) and “counsel” (verb, s. 22(3))

**Kind:** ambiguous use (reported, not decided).
**Provision:** `CriminalCode/22/3`.

Both definitions at `2/def/counsel` and `22/3` apply to the whole Act. The verb forms (counsels, counselled, counselling) belong to s. 22(3) alone, but the bare form “counsel” is both, so 3 uses resolve to two term nodes of different meaning: `2/def/prosecutor` “…to which this Act applies, and includes counsel acting on behalf of either of them; (po…”; `2/def/unfit-to-stand-trial` “…re a verdict is rendered or to instruct counsel to do so, and, in particular, unable on…”; `2/def/unfit-to-stand-trial/c` “…communicate with counsel; (inaptitude à subir son procès)…”. Grammar suggests the noun in each, but choosing is interpretation and is left to the reader.

## M3-F031 — Conditional definition: s. 2.1 “authorization”, “licence”, “registration certificate”

**Kind:** conditional definition (condition not evaluated).
**Provision:** `CriminalCode/2.1`.

Section 2.1 gives these words the meaning in subsection 84(1) only “when used in relation to those words and expressions” (the firearm terms). 5 Part I uses are governed only by this conditional definition: `25.1/9/b` “…ounds that the grounds for obtaining an authorization under paragraph (a) exist but it is not…”; `25.1/9/b` “…ible in the circumstances to obtain the authorization and that the act or omission is necessa…”; `25.3/1/b` “…the number of authorizations made under paragraph 25.1(9)(a) by the …”; `25.3/1/d` “…ons referred to in paragraph (a) or the authorizations referred to in paragraph (b) were made …”; `25.3/1/e` “…referred to in paragraph (a), under the authorizations referred to in paragraph (b) and in the…”. They occur in the law-enforcement justification provisions, where the condition appears unmet; the kernel records the conditional link and does not evaluate the condition.

## M3-F032 — Terms defined for the whole Act twice, consistently by incorporation

**Kind:** duplicated definition (consistent).
**Provision:** `CriminalCode/2/def/criminal-organization`.

“criminal organization” at `2/def/criminal-organization` and `467.1/1/def/criminal-organization`; “serious offence” at `2/def/serious-offence` and `467.1/1/def/serious-offence`. Subsection 467.1(1) applies its definitions “in this Act”, and section 2 also defines each term as having “the same meaning as in subsection 467.1(1)”. Uses resolve to both term nodes, which the incorporation link proves carry one meaning; the redundancy is recorded.

## M3-F033 — Definitions whose own text uses the defined term

**Kind:** self-use (catalogue).
**Provision:** `CriminalCode/2`.

36 uses lie inside a definition of the term that governs them, e.g. “day … of the same day”. The mechanical resolution is circular there; the word in the definiens bears its ordinary sense, which is interpretation.

| Definition text | Surface | Context |
|---|---|---|
| `2/def/act/a` | Act | …an Act of Parliament,… |
| `2/def/act/b` | Act | …an Act of the legislature of the for… |
| `2/def/act/c` | Act | …an Act of the legislature of a provi… |
| `2/def/act/d` | Act | …an Act or ordinance of the legislatu… |
| `2/def/attorney-general/a` | Attorney General | …h this Act applies, means the Attorney General or Solicitor General of the p… |
| `2/def/attorney-general/a` | Attorney General | … to in subsection 2.3(1), the Attorney General of Canada or the Attorney Gen… |
| `2/def/attorney-general/a` | Attorney General | …rney General of Canada or the Attorney General or Solicitor General of the p… |
| `2/def/attorney-general/b` | Attorney General | …means the Attorney General of Canada and includes his or… |
| `2/def/cattle` | cattle | …cattle means neat cattle or an animal of the bovine sp… |
| `2/def/clerk-of-the-court` | clerk of the court | …time performs the duties of a clerk of the court; (greffier du tribunal)… |
| `2/def/day` | day | … in the afternoon of the same day; (jour)… |
| `2/def/dwelling-house/a` | dwelling-house | …ing within the curtilage of a dwelling-house that is connected to it by a … |
| `2/def/explosive-substance/a` | explosive substance | …ntended to be used to make an explosive substance,… |
| `2/def/explosive-substance/b` | explosive substance | …ng an explosion in or with an explosive substance, and… |
| `2/def/firearm` | firearm | …t can be adapted for use as a firearm; (arme à feu)… |
| `2/def/justice` | justice | …justice means a justice of the peace or a provincial … |
| `2/def/justice` | justices | …dge, and includes two or more justices where two or more justices ar… |
| `2/def/justice` | justices | …re justices where two or more justices are, by law, required to act … |
| `2/def/peace-officer/b` | peace officer | …Canada who is designated as a peace officer pursuant to Part I of the Cor… |
| `2/def/peace-officer/g/ii` | peace officers | …rming them have the powers of peace officers; (agent de la paix)… |
| `2/def/prison` | prison | …n jail, public or reformatory prison, lock-up, guard-room or other… |
| `2/def/property/a` | property | …real and personal property of every description and deed… |
| `2/def/property/a` | property | …dencing the title or right to property, or giving a right to recover… |
| `2/def/property/b` | property | …property originally in the possession … |
| `2/def/property/b` | property | …ontrol of any person, and any property into or for which it has been… |
| `2/def/recognizance` | recognizance | …recognizance means a recognizance in Form 32 entered into befor… |
| `2/def/summons` | summons | …contrary intention appears, a summons in Form 6 issued by a judge o… |
| `2/def/trustee` | trustee | …s declared by any Act to be a trustee or is, by the law of a provin… |
| `2/def/trustee` | trustee | …, by the law of a province, a trustee, and, without restricting the… |
| `2/def/trustee` | trustee | … of the foregoing, includes a trustee on an express trust created b… |
| `2/def/undertaking` | undertaking | …ontrary intention appears, an undertaking in Form 10 given to a peace o… |
| `7/2.34/def/space-station` | Space Station | …means the civil international Space Station that is a multi-use facility … |
| `7/2.38/def/lunar-gateway` | Lunar Gateway | …Lunar Gateway means the civil Lunar Gateway that is a multi-use facility … |
| `7/8` | flight | …n aircraft is deemed to be in flight from the time when all extern… |
| `25.1/1/def/public-officer` | public officer | …r means a peace officer, or a public officer who has the powers of a peace… |
| `25.1/1/def/senior-official` | senior official | …senior official means a senior official who is responsible for law en… |

## M3-F034 — Definitions naming a different number of terms in the two versions

**Kind:** bilingual definition asymmetry (catalogue).
**Provision:** `CriminalCode/2`.

At these tranche-1 definition sites the versions name different numbers of terms (the French often gives two equivalents for one English term). Term nodes are kept per language; pairing is by site.

| Site | English terms | French terms |
|---|---|---|
| `2/def/every-one` | every one, person, owner | quiconque, individu, personne, propriétaire |
| `2/def/fr-acte-de-gangsterisme` | — | acte de gangstérisme |
| `2/def/fr-gang` | — | gang |
| `2/def/highway` | highway | voie publique, grande route |
| `2/def/newly-born-child` | newly-born child | enfant nouveau-né, nouveau-né |
| `2/def/property` | property | biens, propriété |
| `2/def/valuable-security` | valuable security | valeur, effet appréciable |
| `22/3` | counsel | conseiller, conseil |
| `7/8` | flight | vol, voler |

<!-- end of generated M3 findings -->

<!-- M3 tranche-2 findings: generated by tools/m3_faults.py; do not edit by hand -->

## M3 tranche-2 findings (Criminal Code)

M3 tranche 2 adds **124 findings** (M3-F035–M3-F158), generated from `data/m3/tranche2/`: the nodes, citations and definition graph of Parts II, II.1, III and IV over the joined catalogue. They are catalogue observations about the pinned consolidation and its encoding, not conclusions about the validity or meaning of any provision.

## M3-F035 — Section 83.31: the French designator “83.3(5)b)” is not in the consolidation

**Kind:** unresolved citation (source defect; nothing guessed).
**Provision:** `CriminalCode/83.31/3/b/i`.

The French text of `83.31/3/b/i` cites “alinéa 83.3(5)b)”. The English parallel cites “paragraph 83.3(5)(b)”, which resolves to `83.3/5/b`. The French consolidation prints `83.3/5` as one unit with nothing under it, where the English has `83.3/5/a`, `83.3/5/b`. The designator is therefore not in the French census, and no target is guessed: the citation is recorded as unresolved with its reason and is never given a Code witness.

## M3-F036 — Citations of repealed text from `83.13/12`

**Kind:** reference to repealed text.
**Provision:** `CriminalCode/83.13/12`.

EN “Subsections 462.33(4) and (6) to (11)”; FR “paragraphes 462.33(4) et (6) à (11)”. The census records each target below as repealed in the pinned consolidation, while the citing provision is in force and still lists it. Internal edges are kept with the target status recorded (`internal_repealed_targets_exact`); forward edges are kept as typed forward references with the target status recorded, not dropped.

| Target | Status | Division | Built by tranche | Edge |
|---|---|---|---|---|
| `462.33/7` | repealed | XII.2 | 5 | forward |

## M3-F037 — Citations of repealed text from `83.222/6`

**Kind:** reference to repealed text.
**Provision:** `CriminalCode/83.222/6`.

EN “sections 673 to 696”; FR “articles 673 à 696”. The census records each target below as repealed in the pinned consolidation, while the citing provision is in force and still lists it. Internal edges are kept with the target status recorded (`internal_repealed_targets_exact`); forward edges are kept as typed forward references with the target status recorded, not dropped.

| Target | Status | Division | Built by tranche | Edge |
|---|---|---|---|---|
| `681` | repealed | XXI | 9 | forward |
| `690` | repealed | XXI | 9 | forward |

## M3-F038 — Citations of repealed text from `83.223/8`

**Kind:** reference to repealed text.
**Provision:** `CriminalCode/83.223/8`.

EN “sections 673 to 696”; FR “articles 673 à 696”. The census records each target below as repealed in the pinned consolidation, while the citing provision is in force and still lists it. Internal edges are kept with the target status recorded (`internal_repealed_targets_exact`); forward edges are kept as typed forward references with the target status recorded, not dropped.

| Target | Status | Division | Built by tranche | Edge |
|---|---|---|---|---|
| `681` | repealed | XXI | 9 | forward |
| `690` | repealed | XXI | 9 | forward |

## M3-F039 — Citations of repealed text from `111/10`

**Kind:** reference to repealed text.
**Provision:** `CriminalCode/111/10`.

EN “sections 785 to 812, 816 to 819 and 829 to 838”; FR “articles 785 à 812, 816 à 819 et 829 à 838”. The census records each target below as repealed in the pinned consolidation, while the citing provision is in force and still lists it. Internal edges are kept with the target status recorded (`internal_repealed_targets_exact`); forward edges are kept as typed forward references with the target status recorded, not dropped.

| Target | Status | Division | Built by tranche | Edge |
|---|---|---|---|---|
| `791` | repealed | XXVII | 11 | forward |
| `792` | repealed | XXVII | 11 | forward |
| `793` | repealed | XXVII | 11 | forward |
| `796+797` | repealed | XXVII | 11 | forward |
| `805` | repealed | XXVII | 11 | forward |

## M3-F040 — Citations of repealed text from `117.011/9`

**Kind:** reference to repealed text.
**Provision:** `CriminalCode/117.011/9`.

EN “sections 785 to 812, 816 to 819 and 829 to 838”; FR “articles 785 à 812, 816 à 819 et 829 à 838”. The census records each target below as repealed in the pinned consolidation, while the citing provision is in force and still lists it. Internal edges are kept with the target status recorded (`internal_repealed_targets_exact`); forward edges are kept as typed forward references with the target status recorded, not dropped.

| Target | Status | Division | Built by tranche | Edge |
|---|---|---|---|---|
| `791` | repealed | XXVII | 11 | forward |
| `792` | repealed | XXVII | 11 | forward |
| `793` | repealed | XXVII | 11 | forward |
| `796+797` | repealed | XXVII | 11 | forward |
| `805` | repealed | XXVII | 11 | forward |

## M3-F041 — Citations of repealed text from `117.05/9`

**Kind:** reference to repealed text.
**Provision:** `CriminalCode/117.05/9`.

EN “sections 785 to 812, 816 to 819 and 829 to 838”; FR “articles 785 à 812, 816 à 819 et 829 à 838”. The census records each target below as repealed in the pinned consolidation, while the citing provision is in force and still lists it. Internal edges are kept with the target status recorded (`internal_repealed_targets_exact`); forward edges are kept as typed forward references with the target status recorded, not dropped.

| Target | Status | Division | Built by tranche | Edge |
|---|---|---|---|---|
| `791` | repealed | XXVII | 11 | forward |
| `792` | repealed | XXVII | 11 | forward |
| `793` | repealed | XXVII | 11 | forward |
| `796+797` | repealed | XXVII | 11 | forward |
| `805` | repealed | XXVII | 11 | forward |

## M3-F042 — Citations of repealed text from `117.11`

**Kind:** reference to repealed text.
**Provision:** `CriminalCode/117.11`.

EN “sections 89, 90, 91, 93, 97, 101, 104 and 105”; FR “articles 89, 90, 91, 93, 97, 101, 104 et 105”. The census records each target below as repealed in the pinned consolidation, while the citing provision is in force and still lists it. Internal edges are kept with the target status recorded (`internal_repealed_targets_exact`); forward edges are kept as typed forward references with the target status recorded, not dropped.

| Target | Status | Division | Built by tranche | Edge |
|---|---|---|---|---|
| `97` | repealed | III | 2 | internal |

## M3-F043 — Section 52.1: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/52.1`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `52.1/2/i` (paragraph): “paragraph (i) of the definition essential infrastructure in subsection (2)” | `52.1/6` | — |
| `52.1/2` (subsection): “de la définition de infrastructure essentielle à l’alinéa (2)i)” | — | `52.1/6` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F044 — Section 57: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/57`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `57/1/b/i` (subparagraph): “sous-alinéa (i)” | — | `57/1/b/ii` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F045 — Section 82.1: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/82.1`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `82/2` (subsection): “subsection 82(2)” | `82.1` ×2 | `82.1` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F046 — Section 83.032: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/83.032`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `83.032/6/a` (paragraph): “paragraphs (6)(a) to (e)” | `83.032/8` | — |
| `83.032/6/b` (paragraph): “paragraphs (6)(a) to (e)” | `83.032/8` | — |
| `83.032/6/c` (paragraph): “paragraphs (6)(a) to (e)” | `83.032/8` | — |
| `83.032/6/d` (paragraph): “paragraphs (6)(a) to (e)” | `83.032/8` | — |
| `83.032/6/e` (paragraph): “paragraphs (6)(a) to (e)” | `83.032/8` | — |
| `83.032/6` (subsection): “paragraphe (6)” | — | `83.032/8` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F047 — Section 83.033: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/83.033`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `83.033/2` (subsection): “subsection (2)” | `83.033/3` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F048 — Section 83.035: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/83.035`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `83.035/1` (subsection): “subsection (1)” | `83.035/2` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F049 — Section 83.036: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/83.036`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `83.036/1` (subsection): “subsection (1)” | `83.036/2` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F050 — Section 83.038: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/83.038`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `83.038/1` (subsection): “subsection (1)” | `83.038/2`, `83.038/3` | `83.038/2` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F051 — Section 83.039: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/83.039`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `83.039/1` (subsection): “subsection (1)” | `83.039/2`, `83.039/2.1`, `83.039/3` | `83.039/2`, `83.039/3` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F052 — Section 83.05: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/83.05`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `83.05/2` (subsection): “subsection (2)” | `83.05/3`, `83.05/4`, `83.05/8` | `83.05/8` |
| `83.05/4` (subsection): “subsection (4)” | `83.05/5` | — |
| `83.05/5` (subsection): “subsection (5)” | `83.05/6` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F053 — Section 83.09: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/83.09`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `83.09/2` (subsection): “subsection (2)” | `83.09/4` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F054 — Section 83.11: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/83.11`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `83.11/2` (subsection): “subsection (2)” | `83.11/3`, `83.11/4/a`, `83.11/4/b` | `83.11/3`, `83.11/4/a` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F055 — Section 83.13: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/83.13`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `83.13/2/a` (paragraph): “paragraph (a)” | `83.13/2/b` | — |
| `83.13/1` (subsection): “subsection (1)” | `83.13/1.1`, `83.13/2` | `83.13/2` |
| `83.13/2` (subsection): “subsection (2)” | `83.13/3`, `83.13/4` | `83.13/3` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F056 — Section 83.14: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/83.14`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `83.14/1` (subsection): “subsection (1)” | `83.14/2`, `83.14/3`, `83.14/4`, `83.14/6`, `83.14/7`, `83.14/9` | `83.14/3`, `83.14/4`, `83.14/6`, `83.14/7`, `83.14/9` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F057 — Section 83.21: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/83.21`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `83.21/2/a` (paragraph): “paragraph (a)” | `83.21/2/b`, `83.21/2/c`, `83.21/2/d`, `83.21/2/f` | `83.21/2/f` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F058 — Section 83.223: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/83.223`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `83.223/5` (subsection): “subsection (5)”, “subsection (5) or (6)”, “subsections (5) to (7)” | `83.223/10`, `83.223/3`, `83.223/8` | `83.223/10`, `83.223/3`, `83.223/6`, `83.223/8` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F059 — Section 83.3: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/83.3`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `83.3/4/a` (paragraph): “alinéa (4)a)” | — | `83.3/5` |
| `83.3/6/a` (paragraph): “paragraph (6)(a) or (b)”, “paragraph (a) or (b)” | `83.3/5`, `83.3/6` | `83.3/5` |
| `83.3/6/b` (paragraph): “paragraph (6)(a) or (b)”, “paragraph (a) or (b)” | `83.3/5`, `83.3/6` | `83.3/5` |
| `83.3/4/a/i` (subparagraph): “subparagraph (4)(a)(i)” | `83.3/5` | — |
| `83.3/7/b/i` (subparagraph): “subparagraph (7)(b)(i)”, “subparagraph (i)” | `83.3/7/b/ii`, `83.3/8/b` | `83.3/8/b` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F060 — Section 83.31: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/83.31`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `83.3/5/b` (paragraph): “paragraph 83.3(5)(b)” | `83.31/3/b/i` | — |
| an unresolved designator: “alinéa 83.3(5)b)” | — | `83.31/3/b/i` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F061 — Section 83.33: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/83.33`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `83.3` (section): “section 83.3” | `83.33/2` ×3 | `83.33/2` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F062 — Section 85: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/85`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `85/1` (subsection): “subsection (1) or (2)” | `85/3`, `85/4` ×2 | `85/3`, `85/4` |
| `85/2` (subsection): “subsection (1) or (2)” | `85/3`, `85/4` ×2 | `85/3`, `85/4` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F063 — Section 99: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/99`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `99/1/a` (paragraph): “paragraph (a)” | `99/1/b` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F064 — Section 109: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/109`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `109/2/a` (paragraph): “alinéa (2)a)” | — | `109/4` |
| `109/2/a/ii` (subparagraph): “subparagraph (2)(a)(ii)” | `109/4` | — |
| `109/1` (subsection): “subsection (1)” | `109/2`, `109/3`, `109/5` | `109/5` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F065 — Section 110: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/110`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `110/1` (subsection): “subsection (1)” | `110/2`, `110/2.1`, `110/3`, `110/5` | `110/3`, `110/5` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F066 — Section 110.1: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/110.1`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `110.1/1` (subsection): “subsection (1)” | `110.1/2`, `110.1/3` | `110.1/3` |
| `110.1/3` (subsection): “subsection (3)” | `110.1/5`, `110.1/6`, `110.1/8`, `110.1/8/a`, `110.1/8/c`, `110.1/9` | `110.1/5`, `110.1/6`, `110.1/8/a`, `110.1/8/c`, `110.1/9` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F067 — Section 110.3: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/110.3`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `110.3/1/a` (paragraph): “alinéa a)” | — | `110.3/1/b` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F068 — Section 111: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/111`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `111/1` (subsection): “subsection (1)” | `111/2`, `111/3`, `111/4`, `111/5`, `111/6` | `111/5`, `111/6` |
| `111/5` (subsection): “subsection (5)” | `111/7`, `111/8`, `111/9` | `111/7` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F069 — Section 113: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/113`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `113/1` (subsection): “subsection (1)” | `113/2`, `113/3`, `113/4` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F070 — Section 115: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/115`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `115/1` (subsection): “Subsection (1)”, “subsection (1)” | `115/1.1`, `115/2` | `115/1.1` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F071 — Section 117.0101: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/117.0101`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `117.0101/1` (subsection): “subsection (1)” | `117.0101/2`, `117.0101/3` ×2 | `117.0101/3` |
| `117.0101/3` (subsection): “subsection (3)” | `117.0101/10`, `117.0101/11`, `117.0101/12`, `117.0101/12/a`, `117.0101/12/b`, `117.0101/5`, `117.0101/6`, `117.0101/7`, `117.0101/9` | `117.0101/10`, `117.0101/11`, `117.0101/12`, `117.0101/12/a`, `117.0101/12/b`, `117.0101/6`, `117.0101/7`, `117.0101/9` |
| `117.0101/6` (subsection): “subsection (6)”, “subsection (6) or (7)” | `117.0101/10`, `117.0101/11`, `117.0101/12`, `117.0101/7`, `117.0101/8` | `117.0101/10`, `117.0101/11`, `117.0101/12`, `117.0101/8` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F072 — Section 117.0103: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/117.0103`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `117.0103/1/a` (paragraph): “alinéa a)” | — | `117.0103/1/b` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F073 — Section 117.011: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/117.011`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `117.011/1` (subsection): “subsection (1)” | `117.011/2`, `117.011/3`, `117.011/4`, `117.011/5` ×2 | `117.011/5` |
| `117.011/5` (subsection): “subsection (5)” | `117.011/6`, `117.011/7`, `117.011/8` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F074 — Section 117.02: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/117.02`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `117.02/1` (subsection): “subsection (1)” | `117.02/2` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F075 — Section 117.03: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/117.03`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `117.03/1` (subsection): “subsection (1)” | `117.03/2`, `117.03/3` | — |
| `117.03/2` (subsection): “subsection (2)” | `117.03/3` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F076 — Section 117.04: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/117.04`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `117.04/1` (subsection): “subsection (1)”, “subsection (1) or (2)” | `117.04/2`, `117.04/3`, `117.04/4` | `117.04/3`, `117.04/4` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F077 — Section 117.05: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/117.05`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `117.05/1` (subsection): “subsection (1)” | `117.05/2`, `117.05/3`, `117.05/4`, `117.05/8` | `117.05/8` |
| `117.05/4` (subsection): “subsection (4)” | `117.05/5`, `117.05/6`, `117.05/7`, `117.05/8` | `117.05/5`, `117.05/6`, `117.05/8` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F078 — Section 117.09: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/117.09`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `117.09/5` (subsection): “subsection (5)” | `117.09/6`, `117.09/7` | `117.09/6` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F079 — Section 117.14: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/117.14`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `117.14/1` (subsection): “subsection (1)” | `117.14/2`, `117.14/3` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F080 — Citations placed in different units in the two versions

**Kind:** bilingual citation placement.
**Provision:** `CriminalCode/117`.

Per section, both versions cite the same targets, but these citations sit in different units because the versions divide the text differently (see the unit-structure findings):

| Node | English only | French only |
|---|---|---|
| `117` | — | `115/1` |
| `117/a` | `115/1` | — |
| `94/1/b/ii` | — | `117.07`, `117.071`, `117.08`, `117.09`, `117.1` |

## M3-F081 — Unit structure differs between the versions at `100/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/100/1`.

English only (paragraphs and continued text): `100/1/a`, `100/1/b`, `100/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F082 — Unit structure differs between the versions at `103/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/103/1`.

English only (continued text): `103/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F083 — Unit structure differs between the versions at `104/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/104/1`.

English only (continued text): `104/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F084 — Unit structure differs between the versions at `106/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/106/1`.

English only (paragraphs and continued text): `106/1/a`, `106/1/b`, `106/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F085 — Unit structure differs between the versions at `109/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/109/1`.

English only (continued text): `109/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F086 — Unit structure differs between the versions at `109/2`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/109/2`.

English only (subparagraphs): `109/2/a/i`, `109/2/a/ii`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F087 — Unit structure differs between the versions at `110.1/7`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/110.1/7`.

English only (paragraphs): `110.1/7/a`, `110.1/7/b`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F088 — Unit structure differs between the versions at `110/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/110/1`.

English only (continued text): `110/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F089 — Unit structure differs between the versions at `113/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/113/1`.

English only (continued text): `113/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F090 — Unit structure differs between the versions at `117.0101/8`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/117.0101/8`.

English only (paragraphs): `117.0101/8/a`, `117.0101/8/b`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F091 — Unit structure differs between the versions at `117.011/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/117.011/1`.

English only (paragraphs): `117.011/1/a`, `117.011/1/b`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F092 — Unit structure differs between the versions at `117.02/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/117.02/1`.

English only (paragraphs and continued text): `117.02/1/a`, `117.02/1/b`, `117.02/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F093 — Unit structure differs between the versions at `117.03/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/117.03/1`.

English only (paragraphs and continued text): `117.03/1/a`, `117.03/1/b`, `117.03/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F094 — Unit structure differs between the versions at `117.03/2`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/117.03/2`.

English only (paragraphs and continued text): `117.03/2/a`, `117.03/2/b`, `117.03/2/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F095 — Unit structure differs between the versions at `117.04/3`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/117.04/3`.

English only (paragraphs): `117.04/3/a`, `117.04/3/b`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F096 — Unit structure differs between the versions at `117.07/2`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/117.07/2`.

English only (subparagraphs): `117.07/2/e/i`, `117.07/2/e/ii`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F097 — Unit structure differs between the versions at `117.08/continued`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/117.08/continued`.

English only (continued text): `117.08/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F098 — Unit structure differs between the versions at `117/continued`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/117/continued`.

English only (continued text): `117/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F099 — Unit structure differs between the versions at `53/continued`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/53/continued`.

English only (continued text): `53/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F100 — Unit structure differs between the versions at `56/continued`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/56/continued`.

English only (continued text): `56/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F101 — Unit structure differs between the versions at `57/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/57/1`.

English only (continued text): `57/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F102 — Unit structure differs between the versions at `57/7`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/57/7`.

English only (continued text): `57/7/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F103 — Unit structure differs between the versions at `61/continued`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/61/continued`.

English only (continued text): `61/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F104 — Unit structure differs between the versions at `67/a`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/67/a`.

English only (paragraph): `67/a`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F105 — Unit structure differs between the versions at `67/b`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/67/b`.

English only (paragraph): `67/b`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F106 — Unit structure differs between the versions at `67/c`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/67/c`.

English only (paragraph): `67/c`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F107 — Unit structure differs between the versions at `67/continued`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/67/continued`.

English only (continued text): `67/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F108 — Unit structure differs between the versions at `76/continued`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/76/continued`.

English only (continued text): `76/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F109 — Unit structure differs between the versions at `77/continued`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/77/continued`.

English only (continued text): `77/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F110 — Unit structure differs between the versions at `78.1/2`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/78.1/2`.

English only (continued text): `78.1/2/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F111 — Unit structure differs between the versions at `78/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/78/1`.

English only (continued text): `78/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F112 — Unit structure differs between the versions at `83.18/3`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/83.18/3`.

English only (subparagraphs): `83.18/3/c/i`, `83.18/3/c/ii`, `83.18/3/e/i`, `83.18/3/e/ii`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F113 — Unit structure differs between the versions at `83.3/11`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/83.3/11`.

English only (paragraphs): `83.3/11/a`, `83.3/11/b`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F114 — Unit structure differs between the versions at `83.3/4`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/83.3/4`.

English only (subparagraphs): `83.3/4/a/i`, `83.3/4/a/ii`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F115 — Unit structure differs between the versions at `83.3/5`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/83.3/5`.

English only (paragraphs): `83.3/5/a`, `83.3/5/b`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F116 — Unit structure differs between the versions at `83/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/83/1`.

English only (continued text): `83/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F117 — Unit structure differs between the versions at `84/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/84/1`.

English only (paragraphs, subparagraphs, continued text and definition): `84/1/def/antique-firearm/a`, `84/1/def/antique-firearm/b`, `84/1/def/prescribed`, `84/1/def/prohibited-firearm/a/continued`, `84/1/def/prohibited-firearm/a/i`, `84/1/def/prohibited-firearm/a/ii`, `84/1/def/prohibited-firearm/b/i`, `84/1/def/prohibited-firearm/b/ii`, `84/1/def/restricted-firearm/b/i`, `84/1/def/restricted-firearm/b/ii`, `84/1/def/restricted-firearm/b/iii`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F118 — Unit structure differs between the versions at `84/3`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/84/3`.

English only (subparagraphs): `84/3/b/i`, `84/3/b/ii`, `84/3/c/i`, `84/3/c/ii`, `84/3/d/i`, `84/3/d/ii`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F119 — Unit structure differs between the versions at `84/4`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/84/4`.

English only (subparagraphs): `84/4/b/i`, `84/4/b/ii`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F120 — Unit structure differs between the versions at `85/2`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/85/2`.

English only (continued text): `85/2/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F121 — Unit structure differs between the versions at `91/4`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/91/4`.

English only (subparagraphs): `91/4/b/i`, `91/4/b/ii`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F122 — Unit structure differs between the versions at `92/4`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/92/4`.

English only (subparagraphs): `92/4/b/i`, `92/4/b/ii`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F123 — Unit structure differs between the versions at `94/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/94/1`.

English only (clauses): `94/1/a/i/A`, `94/1/a/i/B`, `94/1/a/ii/A`, `94/1/a/ii/B`, `94/1/b/ii/A`, `94/1/b/ii/B`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F124 — Unit structure differs between the versions at `99/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/99/1`.

English only (paragraphs and continued text): `99/1/a`, `99/1/b`, `99/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F125 — tranche 2 definitions used nowhere in tranche 2

**Kind:** defined-but-unused (catalogue).
**Provision:** `CriminalCode/2`.

6 tranche-2 English term nodes govern no use in tranche 2 text. Most serve other Parts (their Act-wide scope reaches them); the last columns count occurrences of their surface forms in the whole Code and within the stated scope.

| Term | Definition | Status | Code occurrences | In scope |
|---|---|---|---|---|
| data | `83.223/11/def/data` | repealed | 43 | 0 |
| tobacco product | `121.1/1` | inForce | 2 | 0 |
| raw leaf tobacco | `121.1/1` | inForce | 2 | 0 |
| packaged | `121.1/1` | inForce | 1 | 0 |
| stamped | `121.1/1` | inForce | 1 | 0 |
| evidence | `136/2` | inForce | 727 | 0 |

## M3-F126 — “Canadian” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/46/3`.

8 occurrences at `46/3`, `56/a`, `56/b`, `56/c`, `75/a`, `75/b`, `75/c`, `117.07/2/i`. The Code defines “Canadian” at `83.01/1/def/canadian` (scope: Part II.1); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…Notwithstanding subsection (1) or (2), a Canadian citizen or a person who owes allegiance to Her Ma…” / “…persuades or counsels a member of the Royal Canadian Mounted Police to desert or absent himself withou…” / “…sists, harbours or conceals a member of the Royal Canadian Mounted Police who he knows is a deserter or abse…” / “…aids or assists a member of the Royal Canadian Mounted Police to desert or absent himself withou…” / …

## M3-F127 — “break” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/63/3`.

3 occurrences at `63/3`, `144/a`, `144/b`. The Code defines “break” at `98/2` (scope: `98`); `321/def/break` (scope: Part IX); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ne of them against persons who are threatening to break and enter it for the purpose of committing an ind…” / “…by force or violence breaks a prison with intent to set at liberty himself or…” / “…with intent to escape forcibly breaks out of, or makes any breach in, a cell or other p…”

## M3-F128 — “competent authority” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/114`.

4 occurrences at `114`, `114/continued`, `117`, `117/continued`. The Code defines “competent authority” at `25.1/1/def/competent-authority` (scope: `25.1`, `25.2`, `25.3`, `25.4`); `113/5` (scope: `113`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…A competent authority that makes a prohibition order against a person m…” / “…and where the competent authority does so, it shall specify in the order a reasonab…” / “…Where the competent authority that makes a prohibition order or that would have…” / “…the competent authority shall order that the thing be returned to the own…”

## M3-F129 — “computer data” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/109/1/b`.

2 occurrences at `109/1/b`, `109/1/b`. The Code defines “computer data” at `83.223/11/def/computer-data` (scope: `83.223`); `102.1/4` (scope: `102.1`); `164.1/10` (scope: `164.1`); `342.1/2/def/computer-data` (scope: `342.1`); `487.011/def/computer-data` (scope: `487.011`, `487.012`, `487.013`, `487.0131`, `487.014`, `487.0141`, `487.015`, `487.016`, `487.017`, `487.018`, `487.019`, `487.0191`, `487.0192`, `487.01921`, `487.0193`, `487.0194`, `487.0195`, `487.0196`, `487.0197`, `487.0198`, `487.0199`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…aking automatic firearm), 102.1(1) (possession of computer data), 102.1(2) (distribution of computer data), 103(1…” / “…sion of computer data), 102.1(2) (distribution of computer data), 103(1) (importing or exporting knowing it is un…”

## M3-F130 — “court” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/83.05/7`.

46 occurrences at `83.05/7`, `83.18/4`, `83.27/2`, `83.3/13`, `109/1/continued`, `110/1/continued`, `110/1/continued`, `110/1/continued`, `110/3`, `110/3`, `110/3`, `110/3`, `110.1/4`, `110.2/4`, `110.3/3`, `111/6`, `117.0101/4`, `117.0102/4`, `117.0103/3`, `117.13/2`, `118/def/judicial-proceeding/a`, `118/def/judicial-proceeding/c`, `120/a`, `127/1`, `130.1`, `136/1`, `145/2/a`, `145/2/b`, `145/2/b`, `145/2/b`, `145/2/c`, `145/3`, `145/4/b`, `145/5/a`, `145/8`, `145/9`, `145/9/a`, `145/9/a`, `145/9/a`, `145/9/a`, `145/9/a`, `145/9/b`, `145/9/c`, `145/9/d`, `145/10`, `149/1`. The Code defines “court” at `83.222/8/def/court` (scope: `83.222`); `83.223/11/def/court` (scope: `83.223`); `164/8/def/court` (scope: `164`); `164.1/10` (scope: `164.1`); `320/8/def/court` (scope: `320`); `492.21/def/court` (scope: Part XV.1); `601/10` (scope: `601`); `672.1/1/def/court` (scope: Part XX.1); `715.3/1/def/court` (scope: Part XXII.1); `716/def/court` (scope: Part XXIII); `752/def/court` (scope: Part XXIV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…n the Canada Gazette notice of a final order of a court that the applicant no longer be a listed entity.…” / “…ributes to any activity of a terrorist group, the court may consider, among other factors, whether the ac…” / “…oes not apply unless the prosecutor satisfies the court that the offender, before making a plea, was noti…” / “…The judge, or any other judge of the same court, may, on application of the peace officer, the At…” / …

## M3-F131 — “device” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/77/f`.

14 occurrences at `77/f`, `82.2/a`, `82.2/b`, `82.2/c`, `84/1/def/cartridge-magazine`, `84/1/def/cross-bow`, `84/1/def/prohibited-device/c`, `84/1/def/prohibited-weapon/a`, `84/1/def/replica-firearm`, `84/1/def/replica-firearm`, `84/3/b`, `84/3/c`, `94/3`, `94/4`. The Code defines “device” at `52.2/3` (scope: `52.2`); `82.2` (scope: `82.3`, `82.4`, `82.5`); `327/4` (scope: `327`); `342.2/4` (scope: `342.2`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. One occurrence lies in the defining provision itself, outside the scope that provision states for its own definition. Contexts: “…using a weapon, substance or device, destroys or causes serious damage to the facilit…” / “…a nuclear explosive device;…” / “…a device that disperses radioactive material;…” / “…a device that emits ionizing radiation and that is capable…” / …

## M3-F132 — “entity” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/56.1/2/c`.

1 occurrence at `56.1/2/c`. The Code defines “entity” at `83.01/1/def/entity` (scope: Part II.1); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…he person to whom the document relates, or of the entity that issued the identity document; or…”

## M3-F133 — “escape” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/144/b`.

9 occurrences at `144/b`, `145/1`, `146/a`, `146/b`, `147/a`, `147/b`, `147/c`, `148/a`, `148/b`. The Code defines “escape” at `149/2` (scope: `149`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…with intent to escape forcibly breaks out of, or makes any breach in, a…” / “…Every person who escapes from lawful custody or who is, before the expirat…” / “…permits a person whom he has in lawful custody to escape, by failing to perform a legal duty,…” / “… a prison anything, with intent to facilitate the escape of a person imprisoned therein, or…” / …

## M3-F134 — “evidence” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/47/3`.

26 occurrences at `47/3`, `47/3`, `47/3`, `55`, `55`, `83.039/2/f`, `83.039/2/f`, `83.039/2/f`, `83.039/2/g`, `83.05/6.1`, `83.05/6.1`, `83.13/1.1`, `83.14/2`, `83.3/8/a`, `108/4`, `108/4`, `111/3`, `117.011/3`, `117.02/1/continued`, `117.05/3`, `117.05/3`, `117.12/1`, `117.12/2`, `117.12/2`, `117.13/1`, `117.13/3`. The Code defines “evidence” at `118/def/evidence` (scope: Part IV); `136/2` (scope: `118/def/evidence`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ll be convicted of high treason or treason on the evidence of only one witness, unless the evidence of that …” / “…n on the evidence of only one witness, unless the evidence of that witness is corroborated in a material par…” / “…tness is corroborated in a material particular by evidence that implicates the accused.…” / “…any provision in section 47 or sections 50 to 53, evidence of an overt act is not admissible unless that ove…” / …

## M3-F135 — “export” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/82.3`.

1 occurrence at `82.3`. The Code defines “export” at `84/1/def/export` (scope: Part III); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…nt, makes a device or possesses, uses, transfers, exports, imports, alters or disposes of nuclear material,…”

## M3-F136 — “flight” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/85/1/c`.

2 occurrences at `85/1/c`, `85/2/c`. The Code defines “flight” at `7/8` (scope: `7`, `2/def/peace-officer`, `27.1`, `76`, `77`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…during flight after committing or attempting to commit an indic…” / “…during flight after committing or attempting to commit an indic…”

## M3-F137 — “government” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/46/2/a`.

12 occurrences at `46/2/a`, `52.1/2/g`, `56.1/3`, `56.1/3`, `60/b/i`, `60/c`, `82.4`, `83.01/1/def/terrorist-activity/b/i/B`, `83.01/1/def/terrorist-activity/b/i/B`, `83.02/b`, `83.06/1`, `117.07/2/g`. The Code defines “government” at `118/def/government` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…e or violence for the purpose of overthrowing the government of Canada or a province;…” / “…government operations infrastructure;…” / “…e issued by a department or agency of the federal government or of a provincial or foreign government.…” / “… federal government or of a provincial or foreign government.…” / …

## M3-F138 — “import” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/82.3`.

1 occurrence at `82.3`. The Code defines “import” at `84/1/def/import` (scope: Part III); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… a device or possesses, uses, transfers, exports, imports, alters or disposes of nuclear material, radioact…”

## M3-F139 — “judge” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/83.06/1`.

104 occurrences at `83.06/1`, `83.06/1`, `83.06/1/a`, `83.06/1/b`, `83.13/1`, `83.13/1`, `83.13/2`, `83.13/2`, `83.13/2/a`, `83.13/3`, `83.13/5`, `83.13/6`, `83.13/6`, `83.13/7/a`, `83.13/7/b`, `83.13/8`, `83.13/8.1`, `83.13/8.1/a`, `83.13/8.1/b`, `83.13/10`, `83.14/1`, `83.14/4`, `83.14/5`, `83.14/5`, `83.14/6`, `83.14/6`, `83.14/7`, `83.14/8`, `83.14/8`, `83.14/9`, `83.3/3`, `83.3/7/a`, `83.3/7/b/i`, `83.3/7/b/ii`, `83.3/7.1`, `83.3/7.1/a`, `83.3/7.2`, `83.3/7.2/a`, `83.3/8`, `83.3/8/a`, `83.3/8/a`, `83.3/8.1`, `83.3/8.1`, `83.3/9`, `83.3/10`, `83.3/10`, `83.3/11`, `83.3/11.1`, `83.3/11.1`, `83.3/11.1`, `83.3/11.2`, `83.3/11.2`, `83.3/11.2`, `83.3/11.2`, `83.3/11.2`, `83.3/12`, `83.3/12`, `83.3/13`, `83.3/13`, `83.31/3/b/ii`, `83.33/2`, `110.1/2`, `110.1/3`, `110.1/5`, `110.2/1`, `110.2/1`, `110.2/4`, `110.2/4`, `110.3/1`, `110.3/1`, `110.3/1`, `110.3/3`, `110.3/3`, `110.4/1`, `110.4/1`, `110.4/1`, `110.4/5`, `117.0101/2`, `117.0101/3`, `117.0101/3`, `117.0101/6`, `117.0101/9`, `117.0101/9`, `117.0102/1`, `117.0102/1`, `117.0102/4`, `117.0102/4`, `117.0103/1`, `117.0103/1`, `117.0103/1`, `117.0103/3`, `117.0103/3`, `117.0104/1`, `117.0104/1`, `117.0104/1`, `117.0104/5`, `118/def/judicial-proceeding/c`, `136/1`, `145/2/b`, `145/2/b`, `145/2/c`, `145/9`, `145/9/a`, `145/9/a`. The Code defines “judge” at `83.039/4` (scope: `83.039`); `83.05/11` (scope: `83.05`); `83.222/8/def/judge` (scope: `83.222`); `83.223/11/def/judge` (scope: `83.223`); `164/8/def/judge` (scope: `164`); `164.1/10` (scope: `164.1`); `320/8/def/judge` (scope: `320`); `462.3/1/def/judge` (scope: Part XII.2); `487.011/def/judge` (scope: `487.011`, `487.012`, `487.013`, `487.0131`, `487.014`, `487.0141`, `487.015`, `487.016`, `487.017`, `487.018`, `487.019`, `487.0191`, `487.0192`, `487.01921`, `487.0193`, `487.0194`, `487.0195`, `487.0196`, `487.0197`, `487.0198`, `487.0199`); `488.1/1/def/judge` (scope: `488.1`); `490.2/5` (scope: `490.2`, `490.5`, `490.8`); `492.1/8/def/judge` (scope: `492.1`); `492.2/6/def/judge` (scope: `492.2`); `493/def/judge` (scope: Part XVI); `552/def/judge` (scope: Part XIX); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…rganization of states and that is provided to the judge by the Minister of Public Safety and Emergency Pr…” / “…g the Minister and shall not be considered by the judge in making the determination under paragraph 83.05…” / “…the judge determines that the information is not relevant;…” / “…the judge determines that the information is relevant but s…” / …

## M3-F140 — “office” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/56.1/2/a`.

1 occurrence at `56.1/2/a`. The Code defines “office” at `118/def/office` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…loyment or in the exercise of the duties of their office;…”

## M3-F141 — “official” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/82.7`.

3 occurrences at `82.7`, `83.01/1/def/terrorist-activity/continued`, `117.13/1`. The Code defines “official” at `118/def/official` (scope: Part IV); `269.1/2/def/official` (scope: `269.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…litary forces of a state in the exercise of their official duties, to the extent that those activities are g…” / “…litary forces of a state in the exercise of their official duties, to the extent that those activities are g…” / “…(2) of that Act without proof of the signature or official character of the person appearing to have signed …”

## M3-F142 — “packaged” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/121.1/1`.

1 occurrence at `121.1/1`. The Code defines “packaged” at `121.1/1` (scope: not parsed); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. One occurrence lies in the defining provision itself, outside the scope that provision states for its own definition. Contexts: “… tobacco product, or raw leaf tobacco that is not packaged, unless it is stamped. The terms tobacco product,…”

## M3-F143 — “place” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/52/4`.

64 occurrences at `52/4`, `52.1/4`, `57/4/a`, `67/continued`, `67/continued`, `68/b`, `68/c`, `68/c`, `70/2`, `76/b`, `76/b`, `77/d`, `78.1/2/d`, `81/1/b/iii`, `81/1/c`, `82.7`, `83.01/1/def/terrorist-activity/continued`, `83.05/1`, `83.13/1`, `83.13/1/a`, `83.13/11`, `93/1`, `93/1/a`, `93/1/b`, `93/1/b`, `93/1/c`, `95/1`, `95/1/a`, `110.1/5`, `110.1/5`, `110.2/4`, `110.2/4`, `110.3/3`, `110.3/3`, `110.4/2/b`, `117.0101/6`, `117.0101/6`, `117.0102/4`, `117.0102/4`, `117.0103/3`, `117.0103/3`, `117.0104/2/b`, `117.02/1/continued`, `117.02/1/continued`, `117.04/1`, `117.04/1`, `119/1/a`, `119/1/b`, `120/a`, `120/b`, `121/1/b`, `121/1/b`, `125/c`, `131/1.1`, `144/b`, `145/3`, `145/4/b`, `145/8`, `145/9`, `145/9/b`, `145/9/c`, `145/9/d`, `148/a`, `148/b`. The Code defines “place” at `98/2` (scope: `98`); `197/1/def/place` (scope: Part VII); `244.2/2` (scope: `244.2/1/a`); `286.1/5` (scope: `286.1`); `348/3` (scope: `348`, `351`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ends at or near or approaches a dwelling-house or place for the purpose only of obtaining or communicatin…” / “…attend at or near or approach a dwelling-house or place for the purpose only of obtaining or communicatin…” / “…the place where a passport was forged is not material; and…” / “…who receives notice that, at any place within the jurisdiction of the person, twelve or …” / …

## M3-F144 — “prescribed” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/47/4`.

5 occurrences at `47/4`, `52.1/2/i`, `83.038/1/j`, `83.3/5`, `83.3/8/a`. The Code defines “prescribed” at `84/1/def/prescribed` (scope: Part III); `672.1/1/def/prescribed` (scope: Part XX.1); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…Part XXIII, the sentence of imprisonment for life prescribed by subsection (1) is a minimum punishment.…” / “…any other infrastructure prescribed by regulations.…” / “…any other entity prescribed by regulation.…” / “…)(a)(i), the peace officer shall, within the time prescribed by paragraph (6)(a) or (b),…” / …

## M3-F145 — “raw leaf tobacco” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/121.1/1`.

2 occurrences at `121.1/1`, `121.1/3`. The Code defines “raw leaf tobacco” at `121.1/1` (scope: not parsed); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. One occurrence lies in the defining provision itself, outside the scope that provision states for its own definition. Contexts: “…ion for the purpose of sale a tobacco product, or raw leaf tobacco that is not packaged, unless it is stamped. The t…” / “…by reason only that they have in their possession raw leaf tobacco described in paragraph 31(a), (b) or (c) of the E…”

## M3-F146 — “report” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/83.0392/1`.

28 occurrences at `83.0392/1`, `83.0392/1.1`, `83.0392/1.2`, `83.0392/1.2`, `83.0392/2`, `83.0392/3`, `83.0392/3`, `83.11/2`, `83.11/2/b`, `83.11/3`, `83.11/4/a`, `83.31/2`, `83.31/3`, `83.31/3.1`, `83.31/4`, `83.32/1.2`, `84/1/def/prohibited-device/c`, `105/1/a`, `105/1/b`, `106/1/continued`, `110.1/7`, `110.2/4`, `117.0101/8`, `117.0102/4`, `117.04/3`, `117.07/1/f`, `117.071/d`, `117.08/f`. The Code defines “report” at `107/3` (scope: `107`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…s after the first day of January of every year, a report on the operation of sections 83.031 to 83.0391 fo…” / “…The report under subsection (1) must set out the number of a…” / “…If the report under subsection (1) contains any redactions, the…” / “…ublic Safety Minister must forward the unredacted report to the National Security and Intelligence Committ…” / …

## M3-F147 — “ship” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/75/a`.

5 occurrences at `75/a`, `75/b`, `75/c`, `84/1/def/transfer`, `86/1`. The Code defines “ship” at `78.1/5/def/ship` (scope: `78.1`); `477/1` (scope: `477.1`, `477.2`, `477.3`, `477.4`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…steals a Canadian ship,…” / “… of the cargo, supplies or fittings in a Canadian ship,…” / “…es or attempts to do a mutinous act on a Canadian ship, or…” / “…ovide, barter, give, lend, rent, send, transport, ship, distribute or deliver. (cession)…” / …

## M3-F148 — “stamped” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/121.1/1`.

1 occurrence at `121.1/1`. The Code defines “stamped” at `121.1/1` (scope: not parsed); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. One occurrence lies in the defining provision itself, outside the scope that provision states for its own definition. Contexts: “…w leaf tobacco that is not packaged, unless it is stamped. The terms tobacco product, raw leaf tobacco, pac…”

## M3-F149 — “statement” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/57/2`.

7 occurrences at `57/2`, `83.06/1/b`, `83.3/12`, `110/3`, `111/6`, `117.05/5`, `117.12/1`. The Code defines “statement” at `107/3` (scope: `107`); `118/def/evidence` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… to any such passport, makes a written or an oral statement that he knows is false or misleading…” / “…rmation is relevant but should be summarized in a statement to be provided to the applicant; or…” / “…gnizance, the judge shall include in the record a statement of the reasons for not adding it.…” / “…bsection, the court shall include in the record a statement of the court’s reasons for not doing so.…” / …

## M3-F150 — “tobacco product” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/121.1/1`.

1 occurrence at `121.1/1`. The Code defines “tobacco product” at `121.1/1` (scope: not parsed); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. One occurrence lies in the defining provision itself, outside the scope that provision states for its own definition. Contexts: “…ave in their possession for the purpose of sale a tobacco product, or raw leaf tobacco that is not packaged, unless…”

## M3-F151 — “transfer” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/56.1/1`.

2 occurrences at `56.1/1`, `82.3`. The Code defines “transfer” at `84/1/def/transfer` (scope: Part III); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ut lawful excuse, procures to be made, possesses, transfers, sells or offers for sale an identity document th…” / “…e environment, makes a device or possesses, uses, transfers, exports, imports, alters or disposes of nuclear …”

## M3-F152 — “witness” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/47/3`.

3 occurrences at `47/3`, `47/3`, `83.3/7/b/i/B`. The Code defines “witness” at `118/def/witness` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…gh treason or treason on the evidence of only one witness, unless the evidence of that witness is corrobora…” / “… of only one witness, unless the evidence of that witness is corroborated in a material particular by evide…” / “…protection or safety of the public, including any witness, having regard to all the circumstances including…”

## M3-F153 — Terms the Code defines only for other Parts, used in tranche 2

**Kind:** used-but-undefined (catalogue).
**Provision:** `CriminalCode/part/II`.

56 surface forms occur in tranche 2 text (1298 occurrences) that the Code defines only in provisions whose stated scope does not reach tranche 2. In tranche 2 they bear their ordinary meaning; the list is a catalogue of shared vocabulary, not a claim of error. Occurrence sites are in `data/m3/definitions.json`.

| Surface | tranche 2 occurrences | Defined at (division) |
|---|---|---|
| Chief Justice | 4 | `188/4` (VI) |
| Minister | 58 | `672.68/1` (XX.1), `696.7/def/minister` (XXI.2) |
| Ministers | 4 | `672.68/1` (XX.1), `696.7/def/minister` (XXI.2) |
| Proceedings | 1 | `785/def/proceedings` (XXVII) |
| accused | 35 | `493/def/accused` (XVI), `672.1/1/def/accused` (XX.1), `716/def/accused` (XXIII) |
| agent | 3 | `426/4` (X) |
| agents | 1 | `426/4` (X) |
| aircraft | 22 | `214/def/aircraft` (VIII) |
| analyst | 5 | `320.11/def/analyst` (VIII.1), `729/2` (XXIII) |
| appeal court | 3 | `812/1` (XXVII), `829/1` (XXVII), `829/2` (XXVII) |
| applicant | 33 | `696.7/def/applicant` (XXI.2) |
| assessment | 1 | `672.1/1/def/assessment` (XX.1) |
| association | 11 | `204/11` (VII) |
| associations | 1 | `204/11` (VII) |
| change | 5 | `732.1/1/def/change` (XXIII), `742/def/change` (XXIII) |
| child | 4 | `172/3` (V), `214/def/child` (VIII) |
| communicating | 3 | `319/7/def/communicating` (VIII) |
| companies | 7 | `400/2` (X) |
| consent | 20 | `153.1/2` (V), `273.1/1` (VIII) |
| consents | 1 | `153.1/2` (V), `273.1/1` (VIII) |
| conveyance | 6 | `320.11/def/conveyance` (VIII.1) |
| custodian | 4 | `488.1/1/def/custodian` (XV) |
| disposition | 2 | `672.1/1/def/disposition` (XX.1) |
| document | 13 | `321/def/document` (IX), `487.011/def/document` (XV), `488.01/1/def/document` (XV), `488.1/1/def/document` (XV) |
| documents | 15 | `321/def/document` (IX), `487.011/def/document` (XV), `488.01/1/def/document` (XV), `488.1/1/def/document` (XV) |
| duties | 22 | `219/2` (VIII) |
| duty | 13 | `219/2` (VIII) |
| fine | 1 | `716/def/fine` (XXIII) |
| function | 1 | `342.1/2/def/function` (IX) |
| goods | 3 | `379` (X) |
| information | 66 | `785/def/information` (XXVII) |
| interest | 9 | `347.1/1/def/interest` (IX), `347/2/def/interest` (IX) |
| interests | 15 | `347.1/1/def/interest` (IX), `347/2/def/interest` (IX) |
| military forces of a state | 2 | `431.2/1/def/military-forces-of-a-state` (XI) |
| offence | 410 | `183/def/offence` (VI), `715.3/1/def/offence` (XXII.1) |
| offences | 15 | `183/def/offence` (VI), `715.3/1/def/offence` (XXII.1) |
| officer | 5 | `488.01/1/def/officer` (XV), `488.1/1/def/officer` (XV) |
| operates | 1 | `214/def/operate` (VIII), `320.11/def/operate` (VIII.1) |
| order | 315 | `462.371/1` (XII.2), `785/def/order` (XXVII) |
| orders | 1 | `462.371/1` (XII.2), `785/def/order` (XXVII) |
| party | 6 | `672.1/1/def/party` (XX.1) |
| photograph | 1 | `491.2/8` (XV) |
| police officer | 1 | `183/def/police-officer` (VI), `462.48/17` (XII.2) |
| principal | 4 | `426/4` (X) |
| proceedings | 36 | `785/def/proceedings` (XXVII) |
| record | 6 | `278.1/def/record` (VIII) |
| sell | 4 | `183/def/sell` (VI) |
| sells | 2 | `183/def/sell` (VI) |
| sentence | 16 | `673/def/sentence` (XXI), `785/def/sentence` (XXVII) |
| sentences | 2 | `673/def/sentence` (XXI), `785/def/sentence` (XXVII) |
| summary conviction court | 3 | `785/def/summary-conviction-court` (XXVII) |
| trial | 5 | `785/def/trial` (XXVII) |
| unreasonable delay | 1 | `492.21/def/unreasonable-delay` (XV.1) |
| vehicle | 4 | `269.01/2/def/vehicle` (VIII) |
| vessel | 3 | `214/def/vessel` (VIII), `320.11/def/vessel` (VIII.1) |
| warrant | 63 | `493/def/warrant` (XVI) |

## M3-F154 — Homonym definitions: “counsel” (noun, s. 2) and “counsel” (verb, s. 22(3))

**Kind:** ambiguous use (reported, not decided).
**Provision:** `CriminalCode/22/3`.

Both definitions at `2/def/counsel` and `22/3` apply to the whole Act. The verb forms (counsels, counselled, counselling) belong to s. 22(3) alone, but the bare form “counsel” is both, so 2 uses resolve to two term nodes of different meaning: `83.06/1` “…gency Preparedness shall be returned to counsel representing the Minister and shall not…”; `83.25/1` “…ed by the Attorney General of Canada or counsel acting on his or her behalf in any terr…”. Grammar suggests the noun in each, but choosing is interpretation and is left to the reader.

## M3-F155 — Conditional definition: s. 2.1 “authorization”, “licence”, “registration certificate”

**Kind:** conditional definition (condition not evaluated).
**Provision:** `CriminalCode/2.1`.

Section 2.1 gives these words the meaning in subsection 84(1) only “when used in relation to those words and expressions” (the firearm terms). 43 tranche 2 uses are governed only by this conditional definition: `56.1/3` “…ocial Insurance Number card, a driver’s licence, a health insurance card, a birth certi…”; `83.03/3` “…section under and in accordance with an authorization granted under section 83.032.…”; `83.032/2.1` “…information in writing about whether an authorization is required to carry out an activity or…”; `83.032/4` “…A person is eligible to be granted an authorization if they are in Canada or are a Canadian…”; `83.032/9` “…he Public Safety Minister may grant the authorization under subsection (1) if they are satisf…”; `83.032/9/b/iii` “…conditions, that may be included in the authorization, and…”; `83.032/10` “… must assess the impact of granting the authorization on the financing of terrorism, and in d…”; `83.032/12` “…The Public Safety Minister may make the authorization subject to any terms and conditions tha…”; `83.032/13` “…An authorization applies not only to the person to whom …”; `83.032/13` “…ecified activity in accordance with the authorization.…”; `83.032/14` “…An authorization is valid for the period of not more tha…”; `83.032/14` “…han five years that is specified in the authorization.…”; `83.032/15/c` “…le in international law to granting the authorization.…”; `83.032/16` “…ry Instruments Act does not apply to an authorization.…”; `83.034` “…ime during the period of validity of an authorization granted under section 83.032 or renewed…”; `83.034` “…0) in respect of any person to whom the authorization applies. For the purpose of those revie…”; `83.034` “…may request that the person to whom the authorization is granted provide any additional infor…”; `83.034` “…but the request must relate only to the authorization or its renewal.…”; `83.035/1` “…The Public Safety Minister may renew an authorization granted under section 83.032 for succes…”; `83.035/1` “…t out in the regulations and before the authorization expires.…”; `83.035/2` “…plication for renewal is made after the authorization expires, the Public Safety Minister may…”; `83.035/2` “…he Public Safety Minister may renew the authorization if, in that Minister’s opinion, there a…”; `83.036/1` “…The Public Safety Minister may amend an authorization granted under section 83.032 or renewed…”; `83.036/2` “…y Minister is not permitted to amend an authorization if the amendment would be so significan…”; `83.036/2` “…s to change the essential nature of the authorization, including if the amendment would repla…”; `83.036/2` “…bsection 83.032(1) and specified in the authorization or add another such purpose.…”; `83.036/3` “…The person to whom the authorization is granted must provide to the Public S…”; `83.037` “…ster may, at any time after granting an authorization under section 83.032, suspend or revoke…”; `83.037/a` “…a person to whom the authorization applies fails to comply with the author…”; `83.037/a` “…zation applies fails to comply with the authorization, including any terms and conditions inc…”; `83.037/b` “…the person to whom the authorization is granted fails, without reasonable ex…”; `83.0391/a` “…respecting applications for authorization referred to in subsection 83.032(1);…”; `83.0391/b` “…vocation or restriction of the scope of authorizations by the Public Safety Minister for the p…”; `83.0391/c` “…ting reporting by the person to whom an authorization is granted under section 83.032 for the…”; `83.0391/c` “…purpose of ensuring compliance with the authorization and with any terms and conditions inclu…”; `83.0392/1.1` “… set out the number of applications for authorizations made, approved or refused in the previo…”; `83.09/2` “… designated by him or her, may make the authorization subject to any terms and conditions tha…”; `83.09/4` “…If a person has obtained an authorization under subsection (1), any other person …”; `83.09/4` “…ctivities or transactions, to which the authorization relates is not subject to sections 83.0…”; `83.09/4` “…83.11 if the terms or conditions of the authorization that are imposed under subsection (2), …”; `83.3/11/b` “…the authorizations, licences and registration certificates…”; `83.3/11/b` “…the authorizations, licences and registration certificates that are …”; `83.3/11/b` “…the authorizations, licences and registration certificates that are held by the person shall be su…”. The kernel records the conditional link and does not evaluate the condition.

## M3-F156 — Definitions whose own text uses the defined term

**Kind:** self-use (catalogue).
**Provision:** `CriminalCode/2`.

28 uses lie inside a definition of the term that governs them, e.g. “day … of the same day”. The mechanical resolution is circular there; the word in the definiens bears its ordinary sense, which is interpretation.

| Definition text | Surface | Context |
|---|---|---|
| `78.1/5/def/ship` | ship | …abed, other than a warship, a ship being used as a naval auxilia… |
| `78.1/5/def/ship` | ship | …stoms or police purposes or a ship that has been withdrawn from … |
| `83.01/1/def/canadian` | Canadian | …Canadian means a Canadian citizen, a permanent resident… |
| `83.039/4` | judge | …ice of the Federal Court or a judge of that Court designated by t… |
| `83.05/11` | judge | …ice of the Federal Court or a judge of that Court designated by t… |
| `84/1/def/antique-firearm/b` | antique firearm | …m that is prescribed to be an antique firearm; (arme à feu historique)… |
| `84/1/def/authorization` | authorization | …authorization means an authorization issued under the Firearms Act… |
| `84/1/def/commissioner-of-firearms` | Commissioner of Firearms | …ssioner of Firearms means the Commissioner of Firearms appointed under section 81.1 … |
| `84/1/def/export` | export | …export means export from Canada and, for greater … |
| `84/1/def/import` | import | …import means import into Canada and, for greater … |
| `84/1/def/licence` | licence | …licence means a licence issued under the Firearms Act… |
| `84/1/def/prescribed` | prescribed | …prescribed means prescribed by the regulations; (Version … |
| `84/1/def/prohibited-ammunition` | prohibited ammunition | …ind, that is prescribed to be prohibited ammunition; (munitions prohibées)… |
| `84/1/def/prohibited-device/a` | prohibited device | …n, that is prescribed to be a prohibited device,… |
| `84/1/def/prohibited-device/d` | prohibited device | …ne that is prescribed to be a prohibited device, or… |
| `84/1/def/prohibited-firearm/d` | prohibited firearm | …rm that is prescribed to be a prohibited firearm, or… |
| `84/1/def/prohibited-weapon/b` | prohibited weapon | …m, that is prescribed to be a prohibited weapon; (arme prohibée)… |
| `84/1/def/registrar` | Registrar | …Registrar means the Registrar of Firearms appointed under s… |
| `84/1/def/registration-certificate` | registration certificate | …istration certificate means a registration certificate issued under the Firearms Act… |
| `84/1/def/restricted-firearm/d` | restricted firearm | …nd that is prescribed to be a restricted firearm; (arme à feu à autorisation r… |
| `84/1/def/restricted-weapon` | restricted weapon | …m, that is prescribed to be a restricted weapon; (arme à autorisation restrei… |
| `110.1/10` | provincial court judge | …rovincial court judge means a provincial court judge having jurisdiction in the te… |
| `113/5` | competent authority | …competent authority means the competent authority that made or has jurisdiction… |
| `117.07/2/g` | public officer | …ity who is prescribed to be a public officer;… |
| `117.07/2/j` | public officer | …ies and is prescribed to be a public officer.… |
| `118/def/government/b` | government | …the government of a province, or… |
| `118/def/office/a` | office | …an office or appointment under the gove… |
| `118/def/witness` | witness | …r not he is competent to be a witness, and includes a child of tend… |

## M3-F157 — Definitions naming a different number of terms in the two versions

**Kind:** bilingual definition asymmetry (catalogue).
**Provision:** `CriminalCode/2`.

At these tranche-2 definition sites the versions name different numbers of terms (the French often gives two equivalents for one English term). Term nodes are kept per language; pairing is by site.

| Site | English terms | French terms |
|---|---|---|
| `107/3` | report, statement | déclaration |
| `117.07/2` | public officer | — |
| `118/def/evidence` | evidence, statement | témoignage, déposition, déclaration |
| `118/def/office` | office | charge, emploi |
| `121.1/1` | tobacco product, raw leaf tobacco, packaged, stamped | — |
| `136/2` | evidence | — |
| `58/2` | — | certificat de citoyenneté, certificat de naturalisation |
| `84/1/def/prescribed` | prescribed | — |

## M3-F158 — Tranche-2 definition sites with a term node in one language only

**Kind:** bilingual definition asymmetry.
**Provision:** `CriminalCode/84/1/def/prescribed`.

At these tranche-2 definition sites only one language has a term node. Where the other version has the unit but the definition index does not recognize its lead-in, nothing is inferred: the asymmetry is recorded, and term nodes stay per language.

| Site | Language | Terms | The other version |
|---|---|---|---|
| `84/1/def/prescribed` | English | “prescribed” | the consolidation has no French unit at this path; the text is marked “(Version anglaise seulement)” |
| `117.07/2` | English | “public officer” | the French unit exists, but the definition index records no terms for it (“Pour l’application du présent article, sont des fonctionnaires publics :”) |
| `121.1/1` | English | “tobacco product”, “raw leaf tobacco”, “packaged”, “stamped” | the French unit exists, but the definition index records no terms for it (“Il est interdit de vendre, d’offrir en vente, de transporter, de livrer, de distribuer ou d’avoir en sa posses…”) |
| `136/2` | English | “evidence” | the French unit exists, but the definition index records no terms for it (“Nonobstant la définition de témoignage ou déposition à l’article 118, les témoignages non substantiels ne sont…”) |
| `58/2` | French | “certificat de citoyenneté”, “certificat de naturalisation” | the English unit exists, but the definition index records no terms for it (“In this section, certificate of citizenship and certificate of naturalization, respectively, mean a certificat…”) |

<!-- end of generated M3 tranche-2 findings -->

<!-- M3 tranche-3 findings: generated by tools/m3_faults.py; do not edit by hand -->

## M3 tranche-3 findings (Criminal Code)

M3 tranche 3 adds **76 findings** (M3-F159–M3-F234), generated from `data/m3/tranche3/`: the nodes, citations and definition graph of Parts V, VI and VII over the joined catalogue. They are catalogue observations about the pinned consolidation and its encoding, not conclusions about the validity or meaning of any provision.

## M3-F159 — Section 161: citations of subsections of a section repealed in its entirety

**Kind:** unresolved citation (the consolidation prints no unit for the designator).
**Provision:** `CriminalCode/161/1.1/d`.

EN “subsection 212(1) (procuring), 212(2) (living on the avails of prostitution of person under 18 years), 212(2.1) (aggravated offence in relation to living on the avails of prostitution of person under 18 years) or 212(4)”; FR “paragraphes 212(1) (proxénétisme), 212(2) (vivre des produits de la prostitution d’une personne âgée de moins de dix-huit ans), 212(2.1) (infraction grave — vivre des produits de la prostitution d’une personne âgée de moins de dix-huit ans) ou 212(4)”. Each cites 212(1), 212(2), 212(2.1), 212(4), but the consolidation prints section 212 only as its repeal marker (“[Abrogé, 2014, ch. 25, art. 13]”), with no unit text, in both languages. The cited subsections have no census row, so no target is guessed: each designator is recorded as unresolved with that reason and is never given a Code witness (the citing provision refers to the Act as it read before the provision came into force).

## M3-F160 — Citations of repealed text from `164/6/continued`

**Kind:** reference to repealed text.
**Provision:** `CriminalCode/164/6/continued`.

EN “sections 673 to 696”; FR “articles 673 à 696”. The census records each target below as repealed in the pinned consolidation, while the citing provision is in force and still lists it. Internal edges are kept with the target status recorded (`internal_repealed_targets_exact`); forward edges are kept as typed forward references with the target status recorded, not dropped.

| Target | Status | Division | Built by tranche | Edge |
|---|---|---|---|---|
| `681` | repealed | XXI | 9 | forward |
| `690` | repealed | XXI | 9 | forward |

## M3-F161 — Citations of repealed text from `169`

**Kind:** reference to repealed text.
**Provision:** `CriminalCode/169`.

EN “section 163, 165, 167 or 168”; FR “article 163, 165, 167 ou 168”. The census records each target below as repealed in the pinned consolidation, while the citing provision is in force and still lists it. Internal edges are kept with the target status recorded (`internal_repealed_targets_exact`); forward edges are kept as typed forward references with the target status recorded, not dropped.

| Target | Status | Division | Built by tranche | Edge |
|---|---|---|---|---|
| `165` | repealed | V | 3 | internal |

## M3-F162 — Section 164.1: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/164.1`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `164.1/5` (subsection): “subsection (5)”, “subsections (5) to (7)” | `164.1/3`, `164.1/9` | `164.1/3`, `164.1/6`, `164.1/9` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F163 — Section 164.3: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/164.3`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `164.2/1` (subsection): “subsection 164.2(1)” | `164.3/1` | — |
| `164.3/5` (subsection): “paragraphe (5)” | — | `164.3/6` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F164 — Section 172.1: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/172.1`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `172.1/1` (subsection): “subsection (1)” | `172.1/2` | `172.1/2`, `172.1/4` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F165 — Section 183: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/183`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `286.1` (section): “article 286.1” | — | `183/def/offence/a/lii.1` |
| `286.2` (section): “article 286.2” | — | `183/def/offence/a/lii.2` |
| `286.3` (section): “article 286.3” | — | `183/def/offence/a/lii.3` |
| `286.4` (section): “article 286.4” | — | `183/def/offence/a/lii.4` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F166 — Section 184: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/184`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `184.4` (section): “section 184.4” | `184/2/b` ×2 | `184/2/b` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F167 — Section 184.1: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/184.1`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `184.1/1` (subsection): “subsection (1)” | `184.1/2`, `184.1/3` ×2 | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F168 — Section 184.2: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/184.2`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `184.2/3/a` (paragraph): “paragraph (a)” | `184.2/3/c` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F169 — Section 184.3: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/184.3`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `184.3/3` (subsection): “paragraphe (3)” | — | `184.3/4` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F170 — Section 184.5: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/184.5`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `184.5/1` (subsection): “subsection (1)” | `184.5/2` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F171 — Section 187: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/187`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `187/4` (subsection): “subsection (4)” | `187/5` | — |
| `187/5` (subsection): “subsection (5)” | `187/7` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F172 — Section 191: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/191`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `191/1` (subsection): “Subsection (1)”, “subsection (1)” | `191/2`, `191/2/a`, `191/3` | `191/2`, `191/2/a`, `191/2/b`, `191/2/c`, `191/2/d`, `191/3` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F173 — Section 196: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/196`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `185/3` (subsection): “subsection 185(3)”, “subsections (3) and 185(3)” | `196/1`, `196/2`, `196/5` | `196/1`, `196/5` |
| `196/3` (subsection): “subsection (3)”, “subsections (3) and 185(3)” | `196/1`, `196/2`, `196/5` | `196/1`, `196/5` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F174 — Section 199: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/199`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `201` (section): “section 201, 202, 203, 206 or 207” | `199/1` ×2, `199/6` | `199/1`, `199/6` |
| `202` (section): “section 201, 202, 203, 206 or 207” | `199/1` ×2, `199/6` | `199/1`, `199/6` |
| `203` (section): “section 201, 202, 203, 206 or 207” | `199/1` ×2, `199/6` | `199/1`, `199/6` |
| `206` (section): “section 201, 202, 203, 206 or 207” | `199/1` ×2, `199/6` | `199/1`, `199/6` |
| `207` (section): “section 201, 202, 203, 206 or 207” | `199/1` ×2, `199/6` | `199/1`, `199/6` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F175 — Unit structure differs between the versions at `161/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/161/1`.

French only (continued text): `161/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F176 — Unit structure differs between the versions at `161/2`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/161/2`.

English only (paragraphs): `161/2/a`, `161/2/b`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F177 — Unit structure differs between the versions at `164.2/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/164.2/1`.

French only (continued text): `164.2/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F178 — Unit structure differs between the versions at `164/8`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/164/8`.

English only (definitions): `164/8/def/advertisement-for-conversion-therapy`, `164/8/def/advertisement-of-sexual-services`, `164/8/def/intimate-image`, `164/8/def/voyeuristic-recording`; French only (definitions): `164/8/def/fr-enregistrement-voyeuriste`, `164/8/def/fr-image-intime`, `164/8/def/fr-publicite-de-services-sexuels`, `164/8/def/fr-publicite-de-therapie-de-conversion`. Subsection 164(8) prints five repealed definitions in both versions. “Crime comic” pairs by key: both versions print the same repeal citation (2018, c. 29, s. 12). The other four (repealed 2026, c. 19, s. 18) are printed in both versions too, but the French definitions name no English equivalent and the four French ones share one repeal citation with the four English ones, so the source offers no one-to-one pairing: the French nodes keep `fr-` keys. The eight nodes are therefore reported as one-language units above, and are kept as marked repealed nodes.

## M3-F179 — Unit structure differs between the versions at `174/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/174/1`.

English only (continued text): `174/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F180 — Unit structure differs between the versions at `175/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/175/1`.

English only (continued text): `175/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F181 — Unit structure differs between the versions at `196/5`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/196/5`.

English only (continued text): `196/5/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F182 — Unit structure differs between the versions at `201/2`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/201/2`.

English only (continued text): `201/2/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F183 — Unit structure differs between the versions at `204/10`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/204/10`.

French only (continued text): `204/10/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F184 — Unit structure differs between the versions at `207.1/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/207.1/1`.

English only (clauses): `207.1/1/d/ii/A`, `207.1/1/d/ii/B`; French only (subparagraphs): `207.1/1/d/A`, `207.1/1/d/B`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F185 — tranche 3 definitions used nowhere in tranche 3

**Kind:** defined-but-unused (catalogue).
**Provision:** `CriminalCode/2`.

8 tranche-3 English term nodes govern no use in tranche 3 text. Most serve other Parts (their Act-wide scope reaches them); the last columns count occurrences of their surface forms in the whole Code and within the stated scope.

| Term | Definition | Status | Code occurrences | In scope |
|---|---|---|---|---|
| advertisement for conversion therapy | `164/8/def/advertisement-for-conversion-therapy` | repealed | 0 | 0 |
| advertisement of sexual services | `164/8/def/advertisement-of-sexual-services` | repealed | 0 | 0 |
| crime comic | `164/8/def/crime-comic` | repealed | 0 | 0 |
| intimate image | `164/8/def/intimate-image` | repealed | 10 | 1 |
| voyeuristic recording | `164/8/def/voyeuristic-recording` | repealed | 0 | 0 |
| common bawdy-house | `197/1/def/common-bawdy-house` | repealed | 0 | 0 |
| disorderly house | `197/1/def/disorderly-house` | inForce | 0 | 0 |
| prostitute | `197/1/def/prostitute` | repealed | 0 | 0 |

## M3-F186 — “disorderly house” is defined but used nowhere in the Code

**Kind:** defined-but-unused (whole Code).
**Provision:** `CriminalCode/197/1/def/disorderly-house`.

The in-force definition at `197/1/def/disorderly-house` (scope: Part VII) defines a term whose surface forms occur nowhere else in the English text of the pinned Code. The definition is kept as a node; nothing is inferred about its purpose.

## M3-F187 — “Canadian” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/193/2/f`.

5 occurrences at `193/2/f`, `207.1/1/c`, `207.1/1/d/ii/B`, `207.1/1/d/ii/B`, `207.1/1/d/ii/B`. The Code defines “Canadian” at `83.01/1/def/canadian` (scope: Part II.1); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ere the disclosure is made to the Director of the Canadian Security Intelligence Service or to an employee o…” / “…e is not operated within five nautical miles of a Canadian port at which the ship calls or is scheduled to c…” / “…is not scheduled to disembark any passengers at a Canadian port who have embarked at another Canadian port, …” / “…s at a Canadian port who have embarked at another Canadian port, without calling on at least one non-Canadia…” / …

## M3-F188 — “association” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/185/1.1/b`.

5 occurrences at `185/1.1/b`, `186/1.1/b`, `186.1/b`, `196/5/b`, `196.1/5/b`. The Code defines “association” at `204/11` (scope: `204`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ted for the benefit of, at the direction of or in association with a criminal organization;…” / “…ted for the benefit of, at the direction of or in association with a criminal organization;…” / “…ted for the benefit of, at the direction of or in association with a criminal organization;…” / “…ted for the benefit of, at the direction of or in association with a criminal organization, or…” / …

## M3-F189 — “bestiality” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/161/1.1/c`.

2 occurrences at `161/1.1/c`, `183/def/offence/a/xxvii.01`. The Code defines “bestiality” at `160/7` (scope: `160`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… intercourse with step-daughter), 155 (buggery or bestiality), 157 (gross indecency), 166 (parent or guardian …” / “…subsection 160(3.1) (representation of bestiality),…”

## M3-F190 — “child” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/150.1/2.2/a`.

6 occurrences at `150.1/2.2/a`, `155/1`, `183/def/offence/a/xxix.3`, `183/def/offence/a/xxix.4`, `183/def/offence/a/xxix.5`, `183/def/offence/a/xlvi.1`. The Code defines “child” at `172/3` (scope: `172`); `214/def/child` (scope: Part VIII); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…year and they have had or are expecting to have a child as a result of the relationship; and…” / “…erson is by blood relationship his or her parent, child, brother, sister, grandparent or grandchild, as t…” / “…1 (making sexually explicit material available to child),…” / “…section 172.1 (luring a child),…” / …

## M3-F191 — “child sexual abuse and exploitation material” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/xxix`.

1 occurrence at `183/def/offence/a/xxix`. The Code defines “child sexual abuse and exploitation material” at `163.1/1` (scope: `163.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 163.1 (child sexual abuse and exploitation material),…”

## M3-F192 — “computer data” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/xvi.1`.

1 occurrence at `183/def/offence/a/xvi.1`. The Code defines “computer data” at `83.223/11/def/computer-data` (scope: `83.223`); `102.1/4` (scope: `102.1`); `164.1/10` (scope: `164.1`); `342.1/2/def/computer-data` (scope: `342.1`); `487.011/def/computer-data` (scope: `487.011`, `487.012`, `487.013`, `487.0131`, `487.014`, `487.0141`, `487.015`, `487.016`, `487.017`, `487.018`, `487.019`, `487.0191`, `487.0192`, `487.01921`, `487.0193`, `487.0194`, `487.0195`, `487.0196`, `487.0197`, `487.0198`, `487.0199`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 102.1 (possession of computer data),…”

## M3-F193 — “computer system” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/lviii`.

5 occurrences at `183/def/offence/a/lviii`, `184/2/e`, `184/2/e/i`, `184/2/e/ii`, `184/3/a`. The Code defines “computer system” at `83.223/11/def/computer-system` (scope: `83.223`); `102.1/4` (scope: `102.1`); `164.1/10` (scope: `164.1`); `342.1/2/def/computer-system` (scope: `342.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ossession of device to obtain unauthorized use of computer system or to commit mischief),…” / “…ng from, directed to or transmitting through that computer system, if the interception is reasonably necessary for…” / “…managing the quality of service of the computer system as it relates to performance factors such as the …” / “…protecting the computer system against any act that would be an offence under su…” / …

## M3-F194 — “consent” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/153.1/1`.

22 occurrences at `153.1/1`, `153.1/2.1`, `153.1/2.2`, `153.1/4`, `153.1/5/a/iii`, `162.1/1`, `162.1/1`, `162.1/1.1`, `162.1/1.1`, `164/7`, `172/4`, `174/3`, `183.1`, `183.1`, `184/2/a`, `189/6`, `193/1`, `193/1`, `193.1/1/b`, `193.1/1/c`, `197/1/def/keeper/e`, `207/1/f`. The Code defines “consent” at `153.1/2` (scope: `153.1/3`); `273.1/1` (scope: `273.1/2`, `265/3`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… or incites that person to, without that person’s consent,…” / “…Consent must be present at the time the sexual activity i…” / “…The question of whether no consent is obtained under subsection (3) or (4) or 265(3)…” / “…nstrued as limiting the circumstances in which no consent is obtained.…” / …

## M3-F195 — “court” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/155/3`.

36 occurrences at `155/3`, `160/4`, `160/4/a`, `161/1`, `161/1`, `161/1/c`, `161/1/d`, `161/2`, `161/3`, `161/3`, `161/3`, `161/3`, `161/3`, `162.2/1`, `162.2/1`, `162.2/1`, `162.2/2`, `162.2/3`, `162.2/3`, `162.2/3`, `162.2/3`, `162.2/3`, `163.1/4.3`, `164.2/1`, `164.2/2`, `164.2/4`, `168/2/b`, `168/2/c/i`, `172/4`, `187/1`, `187/1.5`, `190`, `194/1`, `194/3`, `196/1`, `199/3`. The Code defines “court” at `83.222/8/def/court` (scope: `83.222`); `83.223/11/def/court` (scope: `83.223`); `164/8/def/court` (scope: `164`); `164.1/10` (scope: `164.1`); `320/8/def/court` (scope: `320`); `492.21/def/court` (scope: Part XV.1); `601/10` (scope: `601`); `672.1/1/def/court` (scope: Part XX.1); `715.3/1/def/court` (scope: Part XXII.1); `716/def/court` (scope: Part XXIII); `752/def/court` (scope: Part XXIV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…No accused shall be determined by a court to be guilty of an offence under this section if …” / “…The court may, in addition to any other sentence that it ma…” / “… premises as an animal during any period that the court considers appropriate but, in the case of a secon…” / “…of a person who is under the age of 18 years, the court that sentences the offender or directs that the a…” / …

## M3-F196 — “data” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/lvi.1`.

2 occurrences at `183/def/offence/a/lvi.1`, `184/2/e/i`. The Code defines “data” at `83.223/11/def/data` (scope: `83.223`); `342.1/2/def/data` (scope: `342.1`); `487.011/def/data` (scope: `487.011`, `487.012`, `487.013`, `487.0131`, `487.014`, `487.0141`, `487.015`, `487.016`, `487.017`, `487.018`, `487.019`, `487.0191`, `487.0192`, `487.01921`, `487.0193`, `487.0194`, `487.0195`, `487.0196`, `487.0197`, `487.0198`, `487.0199`); `488.01/1/def/data` (scope: `488.01`, `488.02`); `492.1/8/def/data` (scope: `492.1`); `492.2/6/def/data` (scope: `492.2`); `841/def/data` (scope: `841`, `842`, `843`, `844`, `845`, `846`, `847`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ction 342.01 (instruments for copying credit card data or forging or falsifying credit cards),…” / “… the integrity and availability of the system and data, or…”

## M3-F197 — “device” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/electro-magnetic-acoustic-mechanical-or-other-device`.

24 occurrences at `183/def/electro-magnetic-acoustic-mechanical-or-other-device`, `183/def/offence/a/iii.02`, `183/def/offence/a/xii.01`, `183/def/offence/a/xii.02`, `183/def/offence/a/xxxi`, `183/def/offence/a/liv`, `183/def/offence/a/lviii`, `186/5.1`, `191/2/a`, `191/2/b`, `191/2/b.1`, `191/2/c`, `191/2/d`, `191/3`, `193.1/1/b`, `202/1/b`, `202/1/b`, `206/1/b`, `206/1/c`, `206/4`, `207/4`, `207/4/c`, `207/4/c`, `207.1/4/def/lottery-scheme`. The Code defines “device” at `52.2/3` (scope: `52.2`); `82.2` (scope: `82.3`, `82.4`, `82.5`); `327/4` (scope: `327`); `342.2/4` (scope: `342.2`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…c, acoustic, mechanical or other device means any device or apparatus that is used or is capable of being …” / “…section 52.2 (sabotage — device),…” / “…tc., of nuclear material, radioactive material or device),…” / “…tion of nuclear material, radioactive material or device),…” / …

## M3-F198 — “escape” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/xxvii`.

1 occurrence at `183/def/offence/a/xxvii`. The Code defines “escape” at `149/2` (scope: `149`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…subsection 145(1) (escape, etc.),…”

## M3-F199 — “essential infrastructure” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/iii.01`.

1 occurrence at `183/def/offence/a/iii.01`. The Code defines “essential infrastructure” at `52.1/2` (scope: `52.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 52.1 (sabotage — essential infrastructure),…”

## M3-F200 — “evidence” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/153.1/5/c`.

38 occurrences at `153.1/5/c`, `153.1/6`, `153.1/6`, `153.1/6`, `160/3.3/a`, `162/7/a`, `162.1/4/a`, `163/4`, `171.1/3`, `171.1/3`, `172.1/3`, `172.1/3`, `172.2/3`, `172.2/3`, `175/2`, `175/2`, `175/2`, `184.1/2`, `185/3`, `187/1.4/a`, `188/5`, `189/5`, `189/5/a`, `189/6`, `190`, `193/2/a`, `193/2/a`, `193/3`, `195/2/m`, `195/2/n`, `195/2.1/h`, `195/2.1/i`, `199/1`, `199/2`, `199/4/a`, `199/4/b`, `199/6`, `199/7`. The Code defines “evidence” at `118/def/evidence` (scope: Part IV); `136/2` (scope: `118/def/evidence`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…there is no evidence that the complainant’s voluntary agreement to the…” / “…e, a judge, if satisfied that there is sufficient evidence and that, if believed by the jury, the evidence w…” / “…t evidence and that, if believed by the jury, the evidence would constitute a defence, shall instruct the ju…” / “…, shall instruct the jury, when reviewing all the evidence relating to the determination of the honesty of t…” / …

## M3-F201 — “export” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/163.1/3`.

3 occurrences at `163.1/3`, `183/def/offence/h/i`, `183/def/offence/h/i`. The Code defines “export” at `84/1/def/export` (scope: Part III); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ailable, distributes, sells, advertises, imports, exports or possesses for the purpose of transmission, mak…” / “…section 13 (export or attempt to export),…” / “…section 13 (export or attempt to export),…”

## M3-F202 — “fair or exhibition” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/207/1/c/i`.

2 occurrences at `207/1/c/i`, `207/1/c/i`. The Code defines “fair or exhibition” at `206/3.1` (scope: `206`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…designated that fair or exhibition as a fair or exhibition where a lottery scheme ma…” / “…designated that fair or exhibition as a fair or exhibition where a lottery scheme may be conducted and manag…”

## M3-F203 — “fixed platform” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/ix`.

1 occurrence at `183/def/offence/a/ix`. The Code defines “fixed platform” at `78.1/5/def/fixed-platform` (scope: `78.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ion 78.1 (offences against maritime navigation or fixed platforms),…”

## M3-F204 — “government” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/xxi`.

5 occurrences at `183/def/offence/a/xxi`, `207/1/a`, `207/1/a`, `207/1/e`, `207/1/e`. The Code defines “government” at `118/def/government` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 121 (fraud on government),…” / “…for the government of a province, either alone or in conjunction wit…” / “…province, either alone or in conjunction with the government of another province, to conduct and manage a lott…” / “…for the government of a province to agree with the government of ano…” / …

## M3-F205 — “guardian” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/xxix.1`.

1 occurrence at `183/def/offence/a/xxix.1`. The Code defines “guardian” at `150/def/guardian` (scope: Part V); `214/def/guardian` (scope: Part VIII); `280/2` (scope: `280`, `281`, `282`, `283`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 170 (parent or guardian procuring sexual activity),…”

## M3-F206 — “identity document” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/iii.1`.

1 occurrence at `183/def/offence/a/iii.1`. The Code defines “identity document” at `56.1/3` (scope: `56.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 56.1 (identity documents),…”

## M3-F207 — “import” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/163.1/3`.

5 occurrences at `163.1/3`, `183/def/offence/h/ii`, `183/def/offence/h/ii`, `202/1/b`, `202/1/g`. The Code defines “import” at `84/1/def/import` (scope: Part III); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… makes available, distributes, sells, advertises, imports, exports or possesses for the purpose of transmis…” / “…section 14 (import or attempt to import),…” / “…section 14 (import or attempt to import),…” / “…imports, makes, buys, sells, rents, leases, hires or keep…” / …

## M3-F208 — “intimate image” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/xxvii.2`.

2 occurrences at `183/def/offence/a/xxvii.2`, `183/def/offence/a/xxvii.3`. The Code defines “intimate image” at `162.1/2` (scope: `162.1`); `164/8/def/intimate-image` (scope: `164`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…subsection 162.1(1) (intimate image — publication, etc.),…” / “…subsection 162.1(1.1) (intimate image — threat to publish, etc.),…”

## M3-F209 — “judge” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/153/1.2`.

72 occurrences at `153/1.2`, `153.1/6`, `164.3/1`, `164.3/2`, `164.3/4`, `164.3/4`, `184.2/2`, `184.2/3`, `184.2/4/d`, `184.2/5`, `184.2/5`, `184.3/2`, `184.3/6`, `184.3/7`, `184.3/8`, `184.3/8/a`, `184.3/8/b`, `184.3/8/c`, `184.3/8/c`, `184.3/8/d`, `185/1`, `185/1/f`, `185/3`, `185/3`, `185/4`, `185/4`, `185/4`, `186/1`, `186/1.1`, `186/2`, `186/3`, `186/4/d`, `186/5.2`, `186/5.2`, `186/5.2/a`, `186/6`, `186/6/c`, `186/6/continued`, `186/7`, `186/8`, `186/8`, `187/1`, `187/1`, `187/1.1`, `187/1.1`, `187/1.3`, `187/1.4`, `187/1.5`, `187/1.5`, `187/4`, `187/7`, `187/7`, `187/7`, `188/1`, `188/2`, `188/5`, `188/6`, `188/6`, `190`, `196/2`, `196/3`, `196/3/continued`, `196/4/b`, `196/5`, `196/5/continued`, `196.1/2`, `196.1/3`, `196.1/3`, `196.1/4/b`, `196.1/5`, `196.1/5`, `199/3`. The Code defines “judge” at `83.039/4` (scope: `83.039`); `83.05/11` (scope: `83.05`); `83.222/8/def/judge` (scope: `83.222`); `83.223/11/def/judge` (scope: `83.223`); `164/8/def/judge` (scope: `164`); `164.1/10` (scope: `164.1`); `320/8/def/judge` (scope: `320`); `462.3/1/def/judge` (scope: Part XII.2); `487.011/def/judge` (scope: `487.011`, `487.012`, `487.013`, `487.0131`, `487.014`, `487.0141`, `487.015`, `487.016`, `487.017`, `487.018`, `487.019`, `487.0191`, `487.0192`, `487.01921`, `487.0193`, `487.0194`, `487.0195`, `487.0196`, `487.0197`, `487.0198`, `487.0199`); `488.1/1/def/judge` (scope: `488.1`); `490.2/5` (scope: `490.2`, `490.5`, `490.8`); `492.1/8/def/judge` (scope: `492.1`); `492.2/6/def/judge` (scope: `492.2`); `493/def/judge` (scope: Part XVI); `552/def/judge` (scope: Part XIX); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…A judge may infer that a person is in a relationship with…” / “…nduct that is the subject-matter of the charge, a judge, if satisfied that there is sufficient evidence a…” / “… in the thing forfeited may apply in writing to a judge for an order under subsection (4).…” / “…The judge shall fix a day — not less than thirty days after…” / …

## M3-F210 — “judicial proceeding” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/168/2/a`.

1 occurrence at `168/2/a`. The Code defines “judicial proceeding” at `118/def/judicial-proceeding` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…blishes any matter for use in connection with any judicial proceedings or communicates it to persons who are concerned i…”

## M3-F211 — “offence” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/150.1/1`.

181 occurrences at `150.1/1`, `150.1/1`, `150.1/2`, `150.1/2.1`, `150.1/3`, `150.1/4`, `150.1/5`, `151/a`, `151/b`, `152/1`, `152/2`, `152/2/a`, `152/2/b`, `153/1`, `153/1.1`, `153/1.1/a`, `153/1.1/b`, `153.1/1`, `153.1/1.1`, `153.1/1.1/a`, `153.1/1.1/b`, `155/2`, `155/3`, `156`, `160/1`, `160/1`, `160/2`, `160/2`, `160/3/a`, `160/3/b`, `160/3.1`, `160/3.2`, `160/3.4`, `160/3.4/a`, `160/3.4/b`, `160/4/a`, `160/4/b`, `160/5`, `161/1`, `161/1`, `161/1.1`, `161/1.1/a`, `161/1.1/b`, `161/1.1/c`, `161/1.1/d`, `161/1.1/d`, `161/2/b`, `161/4/a`, `161/4/b`, `162/1`, `162/4`, `162/4`, `162/5`, `162/5/a`, `162/5/b`, `162/6`, `162/6`, `162.1/1/a`, `162.1/1/b`, `162.1/1.1/a`, `162.1/1.1/b`, `162.1/2/a/iii`, `162.1/3`, `162.2/1`, `162.2/1`, `162.2/4/a`, `162.2/4/b`, `163/1`, `163/2`, `163/3`, `163/3`, `163.1/1/b`, `163.1/1/c`, `163.1/1/d`, `163.1/2`, `163.1/3`, `163.1/4/a`, `163.1/4/b`, `163.1/4.1/a`, `163.1/4.1/b`, `163.1/4.21/a`, `163.1/4.21/b`, `163.1/4.3`, `163.1/4.3`, `163.1/6`, `163.1/6`, `163.1/7`, `164/8/def/illicit-material/c`, `164.1/5.1`, `164.2/1`, `164.2/1/a`, `164.2/1/b/i`, `164.3/4/a`, `164.3/4/b`, `167/1`, `167/2`, `168/1`, `169`, `169/a`, `169/b`, `169.1/1`, `169.1/1`, `169.1/1`, `169.1/1`, `169.1/1`, `169.1/4`, `169.1/4/a`, `169.1/4/b`, `170`, `171`, `171.1/1`, `171.1/1/a`, `171.1/1/b`, `171.1/1/c`, `171.1/2`, `171.1/2/a`, `171.1/2/b`, `172/1/a`, `172/1/b`, `172.1/1`, `172.1/1/a`, `172.1/1/a`, `172.1/1/b`, `172.1/1/c`, `172.1/2`, `172.1/2/a`, `172.1/2/b`, `172.2/1`, `172.2/1`, `172.2/2`, `172.2/2/a`, `172.2/2/b`, `173/1/a`, `173/1/b`, `173/2/a`, `173/2/b`, `174/1/continued`, `175/1/continued`, `176/1`, `176/1`, `176/2`, `176/3`, `177`, `180/1`, `180/1`, `182`, `182`, `199/1`, `199/1`, `199/2`, `199/6`, `201/1/a`, `201/1/b`, `201/2/continued`, `202/1`, `202/1/c`, `202/1/j`, `202/2`, `202/2`, `202/2/a`, `202/2/b`, `202/2/c`, `203/continued`, `203/d`, `203/e`, `203/f`, `204/10/a`, `204/10/b`, `206/1`, `206/1`, `206/4`, `207/3/a/i`, `207/3/a/ii`, `207/3/b`, `207.1/3/a/i`, `207.1/3/a/ii`, `207.1/3/b`, `209/a`, `209/b`, `213/1`, `213/1.1`. The Code defines “offence” at `183/def/offence` (scope: Part VI); `715.3/1/def/offence` (scope: Part XXII.1); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… (2) to (2.2), when an accused is charged with an offence under section 151 or 152 or subsection 153(1), 16…” / “…on 153(1), 160(3) or 173(2) or is charged with an offence under section 271, 272 or 273 in respect of a com…” / “…When an accused is charged with an offence under section 151 or 152, subsection 173(2) or se…” / “…If an accused is charged with an offence under section 151 or 152, subsection 173(2) or se…” / …

## M3-F212 — “office” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/186/2`.

1 occurrence at `186/2`. The Code defines “office” at `118/def/office` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…given to intercept a private communication at the office or residence of a solicitor, or at any other plac…”

## M3-F213 — “official” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/e`.

1 occurrence at `183/def/offence/e`. The Code defines “official” at `118/def/official` (scope: Part IV); `269.1/2/def/official` (scope: `269.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 3 (bribing a foreign public official) of the Corruption of Foreign Public Officials Ac…”

## M3-F214 — “place” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/150/def/public-place`.

25 occurrences at `150/def/public-place`, `150/def/theatre`, `153.1/2.1`, `161/1/a.1`, `162/1/a`, `164/4`, `172/1`, `173/1`, `173/2`, `175/1/c`, `184.2/4/c`, `184.2/4/c`, `185/1/e`, `186/2`, `186/3`, `186/4/c`, `186/4/c`, `187/1`, `187/1`, `187/1.1`, `188.1`, `188.1`, `189/5/b`, `195/2/j`, `195/2/j`. The Code defines “place” at `98/2` (scope: `98`); `197/1/def/place` (scope: Part VII); `244.2/2` (scope: `244.2/1/a`); `286.1/5` (scope: `286.1`); `348/3` (scope: `348`, `351`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…public place includes any place to which the public have access as of right or by…” / “…theatre includes any place that is open to the public where entertainments a…” / “…at the time the sexual activity in question takes place.…” / “…d in the order ordinarily resides or of any other place specified in the order;…” / …

## M3-F215 — “prescribed” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/161/1`.

11 occurrences at `161/1`, `161/1`, `161/3`, `161/3`, `162.2/1`, `162.2/1`, `162.2/3`, `162.2/3`, `196/1`, `204/6`, `204/8/b`. The Code defines “prescribed” at `84/1/def/prescribed` (scope: Part III); `672.1/1/def/prescribed` (scope: Part XX.1); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… is convicted, or is discharged on the conditions prescribed in a probation order under section 730, of an off…” / “…e imposed for that offence or any other condition prescribed in the order of discharge, shall consider making …” / “…g the parties, that court may vary the conditions prescribed in the order if, in the opinion of the court, the…” / “…f changed circumstances after the conditions were prescribed.…” / …

## M3-F216 — “report” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/168/2/b`.

10 occurrences at `168/2/b`, `168/2/c/i`, `168/2/c/i`, `195/1`, `195/2`, `195/2.1`, `195/3`, `195/4`, `195/5`, `195/5/continued`. The Code defines “report” at `107/3` (scope: `107`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…prints or publishes a notice or report under the direction of a court; or…” / “…in a volume or part of a genuine series of law reports that does not form part of any other publication …” / “…t of any other publication and consists solely of reports of proceedings in courts of law, or…” / “…as possible after the end of each year, prepare a report relating to…” / …

## M3-F217 — “sell” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/160/3.1`.

11 occurrences at `160/3.1`, `162/4`, `162.1/1`, `162.1/1.1`, `163/2/a`, `163.1/3`, `163.1/4.21`, `171.1/1`, `202/1/b`, `202/1/d`, `206/1/b`. The Code defines “sell” at `183/def/sell` (scope: Part VI); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… who knowingly publishes, distributes, transmits, sells, makes available or advertises any visual represe…” / “…ints, copies, publishes, distributes, circulates, sells, advertises or makes available the recording, or …” / “… who knowingly publishes, distributes, transmits, sells, makes available or advertises an intimate image …” / “…ingly threatens to publish, distribute, transmit, sell, make available or advertise an intimate image of…” / …

## M3-F218 — “sexually explicit material” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/xxix.3`.

1 occurrence at `183/def/offence/a/xxix.3`. The Code defines “sexually explicit material” at `171.1/5` (scope: `171.1/1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 171.1 (making sexually explicit material available to child),…”

## M3-F219 — “ship” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/206/1/c`.

8 occurrences at `206/1/c`, `207/1/h`, `207.1/1/a`, `207.1/1/b`, `207.1/1/c`, `207.1/1/d`, `207.1/4/def/international-cruise-ship`, `207.1/4/def/international-cruise-ship`. The Code defines “ship” at `78.1/5/def/ship` (scope: `78.1`); `477/1` (scope: `477.1`, `477.2`, `477.3`, `477.4`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…knowingly sends, transmits, mails, ships, delivers or allows to be sent, transmitted, mail…” / “… to use such a thing, or to send, transmit, mail, ship, deliver or allow to be sent, transmitted, mailed…” / “…cipating in the lottery scheme are located on the ship;…” / “…selling or pool system of betting located off the ship;…” / …

## M3-F220 — “slot machine” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/207/4.01`.

2 occurrences at `207/4.01`, `207/4.01`. The Code defines “slot machine” at `207/4.01` (scope: `207/4/c`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. One occurrence lies in the defining provision itself, outside the scope that provision states for its own definition. Contexts: “…4(c), slot machine means any automatic machine or slot machine, other than any automatic machine or slot machine…” / “…slot machine, other than any automatic machine or slot machine that dispenses as prizes only one or more free ga…”

## M3-F221 — “statement” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/f/i`.

4 occurrences at `183/def/offence/f/i`, `184.3/4`, `189/5/a`, `189/5/b`. The Code defines “statement” at `107/3` (scope: `107`); `118/def/evidence` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 153 (false statements), or…” / “…n that does not produce a writing shall include a statement of the circumstances that make it impracticable t…” / “… will be adduced in the form of a recording, or a statement setting out full particulars of the private commu…” / “…a statement respecting the time, place and date of the privat…”

## M3-F222 — “superior court” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/194/3`.

1 occurrence at `194/3`. The Code defines “superior court” at `84/1/def/superior-court` (scope: Part III); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… by filing the order, enter as a judgment, in the superior court of the province in which the trial was held, the …”

## M3-F223 — “theatre” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/204/2`.

4 occurrences at `204/2`, `204/2`, `204/8/e`, `204/8/e`. The Code defines “theatre” at `150/def/theatre` (scope: Part V); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… in accordance with the regulations, in a betting theatre referred to in paragraph (8)(e), or by any means …” / “…ace-course of an association or to such a betting theatre, are deemed to be made on the race-course of the …” / “… that is conducted by an association in a betting theatre owned or leased by the association in a province …” / “…ued a licence to that association for the betting theatre.…”

## M3-F224 — “three-card monte” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/207/4/a`.

2 occurrences at `207/4/a`, `207.1/4/def/lottery-scheme/a`. The Code defines “three-card monte” at `206/2` (scope: `206`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…three-card monte, punch board or coin table;…” / “…three-card monte, punch board or coin table; or…”

## M3-F225 — “tobacco product” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/g/ii`.

1 occurrence at `183/def/offence/g/ii`. The Code defines “tobacco product” at `121.1/1` (scope: not parsed); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 216 (unlawful possession of tobacco product),…”

## M3-F226 — “transfer” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/h/iv`.

1 occurrence at `183/def/offence/h/iv`. The Code defines “transfer” at `84/1/def/transfer` (scope: Part III); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 16 (no transfer of permits),…”

## M3-F227 — “visual recording” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/160/3.1`.

4 occurrences at `160/3.1`, `162.1/2/a`, `162.1/2/b`, `164/8/def/illicit-material/a`. The Code defines “visual recording” at `162/2` (scope: `162`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…mistaken for a photographic, film, video or other visual recording of a person committing bestiality.…” / “…a visual recording of a person made by any means including a photogr…” / “…, if the depiction is likely to be mistaken for a visual recording of that person.…” / “…mistaken for a photographic, film, video or other visual recording of a person committing bestiality, as defined in …”

## M3-F228 — “young person” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/xxix.01`.

2 occurrences at `183/def/offence/a/xxix.01`, `183/def/offence/b.2/vi`. The Code defines “young person” at `153/2` (scope: `153`); `169.1/5` (scope: `169.1`); `487.04/def/young-person` (scope: `487.04`, `487.05`, `487.051`, `487.052`, `487.053`, `487.054`, `487.055`, `487.0551`, `487.0552`, `487.056`, `487.057`, `487.058`, `487.06`, `487.07`, `487.071`, `487.08`, `487.09`, `487.091`, `487.0911`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 169.1 (recruitment — young person),…” / “…section 14 (use of young person),…”

## M3-F229 — Terms the Code defines only for other Parts, used in tranche 3

**Kind:** used-but-undefined (catalogue).
**Provision:** `CriminalCode/part/V`.

56 surface forms occur in tranche 3 text (468 occurrences) that the Code defines only in provisions whose stated scope does not reach tranche 3. In tranche 3 they bear their ordinary meaning; the list is a catalogue of shared vocabulary, not a claim of error. Occurrence sites are in `data/m3/definitions.json`.

| Surface | tranche 3 occurrences | Defined at (division) |
|---|---|---|
| Minister | 32 | `672.68/1` (XX.1), `696.7/def/minister` (XXI.2) |
| accused | 82 | `493/def/accused` (XVI), `672.1/1/def/accused` (XX.1), `716/def/accused` (XXIII) |
| agent | 6 | `426/4` (X) |
| agents | 4 | `426/4` (X) |
| aircraft | 2 | `214/def/aircraft` (VIII) |
| applicant | 7 | `696.7/def/applicant` (XXI.2) |
| assessment | 1 | `672.1/1/def/assessment` (XX.1) |
| communicating | 1 | `319/7/def/communicating` (VIII) |
| conversion therapy | 2 | `320.101` (VIII) |
| costs | 2 | `809/5` (XXVII) |
| counterfeit money | 3 | `448/def/counterfeit-money` (XII) |
| credit card | 2 | `321/def/credit-card` (IX) |
| credit cards | 1 | `321/def/credit-card` (IX) |
| custodian | 7 | `488.1/1/def/custodian` (XV) |
| document | 16 | `321/def/document` (IX), `487.011/def/document` (XV), `488.01/1/def/document` (XV), `488.1/1/def/document` (XV) |
| documents | 10 | `321/def/document` (IX), `487.011/def/document` (XV), `488.01/1/def/document` (XV), `488.1/1/def/document` (XV) |
| duties | 5 | `219/2` (VIII) |
| duty | 3 | `219/2` (VIII) |
| explosive or other lethal device | 1 | `431.2/1/def/explosive-or-other-lethal-device` (XI) |
| expose | 5 | `214/def/abandon` (VIII) |
| exposes | 3 | `214/def/abandon` (VIII) |
| function | 1 | `342.1/2/def/function` (IX) |
| functions | 2 | `342.1/2/def/function` (IX) |
| genocide | 1 | `318/2` (VIII), `320/8/def/genocide` (VIII) |
| goods | 2 | `379` (X) |
| identity information | 1 | `402.1` (X), `657.4/5` (XX) |
| informant | 1 | `785/def/informant` (XXVII) |
| information | 25 | `785/def/information` (XXVII) |
| interest | 12 | `347.1/1/def/interest` (IX), `347/2/def/interest` (IX) |
| interests | 9 | `347.1/1/def/interest` (IX), `347/2/def/interest` (IX) |
| journalist | 1 | `488.01/1/def/journalist` (XV) |
| newspaper | 1 | `297` (VIII), `478/5` (XIV) |
| officer | 9 | `488.01/1/def/officer` (XV), `488.1/1/def/officer` (XV) |
| officers | 2 | `488.01/1/def/officer` (XV), `488.1/1/def/officer` (XV) |
| operate | 1 | `214/def/operate` (VIII), `320.11/def/operate` (VIII.1) |
| order | 81 | `462.371/1` (XII.2), `785/def/order` (XXVII) |
| orders | 1 | `462.371/1` (XII.2), `785/def/order` (XXVII) |
| parties | 5 | `672.1/1/def/party` (XX.1) |
| party | 9 | `672.1/1/def/party` (XX.1) |
| proceedings | 34 | `785/def/proceedings` (XXVII) |
| proceeds of crime | 2 | `462.3/1/def/proceeds-of-crime` (XII.2) |
| record | 6 | `278.1/def/record` (VIII) |
| records | 4 | `278.1/def/record` (VIII) |
| sentence | 3 | `673/def/sentence` (XXI), `785/def/sentence` (XXVII) |
| sentences | 2 | `673/def/sentence` (XXI), `785/def/sentence` (XXVII) |
| sexual activity | 20 | `276/4` (VIII) |
| sexual offence | 2 | `487.055/3` (XV) |
| summary conviction court | 1 | `785/def/summary-conviction-court` (XXVII) |
| the court of appeal | 3 | `696.3/1` (XXI.1) |
| third party | 1 | `278.11/2` (VIII) |
| trade secret | 1 | `391/5` (X) |
| traffic | 1 | `342.1/2/def/traffic` (IX), `342/4/def/traffic` (IX), `355.1` (IX) |
| trial | 7 | `785/def/trial` (XXVII) |
| vehicle identification number | 1 | `353.1/2` (IX), `354/3` (IX) |
| vehicles | 1 | `269.01/2/def/vehicle` (VIII) |
| warrant | 20 | `493/def/warrant` (XVI) |

## M3-F230 — Two local definitions of “public place”: subsection 197(1) (Part VII) and subsection 213(2)

**Kind:** ambiguous use (reported, not decided).
**Provision:** `CriminalCode/213/2`.

Subsection 197(1) defines “public place” for the purposes of Part VII, and subsection 213(2) defines it again for the purposes of section 213. Both stated scopes are local, and the resolution rule displaces an Act-wide definition by a local one without ranking two local scopes, so 3 uses in section 213 resolve to two term nodes of different meaning: `213/1` “…ishable on summary conviction who, in a public place or in any place open to public view, fo…”; `213/1.1` “…exual services for consideration — in a public place, or in any place open to public view, t…”; `213/2` “…ied, and any motor vehicle located in a public place or in any place open to public view.…”. The section’s definition is the narrower one, but ranking a section scope above a Part scope would refine the stated rule; that is left to the reader, and the uses are reported, not decided.

## M3-F231 — Conditional definition: s. 2.1 “authorization”, “licence”, “registration certificate”

**Kind:** conditional definition (condition not evaluated).
**Provision:** `CriminalCode/2.1`.

Section 2.1 gives these words the meaning in subsection 84(1) only “when used in relation to those words and expressions” (the firearm terms). 12 tranche 3 uses are governed only by this conditional definition: `191/2/d` “…e or component under the authority of a licence issued by the Minister of Public Safety…”; `191/3` “…A licence issued for the purpose of paragraph (2)…”; `197/2/b` “…f and in accordance with the terms of a licence issued by the Attorney General of the p…”; `204/8/e` “…tuel betting, including the granting of licences therefor, that is conducted by an assoc…”; `204/8/e` “…vernor in Council thereof, has issued a licence to that association for the betting the…”; `207/1/b` “…r religious organization, pursuant to a licence issued by the Lieutenant Governor in Co…”; `207/1/c/ii` “…issued a licence for the conduct and management of a lot…”; `207/1/d` “…for any person, pursuant to a licence issued by the Lieutenant Governor in Co…”; `207/1/f` “…for any person, pursuant to a licence issued by the Lieutenant Governor in Co…”; `207/1/g` “…n accordance with the applicable law or licence, that is required for the conduct, mana…”; `207/2` “…Subject to this Act, a licence issued by or under the authority of the…”; `207/2` “…tion in the lottery scheme to which the licence relates as the Lieutenant Governor in C…”. They are the licences of Part VI (authorizations to intercept private communications) and Part VII (lottery schemes and betting): none relates a word or expression to the firearm terms of subsection 84(1), so the condition appears unmet; the kernel records the conditional link and does not evaluate the condition.

## M3-F232 — Definitions whose own text uses the defined term

**Kind:** self-use (catalogue).
**Provision:** `CriminalCode/2`.

40 uses lie inside a definition of the term that governs them, e.g. “day … of the same day”. The mechanical resolution is circular there; the word in the definiens bears its ordinary sense, which is interpretation.

| Definition text | Surface | Context |
|---|---|---|
| `164/8/def/court/a` | court | …ourt of Quebec, the municipal court of Montreal and the municipal… |
| `164/8/def/court/a` | court | …of Montreal and the municipal court of Quebec,… |
| `164/8/def/judge` | judge | …judge means a judge of a court. (juge)… |
| `183/def/authorization` | authorization | …authorization means an authorization to intercept a private commun… |
| `183/def/offence` | offence | …offence means an offence contrary to, any conspiracy o… |
| `183/def/offence` | offence | …er the fact in relation to an offence contrary to, or any counselli… |
| `183/def/offence` | offence | …counselling in relation to an offence contrary to… |
| `183/def/offence/a/ix` | offences | …section 78.1 (offences against maritime navigation o… |
| `183/def/offence/a/xii.03` | offence | …2.5 (commission of indictable offence to obtain nuclear material, e… |
| `183/def/offence/a/xii.6` | offence | …section 83.2 (commission of offence for terrorist group),… |
| `183/def/offence/a/xii.61` | offence | …201 (leaving Canada to commit offence for terrorist group),… |
| `183/def/offence/a/xii.62` | offence | …202 (leaving Canada to commit offence that is terrorist activity),… |
| `183/def/offence/a/xiii` | offence | …pon obtained by commission of offence),… |
| `183/def/offence/a/lxxii` | offences | …section 424 (threat to commit offences against internationally prote… |
| `183/def/offence/a/lxxxvi` | offence | …section 467.12 (commission of offence for criminal organization), o… |
| `183/def/offence/a/lxxxvii` | offence | …13 (instructing commission of offence for criminal organization),… |
| `183/def/offence/d.1` | offences | …section 42 (offences related to infringement of co… |
| `183/def/offence/g/v` | offences | …f property obtained by excise offences), or… |
| `183/def/offence/g/vi` | offences | …laundering proceeds of excise offences),… |
| `183/def/offence/i/iv` | offences | …section 122 (offences related to documents),… |
| `183/def/offence/i/vi` | offences | …section 129 (offences relating to officers),… |
| `183/def/offence/j` | offence | …any offence under the Foreign Interferenc… |
| `183/def/offence/k` | offences | …section 51.01 (offences related to goods, labels, pac… |
| `183/def/offence/continued` | offence | …and includes any other offence that there are reasonable gro… |
| `183/def/offence/continued` | offence | …nization offence or any other offence that there are reasonable gro… |
| `183/def/offence/continued` | offence | …able grounds to believe is an offence described in paragraph (b) or… |
| `183/def/solicitor` | solicitor | …ther province, a barrister or solicitor. (avocat)… |
| `188/4/a` | Chief Justice | … the Province of Ontario, the Chief Justice of the Ontario Court;… |
| `188/4/b` | Chief Justice | …n the Province of Quebec, the Chief Justice of the Superior Court;… |
| `188/4/c` | Chief Justice | …he Northwest Territories, the Chief Justice of the Supreme Court;… |
| `188/4/d` | Chief Justice | …Saskatchewan and Alberta, the Chief Justice of the Court of Queen’s Bench… |
| `188/4/f` | Chief Justice | …in Nunavut, the Chief Justice of the Nunavut Court of Justi… |
| `197/1/def/bet` | bet | …bet means a bet that is placed on any conting… |
| `197/1/def/bet` | bet | … of the foregoing, includes a bet that is placed on any conting… |
| `197/1/def/game` | game | …game means a game of chance or mixed chance and… |
| `197/1/def/place` | place | …place includes any place, whether or not… |
| `204/11` | association | …section, association means an association incorporated by or pursuant t… |
| `204/11` | association | …ires that the purposes of the association be expressly stated in its co… |
| `206/2` | three-card monte | …ns the game commonly known as three-card monte and includes any other game t… |
| `213/2` | public place | …ny motor vehicle located in a public place or in any place open to publi… |

## M3-F233 — Definitions naming a different number of terms in the two versions

**Kind:** bilingual definition asymmetry (catalogue).
**Provision:** `CriminalCode/2`.

At these tranche-3 definition sites the versions name different numbers of terms (the French often gives two equivalents for one English term), or only one version has a term node at the site (the one-language finding lists those). Term nodes are kept per language; pairing is by site.

| Site | English terms | French terms |
|---|---|---|
| `153.1/2` | consent | — |
| `164/8/def/advertisement-for-conversion-therapy` | advertisement for conversion therapy | — |
| `164/8/def/advertisement-of-sexual-services` | advertisement of sexual services | — |
| `164/8/def/fr-enregistrement-voyeuriste` | — | enregistrement voyeuriste |
| `164/8/def/fr-image-intime` | — | image intime |
| `164/8/def/fr-publicite-de-services-sexuels` | — | publicité de services sexuels |
| `164/8/def/fr-publicite-de-therapie-de-conversion` | — | publicité de thérapie de conversion |
| `164/8/def/intimate-image` | intimate image | — |
| `164/8/def/voyeuristic-recording` | voyeuristic recording | — |
| `197/1/def/place` | place | local, endroit |

## M3-F234 — Tranche-3 definition sites with a term node in one language only

**Kind:** bilingual definition asymmetry.
**Provision:** `CriminalCode/153.1/2`.

At these tranche-3 definition sites only one language has a term node. Where the other version has the unit but the definition index does not recognize its lead-in, nothing is inferred: the asymmetry is recorded, and term nodes stay per language.

| Site | Language | Terms | The other version |
|---|---|---|---|
| `153.1/2` | English | “consent” | the French unit exists, but the definition index records no terms for it (“Sous réserve du paragraphe (3), le consentement consiste, pour l’application du présent article, en l’accord v…”) |
| `164/8/def/advertisement-for-conversion-therapy` | English | “advertisement for conversion therapy” | the consolidation has no French unit at this path; the French version’s repealed definitions under `164/8/def` are keyed `164/8/def/crime-comic`, `164/8/def/fr-enregistrement-voyeuriste`, `164/8/def/fr-image-intime`, `164/8/def/fr-publicite-de-services-sexuels`, `164/8/def/fr-publicite-de-therapie-de-conversion` |
| `164/8/def/advertisement-of-sexual-services` | English | “advertisement of sexual services” | the consolidation has no French unit at this path; the French version’s repealed definitions under `164/8/def` are keyed `164/8/def/crime-comic`, `164/8/def/fr-enregistrement-voyeuriste`, `164/8/def/fr-image-intime`, `164/8/def/fr-publicite-de-services-sexuels`, `164/8/def/fr-publicite-de-therapie-de-conversion` |
| `164/8/def/intimate-image` | English | “intimate image” | the consolidation has no French unit at this path; the French version’s repealed definitions under `164/8/def` are keyed `164/8/def/crime-comic`, `164/8/def/fr-enregistrement-voyeuriste`, `164/8/def/fr-image-intime`, `164/8/def/fr-publicite-de-services-sexuels`, `164/8/def/fr-publicite-de-therapie-de-conversion` |
| `164/8/def/voyeuristic-recording` | English | “voyeuristic recording” | the consolidation has no French unit at this path; the French version’s repealed definitions under `164/8/def` are keyed `164/8/def/crime-comic`, `164/8/def/fr-enregistrement-voyeuriste`, `164/8/def/fr-image-intime`, `164/8/def/fr-publicite-de-services-sexuels`, `164/8/def/fr-publicite-de-therapie-de-conversion` |
| `164/8/def/fr-enregistrement-voyeuriste` | French | “enregistrement voyeuriste” | the consolidation has no English unit at this path; the English version’s repealed definitions under `164/8/def` are keyed `164/8/def/advertisement-for-conversion-therapy`, `164/8/def/advertisement-of-sexual-services`, `164/8/def/crime-comic`, `164/8/def/intimate-image`, `164/8/def/voyeuristic-recording` |
| `164/8/def/fr-image-intime` | French | “image intime” | the consolidation has no English unit at this path; the English version’s repealed definitions under `164/8/def` are keyed `164/8/def/advertisement-for-conversion-therapy`, `164/8/def/advertisement-of-sexual-services`, `164/8/def/crime-comic`, `164/8/def/intimate-image`, `164/8/def/voyeuristic-recording` |
| `164/8/def/fr-publicite-de-services-sexuels` | French | “publicité de services sexuels” | the consolidation has no English unit at this path; the English version’s repealed definitions under `164/8/def` are keyed `164/8/def/advertisement-for-conversion-therapy`, `164/8/def/advertisement-of-sexual-services`, `164/8/def/crime-comic`, `164/8/def/intimate-image`, `164/8/def/voyeuristic-recording` |
| `164/8/def/fr-publicite-de-therapie-de-conversion` | French | “publicité de thérapie de conversion” | the consolidation has no English unit at this path; the English version’s repealed definitions under `164/8/def` are keyed `164/8/def/advertisement-for-conversion-therapy`, `164/8/def/advertisement-of-sexual-services`, `164/8/def/crime-comic`, `164/8/def/intimate-image`, `164/8/def/voyeuristic-recording` |

<!-- end of generated M3 tranche-3 findings -->
