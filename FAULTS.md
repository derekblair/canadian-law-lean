# Fault and qualification catalogue

The original M1 catalogue has **21 numbered findings (F001–F021)**; M2 adds
16 findings, M2b adds 13, M2c adds 5 and M2e adds 7: 62 catalogue findings through M2e.
M3 (Criminal Code) findings are generated from `data/m3/` into the delimited
blocks at the end of this file, one per built tranche, each of which states its
own count. The first of the blocks states the rule for M3 fault IDs and maps the
IDs that moved before it. These counts include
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

<!-- M3 fault IDs: generated by tools/m3_faults.py; do not edit by hand -->

## M3 fault IDs

An M3 fault ID names one finding for good:

- A finding keeps its ID.
- A new finding takes the next ID at the end of the catalogue, whichever tranche it is about. A later finding on an earlier tranche is therefore printed after the last tranche’s block, not inside its own.
- The ID of a withdrawn finding is not used again.

An ID is final once it is on `main`. The IDs are registered in `data/m3/fault-ids.json`; the generator takes them from there and stops if a registered finding is missing.

**IDs that moved before this rule.** Up to the tranche-4 release the IDs followed the order of the findings. The releases of tranches 3 and 4 each added findings inside tranche 2’s block, which moved every ID after them. Read an ID cited in a record of an earlier release with this table:

| Cited in a record of | ID there | ID now |
|---|---|---|
| the tranche-2 release | M3-F142–M3-F143 | M3-F143–M3-F144 |
| the tranche-2 release | M3-F144–M3-F145 | M3-F146–M3-F147 |
| the tranche-2 release | M3-F146 | M3-F149 |
| the tranche-2 release | M3-F147–M3-F150 | M3-F151–M3-F154 |
| the tranche-2 release | M3-F151–M3-F154 | M3-F156–M3-F159 |
| the tranche-3 release | M3-F155–M3-F234 | M3-F156–M3-F235 |

Every other ID names the finding it has named since its release. The register gives the former IDs finding by finding (`formerly`).

The records of the tranche-2 release are `DONE-canadian-law-m3t2.md`, `MILESTONE-26.md` and `REVIEW-criminal-code-tranche2.md`. Those of the tranche-3 release are `DONE-canadian-law-m3t3.md`, `MILESTONE-27.md` and `REVIEW-criminal-code-tranche3.md`, which also give the present ID beside the old one, and the logs `verification/tranche3-*` and `verification/review3-*`, which are left as they were written.

<!-- end of generated M3 fault IDs -->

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
| document | 6 | `241.4/4` (VIII), `321/def/document` (IX), `487.011/def/document` (XV), `488.01/1/def/document` (XV), `488.1/1/def/document` (XV) |
| documents | 1 | `241.4/4` (VIII), `321/def/document` (IX), `487.011/def/document` (XV), `488.01/1/def/document` (XV), `488.1/1/def/document` (XV) |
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
| vessel | 6 | `214/def/vessel` (VIII), `320.11/def/vessel` (VIII.1), `335/2` (IX) |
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

M3 tranche 2 adds **125 findings** (M3-F035–M3-F159), generated from `data/m3/tranche2/`: the nodes, citations and definition graph of Parts II, II.1, III and IV over the joined catalogue. They are catalogue observations about the pinned consolidation and its encoding, not conclusions about the validity or meaning of any provision.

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

5 tranche-2 English term nodes govern no use in tranche 2 text. Of these, 1 applies only within the scope its text states and 4 state no scope; the last columns count occurrences of their surface forms in the whole Code and within the stated scope.

| Term | Definition | Status | Code occurrences | In scope |
|---|---|---|---|---|
| data | `83.223/11/def/data` | repealed | 43 | 0 |
| tobacco product | `121.1/1` | inForce | 2 | 0 |
| raw leaf tobacco | `121.1/1` | inForce | 2 | 0 |
| packaged | `121.1/1` | inForce | 1 | 0 |
| stamped | `121.1/1` | inForce | 1 | 0 |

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

2 occurrences at `109/1/b`, `109/1/b`. The Code defines “computer data” at `83.223/11/def/computer-data` (scope: `83.223`); `102.1/4` (scope: `102.1`); `164.1/10` (scope: `164.1`); `342.1/2/def/computer-data` (scope: `342.1`); `430/8` (scope: `430`); `487.011/def/computer-data` (scope: `487.011`, `487.012`, `487.013`, `487.0131`, `487.014`, `487.0141`, `487.015`, `487.016`, `487.017`, `487.018`, `487.019`, `487.0191`, `487.0192`, `487.01921`, `487.0193`, `487.0194`, `487.0195`, `487.0196`, `487.0197`, `487.0198`, `487.0199`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…aking automatic firearm), 102.1(1) (possession of computer data), 102.1(2) (distribution of computer data), 103(1…” / “…sion of computer data), 102.1(2) (distribution of computer data), 103(1) (importing or exporting knowing it is un…”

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

26 occurrences at `47/3`, `47/3`, `47/3`, `55`, `55`, `83.039/2/f`, `83.039/2/f`, `83.039/2/f`, `83.039/2/g`, `83.05/6.1`, `83.05/6.1`, `83.13/1.1`, `83.14/2`, `83.3/8/a`, `108/4`, `108/4`, `111/3`, `117.011/3`, `117.02/1/continued`, `117.05/3`, `117.05/3`, `117.12/1`, `117.12/2`, `117.12/2`, `117.13/1`, `117.13/3`. The Code defines “evidence” at `118/def/evidence` (scope: Part IV); `136/2` (scope: `136`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ll be convicted of high treason or treason on the evidence of only one witness, unless the evidence of that …” / “…n on the evidence of only one witness, unless the evidence of that witness is corroborated in a material par…” / “…tness is corroborated in a material particular by evidence that implicates the accused.…” / “…any provision in section 47 or sections 50 to 53, evidence of an overt act is not admissible unless that ove…” / …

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

56 surface forms occur in tranche 2 text (1298 occurrences) that the Code defines only in provisions whose stated scope does not reach tranche 2. In tranche 2 they bear their ordinary meaning; the list is a catalogue of shared vocabulary, not a claim of error. Occurrence sites are in `data/m3/tranche2/definitions.json`.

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
| analyst | 5 | `320.11/def/analyst` (VIII.1), `729.1/2` (XXIII), `729/2` (XXIII), `811.1/2` (XXVII) |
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
| document | 13 | `241.4/4` (VIII), `321/def/document` (IX), `487.011/def/document` (XV), `488.01/1/def/document` (XV), `488.1/1/def/document` (XV) |
| documents | 15 | `241.4/4` (VIII), `321/def/document` (IX), `487.011/def/document` (XV), `488.01/1/def/document` (XV), `488.1/1/def/document` (XV) |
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
| vessel | 3 | `214/def/vessel` (VIII), `320.11/def/vessel` (VIII.1), `335/2` (IX) |
| warrant | 63 | `493/def/warrant` (XVI) |

## M3-F154 — Homonym definitions: “counsel” (noun, s. 2) and “counsel” (verb, s. 22(3))

**Kind:** ambiguous use (reported, not decided).
**Provision:** `CriminalCode/22/3`.

Both definitions at `2/def/counsel` and `22/3` apply to the whole Act. The verb forms (counsels, counselled, counselling) belong to s. 22(3) alone, but the bare form “counsel” is both, so 2 uses resolve to two term nodes of different meaning: `83.06/1` “…gency Preparedness shall be returned to counsel representing the Minister and shall not…”; `83.25/1` “…ed by the Attorney General of Canada or counsel acting on his or her behalf in any terr…”. Grammar suggests the noun in each, but choosing is interpretation and is left to the reader.

## M3-F155 — Two local definitions of “evidence” reaching section 136: section 118 (for Part IV) and subsection 136(2)

**Kind:** ambiguous use (reported, not decided).
**Provision:** `CriminalCode/136/2`.

Section 118 defines “evidence” for the purposes of Part IV, and subsection 136(2) is indexed as an in-text definition of the same term for the purposes of section 136 (“evidence, for the purposes of this section, does not include evidence that is not material”: the index grammar reads the “include” of “does not include”). Both stated scopes are local, and the resolution rule displaces an Act-wide definition by a local one without ranking two local scopes, so 11 uses in section 136 resolve to two term nodes of different meaning: `136/1` “…witness in a judicial proceeding, gives evidence with respect to any matter of fact or k…”; `136/1` “…uently, in a judicial proceeding, gives evidence that is contrary to his previous eviden…”; `136/1` “…idence that is contrary to his previous evidence is guilty of an indictable offence and …”; `136/1` “…ears, whether or not the prior or later evidence or either is true, but no person shall …”; `136/1` “…nable doubt that the accused, in giving evidence in either of the judicial proceedings, …”; `136/1.1` “…Evidence given under section 714.1, 714.2 or 714…”; `136/1.1` “…ion 46(2) of the Canada Evidence Act or evidence or a statement given under an order mad…”; `136/1.1` “…in Criminal Matters Act is deemed to be evidence given by a witness in a judicial procee…”; `136/2` “…poses of this section, does not include evidence that is not material.…”; `136/2.1` “…hat person is alleged to have given the evidence in respect of which the offence is char…”; `136/2.1` “…ect of which the offence is charged, is evidence that it was given in a judicial proceed…”. Subsection 136(2) carves immaterial evidence out of the Part IV meaning rather than stating a second one, but merging the two would refine the stated rule; that is left to the reader, and the uses are reported, not decided.

## M3-F156 — Conditional definition: s. 2.1 “authorization”, “licence”, “registration certificate”

**Kind:** conditional definition (condition not evaluated).
**Provision:** `CriminalCode/2.1`.

Section 2.1 gives these words the meaning in subsection 84(1) only “when used in relation to those words and expressions” (the firearm terms). 43 tranche 2 uses are governed only by this conditional definition: `56.1/3` “…ocial Insurance Number card, a driver’s licence, a health insurance card, a birth certi…”; `83.03/3` “…section under and in accordance with an authorization granted under section 83.032.…”; `83.032/2.1` “…information in writing about whether an authorization is required to carry out an activity or…”; `83.032/4` “…A person is eligible to be granted an authorization if they are in Canada or are a Canadian…”; `83.032/9` “…he Public Safety Minister may grant the authorization under subsection (1) if they are satisf…”; `83.032/9/b/iii` “…conditions, that may be included in the authorization, and…”; `83.032/10` “… must assess the impact of granting the authorization on the financing of terrorism, and in d…”; `83.032/12` “…The Public Safety Minister may make the authorization subject to any terms and conditions tha…”; `83.032/13` “…An authorization applies not only to the person to whom …”; `83.032/13` “…ecified activity in accordance with the authorization.…”; `83.032/14` “…An authorization is valid for the period of not more tha…”; `83.032/14` “…han five years that is specified in the authorization.…”; `83.032/15/c` “…le in international law to granting the authorization.…”; `83.032/16` “…ry Instruments Act does not apply to an authorization.…”; `83.034` “…ime during the period of validity of an authorization granted under section 83.032 or renewed…”; `83.034` “…0) in respect of any person to whom the authorization applies. For the purpose of those revie…”; `83.034` “…may request that the person to whom the authorization is granted provide any additional infor…”; `83.034` “…but the request must relate only to the authorization or its renewal.…”; `83.035/1` “…The Public Safety Minister may renew an authorization granted under section 83.032 for succes…”; `83.035/1` “…t out in the regulations and before the authorization expires.…”; `83.035/2` “…plication for renewal is made after the authorization expires, the Public Safety Minister may…”; `83.035/2` “…he Public Safety Minister may renew the authorization if, in that Minister’s opinion, there a…”; `83.036/1` “…The Public Safety Minister may amend an authorization granted under section 83.032 or renewed…”; `83.036/2` “…y Minister is not permitted to amend an authorization if the amendment would be so significan…”; `83.036/2` “…s to change the essential nature of the authorization, including if the amendment would repla…”; `83.036/2` “…bsection 83.032(1) and specified in the authorization or add another such purpose.…”; `83.036/3` “…The person to whom the authorization is granted must provide to the Public S…”; `83.037` “…ster may, at any time after granting an authorization under section 83.032, suspend or revoke…”; `83.037/a` “…a person to whom the authorization applies fails to comply with the author…”; `83.037/a` “…zation applies fails to comply with the authorization, including any terms and conditions inc…”; `83.037/b` “…the person to whom the authorization is granted fails, without reasonable ex…”; `83.0391/a` “…respecting applications for authorization referred to in subsection 83.032(1);…”; `83.0391/b` “…vocation or restriction of the scope of authorizations by the Public Safety Minister for the p…”; `83.0391/c` “…ting reporting by the person to whom an authorization is granted under section 83.032 for the…”; `83.0391/c` “…purpose of ensuring compliance with the authorization and with any terms and conditions inclu…”; `83.0392/1.1` “… set out the number of applications for authorizations made, approved or refused in the previo…”; `83.09/2` “… designated by him or her, may make the authorization subject to any terms and conditions tha…”; `83.09/4` “…If a person has obtained an authorization under subsection (1), any other person …”; `83.09/4` “…ctivities or transactions, to which the authorization relates is not subject to sections 83.0…”; `83.09/4` “…83.11 if the terms or conditions of the authorization that are imposed under subsection (2), …”; `83.3/11/b` “…the authorizations, licences and registration certificates…”; `83.3/11/b` “…the authorizations, licences and registration certificates that are …”; `83.3/11/b` “…the authorizations, licences and registration certificates that are held by the person shall be su…”. The kernel records the conditional link and does not evaluate the condition.

## M3-F157 — Definitions whose own text uses the defined term

**Kind:** self-use (catalogue).
**Provision:** `CriminalCode/2`.

29 uses lie inside a definition of the term that governs them. The mechanical resolution is circular there; the word in the definiens bears its ordinary sense, which is interpretation.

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
| `136/2` | evidence | …his section, does not include evidence that is not material.… |

## M3-F158 — Definitions naming a different number of terms in the two versions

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

## M3-F159 — Tranche-2 definition sites with a term node in one language only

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

M3 tranche 3 adds **76 findings** (M3-F160–M3-F235), generated from `data/m3/tranche3/`: the nodes, citations and definition graph of Parts V, VI and VII over the joined catalogue. They are catalogue observations about the pinned consolidation and its encoding, not conclusions about the validity or meaning of any provision.

## M3-F160 — Section 161: citations of subsections of a section repealed in its entirety

**Kind:** unresolved citation (the consolidation prints no unit for the designator).
**Provision:** `CriminalCode/161/1.1/d`.

EN “subsection 212(1) (procuring), 212(2) (living on the avails of prostitution of person under 18 years), 212(2.1) (aggravated offence in relation to living on the avails of prostitution of person under 18 years) or 212(4)”; FR “paragraphes 212(1) (proxénétisme), 212(2) (vivre des produits de la prostitution d’une personne âgée de moins de dix-huit ans), 212(2.1) (infraction grave — vivre des produits de la prostitution d’une personne âgée de moins de dix-huit ans) ou 212(4)”. Each cites 212(1), 212(2), 212(2.1), 212(4), but the consolidation prints section 212 only as its repeal marker (“[Abrogé, 2014, ch. 25, art. 13]”), with no unit text, in both languages. The cited subsections have no census row, so no target is guessed: each designator is recorded as unresolved with that reason and is never given a Code witness (the citing provision refers to the Act as it read before the provision came into force).

## M3-F161 — Citations of repealed text from `164/6/continued`

**Kind:** reference to repealed text.
**Provision:** `CriminalCode/164/6/continued`.

EN “sections 673 to 696”; FR “articles 673 à 696”. The census records each target below as repealed in the pinned consolidation, while the citing provision is in force and still lists it. Internal edges are kept with the target status recorded (`internal_repealed_targets_exact`); forward edges are kept as typed forward references with the target status recorded, not dropped.

| Target | Status | Division | Built by tranche | Edge |
|---|---|---|---|---|
| `681` | repealed | XXI | 9 | forward |
| `690` | repealed | XXI | 9 | forward |

## M3-F162 — Citations of repealed text from `169`

**Kind:** reference to repealed text.
**Provision:** `CriminalCode/169`.

EN “section 163, 165, 167 or 168”; FR “article 163, 165, 167 ou 168”. The census records each target below as repealed in the pinned consolidation, while the citing provision is in force and still lists it. Internal edges are kept with the target status recorded (`internal_repealed_targets_exact`); forward edges are kept as typed forward references with the target status recorded, not dropped.

| Target | Status | Division | Built by tranche | Edge |
|---|---|---|---|---|
| `165` | repealed | V | 3 | internal |

## M3-F163 — Section 164.1: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/164.1`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `164.1/5` (subsection): “subsection (5)”, “subsections (5) to (7)” | `164.1/3`, `164.1/9` | `164.1/3`, `164.1/6`, `164.1/9` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F164 — Section 164.3: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/164.3`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `164.2/1` (subsection): “subsection 164.2(1)” | `164.3/1` | — |
| `164.3/5` (subsection): “paragraphe (5)” | — | `164.3/6` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F165 — Section 172.1: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/172.1`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `172.1/1` (subsection): “subsection (1)” | `172.1/2` | `172.1/2`, `172.1/4` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F166 — Section 183: citations differ between the language versions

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

## M3-F167 — Section 184: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/184`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `184.4` (section): “section 184.4” | `184/2/b` ×2 | `184/2/b` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F168 — Section 184.1: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/184.1`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `184.1/1` (subsection): “subsection (1)” | `184.1/2`, `184.1/3` ×2 | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F169 — Section 184.2: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/184.2`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `184.2/3/a` (paragraph): “paragraph (a)” | `184.2/3/c` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F170 — Section 184.3: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/184.3`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `184.3/3` (subsection): “paragraphe (3)” | — | `184.3/4` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F171 — Section 184.5: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/184.5`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `184.5/1` (subsection): “subsection (1)” | `184.5/2` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F172 — Section 187: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/187`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `187/4` (subsection): “subsection (4)” | `187/5` | — |
| `187/5` (subsection): “subsection (5)” | `187/7` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F173 — Section 191: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/191`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `191/1` (subsection): “Subsection (1)”, “subsection (1)” | `191/2`, `191/2/a`, `191/3` | `191/2`, `191/2/a`, `191/2/b`, `191/2/c`, `191/2/d`, `191/3` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F174 — Section 196: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/196`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `185/3` (subsection): “subsection 185(3)”, “subsections (3) and 185(3)” | `196/1`, `196/2`, `196/5` | `196/1`, `196/5` |
| `196/3` (subsection): “subsection (3)”, “subsections (3) and 185(3)” | `196/1`, `196/2`, `196/5` | `196/1`, `196/5` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F175 — Section 199: citations differ between the language versions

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

## M3-F176 — Unit structure differs between the versions at `161/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/161/1`.

French only (continued text): `161/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F177 — Unit structure differs between the versions at `161/2`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/161/2`.

English only (paragraphs): `161/2/a`, `161/2/b`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F178 — Unit structure differs between the versions at `164.2/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/164.2/1`.

French only (continued text): `164.2/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F179 — Unit structure differs between the versions at `164/8`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/164/8`.

English only (definitions): `164/8/def/advertisement-for-conversion-therapy`, `164/8/def/advertisement-of-sexual-services`, `164/8/def/intimate-image`, `164/8/def/voyeuristic-recording`; French only (definitions): `164/8/def/fr-enregistrement-voyeuriste`, `164/8/def/fr-image-intime`, `164/8/def/fr-publicite-de-services-sexuels`, `164/8/def/fr-publicite-de-therapie-de-conversion`. Subsection 164(8) prints five repealed definitions in both versions. “Crime comic” pairs by key: both versions print the same repeal citation (2018, c. 29, s. 12). The other four (repealed 2026, c. 19, s. 18) are printed in both versions too, but the French definitions name no English equivalent and the four French ones share one repeal citation with the four English ones, so the source offers no one-to-one pairing: the French nodes keep `fr-` keys. The eight nodes are therefore reported as one-language units above, and are kept as marked repealed nodes.

## M3-F180 — Unit structure differs between the versions at `174/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/174/1`.

English only (continued text): `174/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F181 — Unit structure differs between the versions at `175/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/175/1`.

English only (continued text): `175/1/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F182 — Unit structure differs between the versions at `196/5`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/196/5`.

English only (continued text): `196/5/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F183 — Unit structure differs between the versions at `201/2`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/201/2`.

English only (continued text): `201/2/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F184 — Unit structure differs between the versions at `204/10`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/204/10`.

French only (continued text): `204/10/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F185 — Unit structure differs between the versions at `207.1/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/207.1/1`.

English only (clauses): `207.1/1/d/ii/A`, `207.1/1/d/ii/B`; French only (subparagraphs): `207.1/1/d/A`, `207.1/1/d/B`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F186 — tranche 3 definitions used nowhere in tranche 3

**Kind:** defined-but-unused (catalogue).
**Provision:** `CriminalCode/2`.

8 tranche-3 English term nodes govern no use in tranche 3 text. Each applies only within the scope its text states; the last columns count occurrences of their surface forms in the whole Code and within the stated scope.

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

## M3-F187 — “disorderly house” is defined but used nowhere in the Code

**Kind:** defined-but-unused (whole Code).
**Provision:** `CriminalCode/197/1/def/disorderly-house`.

The in-force definition at `197/1/def/disorderly-house` (scope: Part VII) defines a term whose surface forms occur nowhere else in the English text of the pinned Code. The definition is kept as a node; nothing is inferred about its purpose.

## M3-F188 — “Canadian” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/193/2/f`.

5 occurrences at `193/2/f`, `207.1/1/c`, `207.1/1/d/ii/B`, `207.1/1/d/ii/B`, `207.1/1/d/ii/B`. The Code defines “Canadian” at `83.01/1/def/canadian` (scope: Part II.1); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ere the disclosure is made to the Director of the Canadian Security Intelligence Service or to an employee o…” / “…e is not operated within five nautical miles of a Canadian port at which the ship calls or is scheduled to c…” / “…is not scheduled to disembark any passengers at a Canadian port who have embarked at another Canadian port, …” / “…s at a Canadian port who have embarked at another Canadian port, without calling on at least one non-Canadia…” / …

## M3-F189 — “association” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/185/1.1/b`.

5 occurrences at `185/1.1/b`, `186/1.1/b`, `186.1/b`, `196/5/b`, `196.1/5/b`. The Code defines “association” at `204/11` (scope: `204`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ted for the benefit of, at the direction of or in association with a criminal organization;…” / “…ted for the benefit of, at the direction of or in association with a criminal organization;…” / “…ted for the benefit of, at the direction of or in association with a criminal organization;…” / “…ted for the benefit of, at the direction of or in association with a criminal organization, or…” / …

## M3-F190 — “bestiality” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/161/1.1/c`.

2 occurrences at `161/1.1/c`, `183/def/offence/a/xxvii.01`. The Code defines “bestiality” at `160/7` (scope: `160`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… intercourse with step-daughter), 155 (buggery or bestiality), 157 (gross indecency), 166 (parent or guardian …” / “…subsection 160(3.1) (representation of bestiality),…”

## M3-F191 — “child” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/150.1/2.2/a`.

6 occurrences at `150.1/2.2/a`, `155/1`, `183/def/offence/a/xxix.3`, `183/def/offence/a/xxix.4`, `183/def/offence/a/xxix.5`, `183/def/offence/a/xlvi.1`. The Code defines “child” at `172/3` (scope: `172`); `214/def/child` (scope: Part VIII, repealed); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…year and they have had or are expecting to have a child as a result of the relationship; and…” / “…erson is by blood relationship his or her parent, child, brother, sister, grandparent or grandchild, as t…” / “…1 (making sexually explicit material available to child),…” / “…section 172.1 (luring a child),…” / …

## M3-F192 — “child sexual abuse and exploitation material” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/xxix`.

1 occurrence at `183/def/offence/a/xxix`. The Code defines “child sexual abuse and exploitation material” at `163.1/1` (scope: `163.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 163.1 (child sexual abuse and exploitation material),…”

## M3-F193 — “computer data” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/xvi.1`.

1 occurrence at `183/def/offence/a/xvi.1`. The Code defines “computer data” at `83.223/11/def/computer-data` (scope: `83.223`); `102.1/4` (scope: `102.1`); `164.1/10` (scope: `164.1`); `342.1/2/def/computer-data` (scope: `342.1`); `430/8` (scope: `430`); `487.011/def/computer-data` (scope: `487.011`, `487.012`, `487.013`, `487.0131`, `487.014`, `487.0141`, `487.015`, `487.016`, `487.017`, `487.018`, `487.019`, `487.0191`, `487.0192`, `487.01921`, `487.0193`, `487.0194`, `487.0195`, `487.0196`, `487.0197`, `487.0198`, `487.0199`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 102.1 (possession of computer data),…”

## M3-F194 — “computer system” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/lviii`.

5 occurrences at `183/def/offence/a/lviii`, `184/2/e`, `184/2/e/i`, `184/2/e/ii`, `184/3/a`. The Code defines “computer system” at `83.223/11/def/computer-system` (scope: `83.223`); `102.1/4` (scope: `102.1`); `164.1/10` (scope: `164.1`); `342.1/2/def/computer-system` (scope: `342.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ossession of device to obtain unauthorized use of computer system or to commit mischief),…” / “…ng from, directed to or transmitting through that computer system, if the interception is reasonably necessary for…” / “…managing the quality of service of the computer system as it relates to performance factors such as the …” / “…protecting the computer system against any act that would be an offence under su…” / …

## M3-F195 — “consent” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/162.1/1`.

17 occurrences at `162.1/1`, `162.1/1`, `162.1/1.1`, `162.1/1.1`, `164/7`, `172/4`, `174/3`, `183.1`, `183.1`, `184/2/a`, `189/6`, `193/1`, `193/1`, `193.1/1/b`, `193.1/1/c`, `197/1/def/keeper/e`, `207/1/f`. The Code defines “consent” at `153.1/2` (scope: `153.1`); `273.1/1` (scope: `271`, `272`, `273`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…e person depicted in the image did not give their consent to that conduct, or being reckless as to whether …” / “…kless as to whether or not that person gave their consent to that conduct, is guilty…” / “…person depicted in the image would not give their consent to that conduct, or being reckless as to whether …” / “…as to whether or not that person would give their consent to that conduct, is…” / …

## M3-F196 — “court” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/155/3`.

36 occurrences at `155/3`, `160/4`, `160/4/a`, `161/1`, `161/1`, `161/1/c`, `161/1/d`, `161/2`, `161/3`, `161/3`, `161/3`, `161/3`, `161/3`, `162.2/1`, `162.2/1`, `162.2/1`, `162.2/2`, `162.2/3`, `162.2/3`, `162.2/3`, `162.2/3`, `162.2/3`, `163.1/4.3`, `164.2/1`, `164.2/2`, `164.2/4`, `168/2/b`, `168/2/c/i`, `172/4`, `187/1`, `187/1.5`, `190`, `194/1`, `194/3`, `196/1`, `199/3`. The Code defines “court” at `83.222/8/def/court` (scope: `83.222`); `83.223/11/def/court` (scope: `83.223`); `164/8/def/court` (scope: `164`); `164.1/10` (scope: `164.1`); `320/8/def/court` (scope: `320`); `492.21/def/court` (scope: Part XV.1); `601/10` (scope: `601`); `672.1/1/def/court` (scope: Part XX.1); `715.3/1/def/court` (scope: Part XXII.1); `716/def/court` (scope: Part XXIII); `752/def/court` (scope: Part XXIV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…No accused shall be determined by a court to be guilty of an offence under this section if …” / “…The court may, in addition to any other sentence that it ma…” / “… premises as an animal during any period that the court considers appropriate but, in the case of a secon…” / “…of a person who is under the age of 18 years, the court that sentences the offender or directs that the a…” / …

## M3-F197 — “data” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/lvi.1`.

2 occurrences at `183/def/offence/a/lvi.1`, `184/2/e/i`. The Code defines “data” at `83.223/11/def/data` (scope: `83.223`, repealed); `342.1/2/def/data` (scope: `342.1`, repealed); `487.011/def/data` (scope: `487.011`, `487.012`, `487.013`, `487.0131`, `487.014`, `487.0141`, `487.015`, `487.016`, `487.017`, `487.018`, `487.019`, `487.0191`, `487.0192`, `487.01921`, `487.0193`, `487.0194`, `487.0195`, `487.0196`, `487.0197`, `487.0198`, `487.0199`); `488.01/1/def/data` (scope: `488.01`, `488.02`); `492.1/8/def/data` (scope: `492.1`); `492.2/6/def/data` (scope: `492.2`); `841/def/data` (scope: `841`, `842`, `843`, `844`, `845`, `846`, `847`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ction 342.01 (instruments for copying credit card data or forging or falsifying credit cards),…” / “… the integrity and availability of the system and data, or…”

## M3-F198 — “device” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/electro-magnetic-acoustic-mechanical-or-other-device`.

24 occurrences at `183/def/electro-magnetic-acoustic-mechanical-or-other-device`, `183/def/offence/a/iii.02`, `183/def/offence/a/xii.01`, `183/def/offence/a/xii.02`, `183/def/offence/a/xxxi`, `183/def/offence/a/liv`, `183/def/offence/a/lviii`, `186/5.1`, `191/2/a`, `191/2/b`, `191/2/b.1`, `191/2/c`, `191/2/d`, `191/3`, `193.1/1/b`, `202/1/b`, `202/1/b`, `206/1/b`, `206/1/c`, `206/4`, `207/4`, `207/4/c`, `207/4/c`, `207.1/4/def/lottery-scheme`. The Code defines “device” at `52.2/3` (scope: `52.2`); `82.2` (scope: `82.3`, `82.4`, `82.5`); `327/4` (scope: `327`); `342.2/4` (scope: `342.2`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…c, acoustic, mechanical or other device means any device or apparatus that is used or is capable of being …” / “…section 52.2 (sabotage — device),…” / “…tc., of nuclear material, radioactive material or device),…” / “…tion of nuclear material, radioactive material or device),…” / …

## M3-F199 — “escape” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/xxvii`.

1 occurrence at `183/def/offence/a/xxvii`. The Code defines “escape” at `149/2` (scope: `149`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…subsection 145(1) (escape, etc.),…”

## M3-F200 — “essential infrastructure” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/iii.01`.

1 occurrence at `183/def/offence/a/iii.01`. The Code defines “essential infrastructure” at `52.1/2` (scope: `52.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 52.1 (sabotage — essential infrastructure),…”

## M3-F201 — “evidence” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/153.1/5/c`.

38 occurrences at `153.1/5/c`, `153.1/6`, `153.1/6`, `153.1/6`, `160/3.3/a`, `162/7/a`, `162.1/4/a`, `163/4`, `171.1/3`, `171.1/3`, `172.1/3`, `172.1/3`, `172.2/3`, `172.2/3`, `175/2`, `175/2`, `175/2`, `184.1/2`, `185/3`, `187/1.4/a`, `188/5`, `189/5`, `189/5/a`, `189/6`, `190`, `193/2/a`, `193/2/a`, `193/3`, `195/2/m`, `195/2/n`, `195/2.1/h`, `195/2.1/i`, `199/1`, `199/2`, `199/4/a`, `199/4/b`, `199/6`, `199/7`. The Code defines “evidence” at `118/def/evidence` (scope: Part IV); `136/2` (scope: `136`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…there is no evidence that the complainant’s voluntary agreement to the…” / “…e, a judge, if satisfied that there is sufficient evidence and that, if believed by the jury, the evidence w…” / “…t evidence and that, if believed by the jury, the evidence would constitute a defence, shall instruct the ju…” / “…, shall instruct the jury, when reviewing all the evidence relating to the determination of the honesty of t…” / …

## M3-F202 — “export” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/163.1/3`.

3 occurrences at `163.1/3`, `183/def/offence/h/i`, `183/def/offence/h/i`. The Code defines “export” at `84/1/def/export` (scope: Part III); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ailable, distributes, sells, advertises, imports, exports or possesses for the purpose of transmission, mak…” / “…section 13 (export or attempt to export),…” / “…section 13 (export or attempt to export),…”

## M3-F203 — “fair or exhibition” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/207/1/c/i`.

2 occurrences at `207/1/c/i`, `207/1/c/i`. The Code defines “fair or exhibition” at `206/3.1` (scope: `206`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…designated that fair or exhibition as a fair or exhibition where a lottery scheme ma…” / “…designated that fair or exhibition as a fair or exhibition where a lottery scheme may be conducted and manag…”

## M3-F204 — “fixed platform” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/ix`.

1 occurrence at `183/def/offence/a/ix`. The Code defines “fixed platform” at `78.1/5/def/fixed-platform` (scope: `78.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ion 78.1 (offences against maritime navigation or fixed platforms),…”

## M3-F205 — “government” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/xxi`.

5 occurrences at `183/def/offence/a/xxi`, `207/1/a`, `207/1/a`, `207/1/e`, `207/1/e`. The Code defines “government” at `118/def/government` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 121 (fraud on government),…” / “…for the government of a province, either alone or in conjunction wit…” / “…province, either alone or in conjunction with the government of another province, to conduct and manage a lott…” / “…for the government of a province to agree with the government of ano…” / …

## M3-F206 — “guardian” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/xxix.1`.

1 occurrence at `183/def/offence/a/xxix.1`. The Code defines “guardian” at `150/def/guardian` (scope: Part V); `214/def/guardian` (scope: Part VIII); `280/2` (scope: `280`, `281`, `282`, `283`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 170 (parent or guardian procuring sexual activity),…”

## M3-F207 — “identity document” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/iii.1`.

1 occurrence at `183/def/offence/a/iii.1`. The Code defines “identity document” at `56.1/3` (scope: `56.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 56.1 (identity documents),…”

## M3-F208 — “import” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/163.1/3`.

5 occurrences at `163.1/3`, `183/def/offence/h/ii`, `183/def/offence/h/ii`, `202/1/b`, `202/1/g`. The Code defines “import” at `84/1/def/import` (scope: Part III); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… makes available, distributes, sells, advertises, imports, exports or possesses for the purpose of transmis…” / “…section 14 (import or attempt to import),…” / “…section 14 (import or attempt to import),…” / “…imports, makes, buys, sells, rents, leases, hires or keep…” / …

## M3-F209 — “intimate image” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/xxvii.2`.

2 occurrences at `183/def/offence/a/xxvii.2`, `183/def/offence/a/xxvii.3`. The Code defines “intimate image” at `162.1/2` (scope: `162.1`); `164/8/def/intimate-image` (scope: `164`, repealed); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…subsection 162.1(1) (intimate image — publication, etc.),…” / “…subsection 162.1(1.1) (intimate image — threat to publish, etc.),…”

## M3-F210 — “judge” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/153/1.2`.

72 occurrences at `153/1.2`, `153.1/6`, `164.3/1`, `164.3/2`, `164.3/4`, `164.3/4`, `184.2/2`, `184.2/3`, `184.2/4/d`, `184.2/5`, `184.2/5`, `184.3/2`, `184.3/6`, `184.3/7`, `184.3/8`, `184.3/8/a`, `184.3/8/b`, `184.3/8/c`, `184.3/8/c`, `184.3/8/d`, `185/1`, `185/1/f`, `185/3`, `185/3`, `185/4`, `185/4`, `185/4`, `186/1`, `186/1.1`, `186/2`, `186/3`, `186/4/d`, `186/5.2`, `186/5.2`, `186/5.2/a`, `186/6`, `186/6/c`, `186/6/continued`, `186/7`, `186/8`, `186/8`, `187/1`, `187/1`, `187/1.1`, `187/1.1`, `187/1.3`, `187/1.4`, `187/1.5`, `187/1.5`, `187/4`, `187/7`, `187/7`, `187/7`, `188/1`, `188/2`, `188/5`, `188/6`, `188/6`, `190`, `196/2`, `196/3`, `196/3/continued`, `196/4/b`, `196/5`, `196/5/continued`, `196.1/2`, `196.1/3`, `196.1/3`, `196.1/4/b`, `196.1/5`, `196.1/5`, `199/3`. The Code defines “judge” at `83.039/4` (scope: `83.039`); `83.05/11` (scope: `83.05`); `83.222/8/def/judge` (scope: `83.222`); `83.223/11/def/judge` (scope: `83.223`); `164/8/def/judge` (scope: `164`); `164.1/10` (scope: `164.1`); `320/8/def/judge` (scope: `320`); `462.3/1/def/judge` (scope: Part XII.2); `487.011/def/judge` (scope: `487.011`, `487.012`, `487.013`, `487.0131`, `487.014`, `487.0141`, `487.015`, `487.016`, `487.017`, `487.018`, `487.019`, `487.0191`, `487.0192`, `487.01921`, `487.0193`, `487.0194`, `487.0195`, `487.0196`, `487.0197`, `487.0198`, `487.0199`); `488.1/1/def/judge` (scope: `488.1`); `490.2/5` (scope: `490.2`, `490.5`, `490.8`); `492.1/8/def/judge` (scope: `492.1`); `492.2/6/def/judge` (scope: `492.2`); `493/def/judge` (scope: Part XVI); `552/def/judge` (scope: Part XIX); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…A judge may infer that a person is in a relationship with…” / “…nduct that is the subject-matter of the charge, a judge, if satisfied that there is sufficient evidence a…” / “… in the thing forfeited may apply in writing to a judge for an order under subsection (4).…” / “…The judge shall fix a day — not less than thirty days after…” / …

## M3-F211 — “judicial proceeding” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/168/2/a`.

1 occurrence at `168/2/a`. The Code defines “judicial proceeding” at `118/def/judicial-proceeding` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…blishes any matter for use in connection with any judicial proceedings or communicates it to persons who are concerned i…”

## M3-F212 — “offence” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/150.1/1`.

181 occurrences at `150.1/1`, `150.1/1`, `150.1/2`, `150.1/2.1`, `150.1/3`, `150.1/4`, `150.1/5`, `151/a`, `151/b`, `152/1`, `152/2`, `152/2/a`, `152/2/b`, `153/1`, `153/1.1`, `153/1.1/a`, `153/1.1/b`, `153.1/1`, `153.1/1.1`, `153.1/1.1/a`, `153.1/1.1/b`, `155/2`, `155/3`, `156`, `160/1`, `160/1`, `160/2`, `160/2`, `160/3/a`, `160/3/b`, `160/3.1`, `160/3.2`, `160/3.4`, `160/3.4/a`, `160/3.4/b`, `160/4/a`, `160/4/b`, `160/5`, `161/1`, `161/1`, `161/1.1`, `161/1.1/a`, `161/1.1/b`, `161/1.1/c`, `161/1.1/d`, `161/1.1/d`, `161/2/b`, `161/4/a`, `161/4/b`, `162/1`, `162/4`, `162/4`, `162/5`, `162/5/a`, `162/5/b`, `162/6`, `162/6`, `162.1/1/a`, `162.1/1/b`, `162.1/1.1/a`, `162.1/1.1/b`, `162.1/2/a/iii`, `162.1/3`, `162.2/1`, `162.2/1`, `162.2/4/a`, `162.2/4/b`, `163/1`, `163/2`, `163/3`, `163/3`, `163.1/1/b`, `163.1/1/c`, `163.1/1/d`, `163.1/2`, `163.1/3`, `163.1/4/a`, `163.1/4/b`, `163.1/4.1/a`, `163.1/4.1/b`, `163.1/4.21/a`, `163.1/4.21/b`, `163.1/4.3`, `163.1/4.3`, `163.1/6`, `163.1/6`, `163.1/7`, `164/8/def/illicit-material/c`, `164.1/5.1`, `164.2/1`, `164.2/1/a`, `164.2/1/b/i`, `164.3/4/a`, `164.3/4/b`, `167/1`, `167/2`, `168/1`, `169`, `169/a`, `169/b`, `169.1/1`, `169.1/1`, `169.1/1`, `169.1/1`, `169.1/1`, `169.1/4`, `169.1/4/a`, `169.1/4/b`, `170`, `171`, `171.1/1`, `171.1/1/a`, `171.1/1/b`, `171.1/1/c`, `171.1/2`, `171.1/2/a`, `171.1/2/b`, `172/1/a`, `172/1/b`, `172.1/1`, `172.1/1/a`, `172.1/1/a`, `172.1/1/b`, `172.1/1/c`, `172.1/2`, `172.1/2/a`, `172.1/2/b`, `172.2/1`, `172.2/1`, `172.2/2`, `172.2/2/a`, `172.2/2/b`, `173/1/a`, `173/1/b`, `173/2/a`, `173/2/b`, `174/1/continued`, `175/1/continued`, `176/1`, `176/1`, `176/2`, `176/3`, `177`, `180/1`, `180/1`, `182`, `182`, `199/1`, `199/1`, `199/2`, `199/6`, `201/1/a`, `201/1/b`, `201/2/continued`, `202/1`, `202/1/c`, `202/1/j`, `202/2`, `202/2`, `202/2/a`, `202/2/b`, `202/2/c`, `203/continued`, `203/d`, `203/e`, `203/f`, `204/10/a`, `204/10/b`, `206/1`, `206/1`, `206/4`, `207/3/a/i`, `207/3/a/ii`, `207/3/b`, `207.1/3/a/i`, `207.1/3/a/ii`, `207.1/3/b`, `209/a`, `209/b`, `213/1`, `213/1.1`. The Code defines “offence” at `183/def/offence` (scope: Part VI); `715.3/1/def/offence` (scope: Part XXII.1); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… (2) to (2.2), when an accused is charged with an offence under section 151 or 152 or subsection 153(1), 16…” / “…on 153(1), 160(3) or 173(2) or is charged with an offence under section 271, 272 or 273 in respect of a com…” / “…When an accused is charged with an offence under section 151 or 152, subsection 173(2) or se…” / “…If an accused is charged with an offence under section 151 or 152, subsection 173(2) or se…” / …

## M3-F213 — “office” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/186/2`.

1 occurrence at `186/2`. The Code defines “office” at `118/def/office` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…given to intercept a private communication at the office or residence of a solicitor, or at any other plac…”

## M3-F214 — “official” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/e`.

1 occurrence at `183/def/offence/e`. The Code defines “official” at `118/def/official` (scope: Part IV); `269.1/2/def/official` (scope: `269.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 3 (bribing a foreign public official) of the Corruption of Foreign Public Officials Ac…”

## M3-F215 — “place” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/150/def/public-place`.

25 occurrences at `150/def/public-place`, `150/def/theatre`, `153.1/2.1`, `161/1/a.1`, `162/1/a`, `164/4`, `172/1`, `173/1`, `173/2`, `175/1/c`, `184.2/4/c`, `184.2/4/c`, `185/1/e`, `186/2`, `186/3`, `186/4/c`, `186/4/c`, `187/1`, `187/1`, `187/1.1`, `188.1`, `188.1`, `189/5/b`, `195/2/j`, `195/2/j`. The Code defines “place” at `98/2` (scope: `98`); `197/1/def/place` (scope: Part VII); `244.2/2` (scope: `244.2/1/a`); `286.1/5` (scope: `286.1`); `348/3` (scope: `348`, `351`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…public place includes any place to which the public have access as of right or by…” / “…theatre includes any place that is open to the public where entertainments a…” / “…at the time the sexual activity in question takes place.…” / “…d in the order ordinarily resides or of any other place specified in the order;…” / …

## M3-F216 — “prescribed” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/161/1`.

11 occurrences at `161/1`, `161/1`, `161/3`, `161/3`, `162.2/1`, `162.2/1`, `162.2/3`, `162.2/3`, `196/1`, `204/6`, `204/8/b`. The Code defines “prescribed” at `84/1/def/prescribed` (scope: Part III); `672.1/1/def/prescribed` (scope: Part XX.1); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… is convicted, or is discharged on the conditions prescribed in a probation order under section 730, of an off…” / “…e imposed for that offence or any other condition prescribed in the order of discharge, shall consider making …” / “…g the parties, that court may vary the conditions prescribed in the order if, in the opinion of the court, the…” / “…f changed circumstances after the conditions were prescribed.…” / …

## M3-F217 — “report” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/168/2/b`.

10 occurrences at `168/2/b`, `168/2/c/i`, `168/2/c/i`, `195/1`, `195/2`, `195/2.1`, `195/3`, `195/4`, `195/5`, `195/5/continued`. The Code defines “report” at `107/3` (scope: `107`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…prints or publishes a notice or report under the direction of a court; or…” / “…in a volume or part of a genuine series of law reports that does not form part of any other publication …” / “…t of any other publication and consists solely of reports of proceedings in courts of law, or…” / “…as possible after the end of each year, prepare a report relating to…” / …

## M3-F218 — “sell” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/160/3.1`.

11 occurrences at `160/3.1`, `162/4`, `162.1/1`, `162.1/1.1`, `163/2/a`, `163.1/3`, `163.1/4.21`, `171.1/1`, `202/1/b`, `202/1/d`, `206/1/b`. The Code defines “sell” at `183/def/sell` (scope: Part VI); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… who knowingly publishes, distributes, transmits, sells, makes available or advertises any visual represe…” / “…ints, copies, publishes, distributes, circulates, sells, advertises or makes available the recording, or …” / “… who knowingly publishes, distributes, transmits, sells, makes available or advertises an intimate image …” / “…ingly threatens to publish, distribute, transmit, sell, make available or advertise an intimate image of…” / …

## M3-F219 — “sexually explicit material” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/xxix.3`.

1 occurrence at `183/def/offence/a/xxix.3`. The Code defines “sexually explicit material” at `171.1/5` (scope: `171.1/1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 171.1 (making sexually explicit material available to child),…”

## M3-F220 — “ship” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/206/1/c`.

8 occurrences at `206/1/c`, `207/1/h`, `207.1/1/a`, `207.1/1/b`, `207.1/1/c`, `207.1/1/d`, `207.1/4/def/international-cruise-ship`, `207.1/4/def/international-cruise-ship`. The Code defines “ship” at `78.1/5/def/ship` (scope: `78.1`); `477/1` (scope: `477.1`, `477.2`, `477.3`, `477.4`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…knowingly sends, transmits, mails, ships, delivers or allows to be sent, transmitted, mail…” / “… to use such a thing, or to send, transmit, mail, ship, deliver or allow to be sent, transmitted, mailed…” / “…cipating in the lottery scheme are located on the ship;…” / “…selling or pool system of betting located off the ship;…” / …

## M3-F221 — “slot machine” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/207/4.01`.

2 occurrences at `207/4.01`, `207/4.01`. The Code defines “slot machine” at `207/4.01` (scope: `207/4/c`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. One occurrence lies in the defining provision itself, outside the scope that provision states for its own definition. Contexts: “…4(c), slot machine means any automatic machine or slot machine, other than any automatic machine or slot machine…” / “…slot machine, other than any automatic machine or slot machine that dispenses as prizes only one or more free ga…”

## M3-F222 — “statement” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/f/i`.

4 occurrences at `183/def/offence/f/i`, `184.3/4`, `189/5/a`, `189/5/b`. The Code defines “statement” at `107/3` (scope: `107`); `118/def/evidence` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 153 (false statements), or…” / “…n that does not produce a writing shall include a statement of the circumstances that make it impracticable t…” / “… will be adduced in the form of a recording, or a statement setting out full particulars of the private commu…” / “…a statement respecting the time, place and date of the privat…”

## M3-F223 — “superior court” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/194/3`.

1 occurrence at `194/3`. The Code defines “superior court” at `84/1/def/superior-court` (scope: Part III); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… by filing the order, enter as a judgment, in the superior court of the province in which the trial was held, the …”

## M3-F224 — “theatre” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/204/2`.

4 occurrences at `204/2`, `204/2`, `204/8/e`, `204/8/e`. The Code defines “theatre” at `150/def/theatre` (scope: Part V); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… in accordance with the regulations, in a betting theatre referred to in paragraph (8)(e), or by any means …” / “…ace-course of an association or to such a betting theatre, are deemed to be made on the race-course of the …” / “… that is conducted by an association in a betting theatre owned or leased by the association in a province …” / “…ued a licence to that association for the betting theatre.…”

## M3-F225 — “three-card monte” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/207/4/a`.

2 occurrences at `207/4/a`, `207.1/4/def/lottery-scheme/a`. The Code defines “three-card monte” at `206/2` (scope: `206`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…three-card monte, punch board or coin table;…” / “…three-card monte, punch board or coin table; or…”

## M3-F226 — “tobacco product” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/g/ii`.

1 occurrence at `183/def/offence/g/ii`. The Code defines “tobacco product” at `121.1/1` (scope: not parsed); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 216 (unlawful possession of tobacco product),…”

## M3-F227 — “transfer” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/h/iv`.

1 occurrence at `183/def/offence/h/iv`. The Code defines “transfer” at `84/1/def/transfer` (scope: Part III); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 16 (no transfer of permits),…”

## M3-F228 — “visual recording” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/160/3.1`.

4 occurrences at `160/3.1`, `162.1/2/a`, `162.1/2/b`, `164/8/def/illicit-material/a`. The Code defines “visual recording” at `162/2` (scope: `162`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…mistaken for a photographic, film, video or other visual recording of a person committing bestiality.…” / “…a visual recording of a person made by any means including a photogr…” / “…, if the depiction is likely to be mistaken for a visual recording of that person.…” / “…mistaken for a photographic, film, video or other visual recording of a person committing bestiality, as defined in …”

## M3-F229 — “young person” used in tranche 3 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/183/def/offence/a/xxix.01`.

2 occurrences at `183/def/offence/a/xxix.01`, `183/def/offence/b.2/vi`. The Code defines “young person” at `153/2` (scope: `153`); `169.1/5` (scope: `169.1`); `487.04/def/young-person` (scope: `487.04`, `487.05`, `487.051`, `487.052`, `487.053`, `487.054`, `487.055`, `487.0551`, `487.0552`, `487.056`, `487.057`, `487.058`, `487.06`, `487.07`, `487.071`, `487.08`, `487.09`, `487.091`, `487.0911`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…section 169.1 (recruitment — young person),…” / “…section 14 (use of young person),…”

## M3-F230 — Terms the Code defines only for other Parts, used in tranche 3

**Kind:** used-but-undefined (catalogue).
**Provision:** `CriminalCode/part/V`.

56 surface forms occur in tranche 3 text (468 occurrences) that the Code defines only in provisions whose stated scope does not reach tranche 3. In tranche 3 they bear their ordinary meaning; the list is a catalogue of shared vocabulary, not a claim of error. Occurrence sites are in `data/m3/tranche3/definitions.json`.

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
| document | 16 | `241.4/4` (VIII), `321/def/document` (IX), `487.011/def/document` (XV), `488.01/1/def/document` (XV), `488.1/1/def/document` (XV) |
| documents | 10 | `241.4/4` (VIII), `321/def/document` (IX), `487.011/def/document` (XV), `488.01/1/def/document` (XV), `488.1/1/def/document` (XV) |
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

## M3-F231 — Two local definitions of “public place”: subsection 197(1) (Part VII) and subsection 213(2)

**Kind:** ambiguous use (reported, not decided).
**Provision:** `CriminalCode/213/2`.

Subsection 197(1) defines “public place” for the purposes of Part VII, and subsection 213(2) defines it again for the purposes of section 213. Both stated scopes are local, and the resolution rule displaces an Act-wide definition by a local one without ranking two local scopes, so 3 uses in section 213 resolve to two term nodes of different meaning: `213/1` “…ishable on summary conviction who, in a public place or in any place open to public view, fo…”; `213/1.1` “…exual services for consideration — in a public place, or in any place open to public view, t…”; `213/2` “…ied, and any motor vehicle located in a public place or in any place open to public view.…”. The section’s definition is the narrower one, but ranking a section scope above a Part scope would refine the stated rule; that is left to the reader, and the uses are reported, not decided.

## M3-F232 — Conditional definition: s. 2.1 “authorization”, “licence”, “registration certificate”

**Kind:** conditional definition (condition not evaluated).
**Provision:** `CriminalCode/2.1`.

Section 2.1 gives these words the meaning in subsection 84(1) only “when used in relation to those words and expressions” (the firearm terms). 12 tranche 3 uses are governed only by this conditional definition: `191/2/d` “…e or component under the authority of a licence issued by the Minister of Public Safety…”; `191/3` “…A licence issued for the purpose of paragraph (2)…”; `197/2/b` “…f and in accordance with the terms of a licence issued by the Attorney General of the p…”; `204/8/e` “…tuel betting, including the granting of licences therefor, that is conducted by an assoc…”; `204/8/e` “…vernor in Council thereof, has issued a licence to that association for the betting the…”; `207/1/b` “…r religious organization, pursuant to a licence issued by the Lieutenant Governor in Co…”; `207/1/c/ii` “…issued a licence for the conduct and management of a lot…”; `207/1/d` “…for any person, pursuant to a licence issued by the Lieutenant Governor in Co…”; `207/1/f` “…for any person, pursuant to a licence issued by the Lieutenant Governor in Co…”; `207/1/g` “…n accordance with the applicable law or licence, that is required for the conduct, mana…”; `207/2` “…Subject to this Act, a licence issued by or under the authority of the…”; `207/2` “…tion in the lottery scheme to which the licence relates as the Lieutenant Governor in C…”. They are the licences of Part VI (authorizations to intercept private communications) and Part VII (lottery schemes and betting): none relates a word or expression to the firearm terms of subsection 84(1), so the condition appears unmet; the kernel records the conditional link and does not evaluate the condition.

## M3-F233 — Definitions whose own text uses the defined term

**Kind:** self-use (catalogue).
**Provision:** `CriminalCode/2`.

40 uses lie inside a definition of the term that governs them. The mechanical resolution is circular there; the word in the definiens bears its ordinary sense, which is interpretation.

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

## M3-F234 — Definitions naming a different number of terms in the two versions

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

## M3-F235 — Tranche-3 definition sites with a term node in one language only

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

<!-- M3 tranche-4 findings: generated by tools/m3_faults.py; do not edit by hand -->

## M3 tranche-4 findings (Criminal Code)

M3 tranche 4 adds **73 findings** (M3-F236–M3-F308), generated from `data/m3/tranche4/`: the nodes, citations and definition graph of Parts VIII and VIII.1 over the joined catalogue. They are catalogue observations about the pinned consolidation and its encoding, not conclusions about the validity or meaning of any provision.

## M3-F236 — Section 286.1: citations of subsections of a section repealed in its entirety

**Kind:** unresolved citation (the consolidation prints no unit for the designator).
**Provision:** `CriminalCode/286.1/3/b`.

EN “subsection 212(4)”; FR “paragraphe 212(4)”. Each cites 212(4), but the consolidation prints section 212 only as its repeal marker (“[Abrogé, 2014, ch. 25, art. 13]”), with no unit text, in both languages. The cited subsections have no census row, so no target is guessed: each designator is recorded as unresolved with that reason and is never given a Code witness (the citing provision refers to the Act as it read before the provision came into force).

## M3-F237 — Citations of repealed text from `320.26/b`

**Kind:** reference to repealed text.
**Provision:** `CriminalCode/320.26/b`.

EN “sections 253, 254 and 255”; FR “articles 253, 254 et 255”. The census records each target below as repealed in the pinned consolidation, while the citing provision is in force and still lists it. Internal edges are kept with the target status recorded (`internal_repealed_targets_exact`); forward edges are kept as typed forward references with the target status recorded, not dropped.

| Target | Status | Division | Built by tranche | Edge |
|---|---|---|---|---|
| `253` | repealed | VIII | 4 | internal |
| `254` | repealed | VIII | 4 | internal |
| `255` | repealed | VIII | 4 | internal |

## M3-F238 — Citations of repealed text from `320/6/continued`

**Kind:** reference to repealed text.
**Provision:** `CriminalCode/320/6/continued`.

EN “sections 673 to 696”; FR “articles 673 à 696”. The census records each target below as repealed in the pinned consolidation, while the citing provision is in force and still lists it. Internal edges are kept with the target status recorded (`internal_repealed_targets_exact`); forward edges are kept as typed forward references with the target status recorded, not dropped.

| Target | Status | Division | Built by tranche | Edge |
|---|---|---|---|---|
| `681` | repealed | XXI | 9 | forward |
| `690` | repealed | XXI | 9 | forward |

## M3-F239 — Section 241.2: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/241.2`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `241.2/3.1/e` (paragraph): “paragraph (3)(e) or (3.1)(e)”, “paragraph (e)” | `241.2/3.1/e.1` ×2, `241.2/3.1/f`, `241.2/3.1/h` ×2, `241.2/3.1/i`, `241.2/5.1/b`, `241.2/6` | `241.2/3.1/e.1` ×2, `241.2/3.1/f`, `241.2/3.1/h`, `241.2/3.1/i`, `241.2/5.1/b`, `241.2/6` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F240 — Section 264: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/264`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `264/2` (subsection): “subsection (2)” | `264/1` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F241 — Section 276.01: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/276.01`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `276/2` (subsection): “subsection 276(2)” | `276.01/1`, `276.01/4` ×2 | `276.01/1`, `276.01/4` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F242 — Section 276.02: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/276.02`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `276.02/4` (subsection): “subsection (4)” | `276.02/5` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F243 — Section 276.03: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/276.03`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `276.01/1` (subsection): “subsection 276.01(1)” | `276.03/1/a`, `276.03/1/b` | `276.03/1/a` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F244 — Section 276.06: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/276.06`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `276.06/7` (subsection): “subsection (7)” | `276.06/8` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F245 — Section 276.07: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/276.07`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `276.06/1` (subsection): “subsection 276.06(1)” | `276.07/1/a`, `276.07/1/b` | `276.07/1/a` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F246 — Section 276.11: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/276.11`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `276.1/1` (subsection): “subsection 276.1(1)” | `276.11/1/a`, `276.11/1/b` | `276.11/1/a` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F247 — Section 278.15: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/278.15`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `278.14/1` (subsection): “paragraphe 278.14(1)” | — | `278.15/1` |
| `278.15/1` (subsection): “paragraphe (1)” | — | `278.15/2` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F248 — Section 278.17: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/278.17`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `278.17/1` (subsection): “subsection (1)” | `278.17/2` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F249 — Section 278.24: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/278.24`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `278.23/1` (subsection): “paragraphe 278.23(1)” | — | `278.24/1` |
| `278.24/1` (subsection): “paragraphe (1)” | — | `278.24/2` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F250 — Section 278.26: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/278.26`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `278.26/1` (subsection): “subsection (1)” | `278.26/2` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F251 — Section 278.31: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/278.31`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `278.31/4` (subsection): “subsection (4)” | `278.31/5` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F252 — Section 278.32: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/278.32`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `278.3/1` (subsection): “subsection 278.3(1)” | `278.32/1/a`, `278.32/1/b` | `278.32/1/a` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F253 — Section 278.36: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/278.36`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `278.35/1` (subsection): “subsection 278.35(1)” | `278.36/1/a`, `278.36/1/b` | `278.36/1/a` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F254 — Section 279.01: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/279.01`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `279.01/1` (subsection): “subsection (1)”, “subsections (1) and 279.011(1)” | `279.01/2`, `279.01/3` | `279.01/3` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F255 — Section 279.011: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/279.011`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `279.011/1` (subsection): “subsection (1)” | `279.011/2` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F256 — Section 319: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/319`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `319/2.2/a` (paragraph): “paragraph (a) or (b)” | `319/2.2/c` ×2 | `319/2.2/c` |
| `319/2.2/b` (paragraph): “paragraph (a) or (b)” | `319/2.2/c` ×2 | `319/2.2/c` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F257 — Section 320: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/320`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `320/1` (subsection): “subsection (1)” | `320/2`, `320/3`, `320/4`, `320/5` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F258 — Section 320.1: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/320.1`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `320.1/5` (subsection): “subsection (5)”, “subsections (5) to (7)” | `320.1/3`, `320.1/9` | `320.1/3`, `320.1/6`, `320.1/9` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F259 — Section 320.28: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/320.28`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `320.28/5` (subsection): “subsection (5)” | `320.28/4`, `320.28/4/a`, `320.28/4/b` | `320.28/4` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F260 — Section 320.31: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/320.31`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `320.31/3/a` (paragraph): “paragraphs (a) and (b)” | `320.31/3/c` | — |
| `320.31/3/b` (paragraph): “paragraphs (a) and (b)” | `320.31/3/c` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F261 — Citations placed in different units in the two versions

**Kind:** bilingual citation placement.
**Provision:** `CriminalCode/278.18`.

Per section, both versions cite the same targets, but these citations sit in different units because the versions divide the text differently (see the unit-structure findings):

| Node | English only | French only |
|---|---|---|
| `278.18/1.1` | `278.18/1/a`, `278.18/1/b`, `278.18/1/c` | — |
| `278.18/1.1/a` | — | `278.18/1/a`, `278.18/1/b`, `278.18/1/c` |
| `278.27/1.1` | `278.27/1/a`, `278.27/1/b`, `278.27/1/c` | — |
| `278.27/1.1/a` | — | `278.27/1/a`, `278.27/1/b`, `278.27/1/c` |

## M3-F262 — Unit structure differs between the versions at `214/def (French-only repealed definitions)`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/214/def`.

French only (definitions): `214/def/fr-aeronef`, `214/def/fr-bateau`, `214/def/fr-conduire`. Section 214 prints three repealed definitions in each version, all repealed by 2018, c. 21, s. 13: “aircraft”, “operate” and “vessel” in English; “aéronef”, “bateau” and “conduire” in French. The French definitions name no English equivalent, and one repeal citation serves all six, so the source offers no one-to-one pairing: the French nodes keep `fr-` keys and are listed with the other one-language units above. The six nodes are kept as marked repealed nodes; nothing is paired by hand.

## M3-F263 — Unit structure differs between the versions at `214/def/aircraft`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/214/def/aircraft`.

English only (definition): `214/def/aircraft`. Section 214 prints three repealed definitions in each version, all repealed by 2018, c. 21, s. 13: “aircraft”, “operate” and “vessel” in English; “aéronef”, “bateau” and “conduire” in French. The French definitions name no English equivalent, and one repeal citation serves all six, so the source offers no one-to-one pairing: the French nodes keep `fr-` keys and are listed with the other one-language units above. The six nodes are kept as marked repealed nodes; nothing is paired by hand.

## M3-F264 — Unit structure differs between the versions at `214/def/operate`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/214/def/operate`.

English only (definition): `214/def/operate`. Section 214 prints three repealed definitions in each version, all repealed by 2018, c. 21, s. 13: “aircraft”, “operate” and “vessel” in English; “aéronef”, “bateau” and “conduire” in French. The French definitions name no English equivalent, and one repeal citation serves all six, so the source offers no one-to-one pairing: the French nodes keep `fr-` keys and are listed with the other one-language units above. The six nodes are kept as marked repealed nodes; nothing is paired by hand.

## M3-F265 — Unit structure differs between the versions at `214/def/vessel`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/214/def/vessel`.

English only (definition): `214/def/vessel`. Section 214 prints three repealed definitions in each version, all repealed by 2018, c. 21, s. 13: “aircraft”, “operate” and “vessel” in English; “aéronef”, “bateau” and “conduire” in French. The French definitions name no English equivalent, and one repeal citation serves all six, so the source offers no one-to-one pairing: the French nodes keep `fr-` keys and are listed with the other one-language units above. The six nodes are kept as marked repealed nodes; nothing is paired by hand.

## M3-F266 — Unit structure differs between the versions at `246/continued`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/246/continued`.

English only (continued text): `246/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F267 — Unit structure differs between the versions at `269.1/2`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/269.1/2`.

English only (continued text): `269.1/2/def/official/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F268 — tranche 4 definitions used nowhere in tranche 4

**Kind:** defined-but-unused (catalogue).
**Provision:** `CriminalCode/2`.

2 tranche-4 English term nodes govern no use in tranche 4 text. Each applies only within the scope its text states; the last columns count occurrences of their surface forms in the whole Code and within the stated scope. Both entries are local definitions whose scope their text states: “operate” is a repealed definition of section 214 for the purposes of Part VIII, and its surface forms never occur in Part VIII; subsection 273.1(1) gives “consent” for the purposes of sections 271, 272 and 273, where the word does not occur. The word occurs elsewhere in the Code, outside that scope — in this tranche in section 265 and paragraph 273.2(a)(iii), where no definition reaches it.

| Term | Definition | Status | Code occurrences | In scope |
|---|---|---|---|---|
| operate | `214/def/operate` | repealed | 35 | 0 |
| consent | `273.1/1` | inForce | 245 | 0 |

## M3-F269 — “Canadian” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/279.03/1`.

4 occurrences at `279.03/1`, `279.03/2`, `290/1/b`, `320.12/b`. The Code defines “Canadian” at `83.01/1/def/canadian` (scope: Part II.1); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ration status — whether or not the document is of Canadian origin or is authentic — is guilty of…” / “…ration status — whether or not the document is of Canadian origin or is authentic — is guilty of an indictab…” / “…being a Canadian citizen resident in Canada leaves Canada with int…” / “… poses a threat to the life, health and safety of Canadians;…”

## M3-F270 — “aircraft” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/320.11/def/conveyance`.

3 occurrences at `320.11/def/conveyance`, `320.11/def/operate/b`, `320.36/2`. The Code defines “aircraft” at `214/def/aircraft` (scope: Part VIII, repealed); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…conveyance means a motor vehicle, a vessel, an aircraft or railway equipment. (moyen de transport)…” / “…in respect of a vessel or aircraft, to navigate it, to assist in its navigation or t…” / “…d/or to the operation of a motor vehicle, vessel, aircraft or railway equipment.…”

## M3-F271 — “association” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/231/6.1/a`.

10 occurrences at `231/6.1/a`, `231/6.1/b`, `239/1/a`, `240.1/1/c`, `244/2/a`, `244.2/3/a`, `272/2/a`, `273/2/a`, `279/1.1/a`, `279.1/2/a`. The Code defines “association” at `204/11` (scope: `204`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…son for the benefit of, at the direction of or in association with a criminal organization; or…” / “…ent for the benefit of, at the direction of or in association with a criminal organization.…” / “…ed for the benefit of, at the direction of, or in association with, a criminal organization, to imprisonment fo…” / “…er person on behalf of, at the direction of or in association with the person who removes the organ, knowing th…” / …

## M3-F272 — “communicating” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/241.2/3/g`.

3 occurrences at `241.2/3/g`, `241.2/3.1/j`, `264/2/b`. The Code defines “communicating” at `319/7/def/communicating` (scope: `319`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…if the person has difficulty communicating, take all necessary measures to provide a reliabl…” / “…if the person has difficulty communicating, take all necessary measures to provide a reliabl…” / “…repeatedly communicating with, either directly or indirectly, the other pe…”

## M3-F273 — “computer system” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/320.1/1`.

4 occurrences at `320.1/1`, `320.1/1/b`, `320.1/2`, `320.1/5`. The Code defines “computer system” at `83.223/11/def/computer-system` (scope: `83.223`); `102.1/4` (scope: `102.1`); `164.1/10` (scope: `164.1`); `342.1/2/def/computer-system` (scope: `342.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…e court, the judge may order the custodian of the computer system to…” / “…o longer stored on and made available through the computer system; and…” / “… Canada, the judge may order the custodian of the computer system to post the text of the notice at the location wh…” / “…anda available, it may order the custodian of the computer system to delete the material.…”

## M3-F274 — “consent” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/227/4`.

46 occurrences at `227/4`, `240.1/1/a`, `240.1/1/a`, `240.1/1/a`, `240.1/1/b`, `240.1/1/b`, `240.1/1/b`, `240.1/1/c`, `240.1/1/c`, `240.1/1/c`, `241.2/1/e`, `241.2/3/h`, `241.2/3.1/i`, `241.2/3.1/k`, `241.2/3.2/a`, `241.2/3.2/a/iii`, `241.2/3.2/a/iv`, `241.2/3.2/b`, `241.2/3.4`, `241.2/3.5`, `241.2/3.5/a`, `241.2/3.5/a/ii`, `241.2/3.5/b`, `241.31/3/a/i/B`, `241.31/3/a/i/C`, `265/1/a`, `265/3`, `268/4`, `269.1/1`, `270.1/1`, `273.1/1.1`, `273.1/1.2`, `273.1/2`, `273.1/3`, `273.2/a/iii`, `279.01/2`, `279.011/2`, `283/2`, `284`, `293/1/a`, `293/1/b`, `318/3`, `319/6.1`, `320/7`, `320.23/1`, `320.29/1/c/i`. The Code defines “consent” at `153.1/2` (scope: `153.1`); `273.1/1` (scope: `271`, `272`, `273`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…on 14 does not apply with respect to a person who consents to have death inflicted on them by means of medic…” / “…it was removed or a person lawfully authorized to consent on behalf of the person from whom it was removed …” / “…on from whom it was removed did not give informed consent to the removal, or being reckless as to whether o…” / “…oval, or being reckless as to whether or not such consent was given;…” / …

## M3-F275 — “court” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/236/2`.

54 occurrences at `236/2`, `264/4`, `264/5`, `264/5`, `269.01/1`, `278.13/1`, `278.14/1`, `278.16/4/c`, `278.16/4/d`, `278.16/7`, `278.16/7`, `278.2/2/a`, `278.22/1`, `278.23/1`, `278.25/4/c`, `278.25/4/d`, `278.25/6`, `278.25/6`, `279/1.21`, `282/1`, `285`, `286.2/6`, `290/2/d`, `305/a`, `307/1`, `316/2`, `320.1/1`, `320.1/1/a`, `320.1/2`, `320.1/4`, `320.1/5`, `320.1/6`, `320.1/6`, `320.1/7`, `320.1/7`, `320.22`, `320.23/1`, `320.23/1`, `320.23/2`, `320.24/1`, `320.24/3`, `320.24/4`, `320.24/5/a`, `320.24/6`, `320.24/9`, `320.24/10/a`, `320.24/10/b`, `320.24/10/c`, `320.25/1`, `320.25/1`, `320.25/2`, `320.31/10`, `320.32/3`, `320.34/2`. The Code defines “court” at `83.222/8/def/court` (scope: `83.222`); `83.223/11/def/court` (scope: `83.223`); `164/8/def/court` (scope: `164`); `164.1/10` (scope: `164.1`); `320/8/def/court` (scope: `320`); `492.21/def/court` (scope: Part XV.1); `601/10` (scope: `601`); `672.1/1/def/court` (scope: Part XX.1); `715.3/1/def/court` (scope: Part XXII.1); `716/def/court` (scope: Part XXIII); `752/def/court` (scope: Part XXIV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…The court that imposes a sentence for manslaughter shall co…” / “…s convicted of an offence under this section, the court imposing the sentence on the person shall conside…” / “…Where the court is satisfied of the existence of an aggravating f…” / “…to give effect to it for sentencing purposes, the court shall give reasons for its decision.…” / …

## M3-F276 — “device” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/247/1/a`.

7 occurrences at `247/1/a`, `247/1/b`, `320.11/def/approved-screening-device`, `320.18/2`, `320.24/10`, `320.27/2`, `320.39/a`. The Code defines “device” at `52.2/3` (scope: `52.2`); `82.2` (scope: `82.3`, `82.4`, `82.5`); `327/4` (scope: `327`); `342.2/4` (scope: `342.2`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…sets or places a trap, device or other thing that is likely to cause death or b…” / “…ession of a place, knowingly permits such a trap, device or other thing to remain in that place.…” / “…approved screening device means a device that is designed to ascertain the presence of alc…” / “…y are registered in an alcohol ignition interlock device program established under the law of the province…” / …

## M3-F277 — “duty” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/214/def/abandon/a`.

23 occurrences at `214/def/abandon/a`, `215/1`, `215/2`, `215/2/a`, `215/2/a/i`, `215/2/a/ii`, `215/2/a/ii`, `215/2/b`, `215/2/b`, `215/2/b`, `215/4/d`, `216`, `217`, `217.1`, `231/4/a`, `231/4/b`, `241.31/6`, `263/1`, `263/2`, `263/3`, `269.01/1`, `270/1/a`, `270.1/1`. The Code defines “duty” at `219/2` (scope: `219`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…harge of a child by a person who is under a legal duty to do so, and…” / “…Every one is under a legal duty…” / “… (1), fails without lawful excuse to perform that duty, if…” / “…with respect to a duty imposed by paragraph (1)(a) or (b),…” / …

## M3-F278 — “evidence” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/215/4/b`.

127 occurrences at `215/4/b`, `215/4/b`, `215/4/c`, `215/4/c`, `222/6`, `232/4`, `265/4`, `265/4`, `265/4`, `269.1/4`, `269.1/4`, `273.2/c`, `275`, `276/1`, `276/2`, `276/2`, `276/3`, `276/3/c`, `276/3/e`, `276/5`, `276/5`, `276.01/1`, `276.01/2`, `276.01/2`, `276.01/4`, `276.01/4`, `276.02/1`, `276.02/4`, `276.02/4/a`, `276.02/4/a`, `276.02/4/c`, `276.02/4/c`, `276.03/1/b`, `276.03/1/d`, `276.04`, `276.04`, `276.06/1`, `276.06/2`, `276.06/2`, `276.06/7`, `276.06/7/a`, `276.06/7/a`, `276.06/7/c`, `276.06/7/c`, `276.07/1/b`, `276.07/1/c`, `276.08`, `276.08`, `276.1/1`, `276.1/2`, `276.1/2/a`, `276.1/4`, `276.1/4/a`, `276.1/4/a`, `276.1/4/c`, `276.1/4/c`, `276.1/5`, `276.1/5`, `276.1/6`, `276.1/6`, `276.11/1/b`, `276.11/1/c`, `276.12`, `276.12`, `277`, `278.12/3/c`, `278.12/4`, `278.14/1/b`, `278.16/2`, `278.18/1/b`, `278.21/3/c`, `278.21/4`, `278.23/1/b`, `278.25/2`, `278.27/1/b`, `278.29/1`, `278.29/2/a`, `278.29/2/c`, `278.29/2/c`, `278.29/3/f`, `278.3/2/b`, `278.3/2/c`, `278.3/5`, `278.31/4/d`, `278.32/1/b`, `278.32/1/d`, `278.33`, `278.33`, `278.35/4`, `278.35/4/a`, `278.35/4/a`, `278.35/4/c`, `278.35/4/c`, `278.35/5`, `278.36/1/b`, `278.37`, `278.37`, `279.01/3`, `279.01/3`, `279.04/2`, `282/2`, `286.2/3`, `286.2/3`, `291/2`, `292/2`, `292/2`, `292/2`, `307/2`, `316/1`, `316/3`, `320.31/2`, `320.31/3`, `320.31/3`, `320.31/3/c`, `320.31/5`, `320.31/6`, `320.31/7`, `320.31/7`, `320.31/8`, `320.31/9`, `320.31/10`, `320.31/10`, `320.32/1`, `320.32/2`, `320.32/6`, `320.32/7`, `320.33`. The Code defines “evidence” at `118/def/evidence` (scope: Part IV); `136/2` (scope: `136`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…evidence that a person has in any way recognized a child a…” / “…hild as being his child is, in the absence of any evidence to the contrary, proof that the child is his chil…” / “…evidence that a person has failed for a period of one mont…” / “…he age of sixteen years is, in the absence of any evidence to the contrary, proof that the person has failed…” / …

## M3-F279 — “government” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/241.2/1/a`.

3 occurrences at `241.2/1/a`, `241.31/3.1`, `305/b`. The Code defines “government” at `118/def/government` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…uld be eligible — for health services funded by a government in Canada;…” / “…nsultation with representatives of the provincial governments responsible for health, must establish guidelines…” / “…ity of a public department or a department of the government of a province.…”

## M3-F280 — “hate propaganda” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/320.1/1`.

3 occurrences at `320.1/1`, `320.1/5`, `320.1/7`. The Code defines “hate propaganda” at `320/8/def/hate-propaganda` (scope: `320`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…hin the meaning of subsection 342.1(2) that makes hate propaganda available, that is stored on and made available t…” / “…hin the meaning of subsection 342.1(2) that makes hate propaganda available, it may order the custodian of the comp…” / “…hin the meaning of subsection 342.1(2) that makes hate propaganda available, the court shall order that the electro…”

## M3-F281 — “hatred” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/298/1`.

1 occurrence at `298/1`. The Code defines “hatred” at `319/7/def/hatred` (scope: `319`); `320.1001/2` (scope: `320.1001`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…e the reputation of any person by exposing him to hatred, contempt or ridicule, or that is designed to ins…”

## M3-F282 — “judge” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/265/4`.

132 occurrences at `265/4`, `274`, `276/2`, `276/3`, `276/3/h`, `276.01/1`, `276.01/3`, `276.01/4`, `276.01/4`, `276.01/4`, `276.01/5`, `276.02/3`, `276.02/4`, `276.03/1/c`, `276.03/1/c`, `276.03/1/d`, `276.04`, `276.06/1`, `276.06/4`, `276.06/7`, `276.07/1/c`, `276.08`, `276.1/1`, `276.1/2/c`, `276.1/2/c`, `276.1/4`, `276.1/5`, `276.1/6`, `276.11/1/c`, `276.12`, `278.12/1`, `278.12/2`, `278.12/5`, `278.12/6`, `278.12/6`, `278.13/1`, `278.13/1`, `278.13/3`, `278.14/1`, `278.14/1`, `278.14/1`, `278.14/2`, `278.14/2`, `278.15/1`, `278.15/1`, `278.15/2`, `278.15/2`, `278.16/1`, `278.16/1`, `278.16/2`, `278.16/2`, `278.16/3`, `278.16/4`, `278.16/4`, `278.16/4/a`, `278.16/5`, `278.16/5`, `278.16/5`, `278.16/7`, `278.17/1`, `278.18/1/c`, `278.18/1/c`, `278.21/1`, `278.21/2`, `278.21/5`, `278.21/6`, `278.21/6`, `278.22/1`, `278.22/1`, `278.22/3`, `278.23/1`, `278.23/1`, `278.23/1`, `278.23/2`, `278.23/2`, `278.24/1`, `278.24/1`, `278.24/2`, `278.24/2`, `278.25/1`, `278.25/1`, `278.25/2`, `278.25/2`, `278.25/3`, `278.25/4`, `278.25/4`, `278.25/4/a`, `278.25/6`, `278.26/1`, `278.27/1/c`, `278.27/1/c`, `278.29/2`, `278.29/3`, `278.29/3/i`, `278.3/1`, `278.3/4`, `278.3/5`, `278.3/5`, `278.3/5`, `278.3/6`, `278.31/3`, `278.31/4`, `278.31/4/d`, `278.32/1/c`, `278.32/1/c`, `278.32/1/d`, `278.33`, `278.35/1`, `278.35/2/d`, `278.35/2/d`, `278.35/4`, `278.35/5`, `278.35/5`, `278.35/5`, `278.35/6`, `278.36/1/c`, `278.37`, `278.98/1`, `278.98/4`, `316/2`, `317`, `317`, `319/4`, `320.1/1`, `320.1/1`, `320.1/2`, `320.1/2`, `320.25/1`, `320.25/1`, `320.25/2`, `320.28/10`, `320.28/10`. The Code defines “judge” at `83.039/4` (scope: `83.039`); `83.05/11` (scope: `83.05`); `83.222/8/def/judge` (scope: `83.222`); `83.223/11/def/judge` (scope: `83.223`); `164/8/def/judge` (scope: `164`); `164.1/10` (scope: `164.1`); `320/8/def/judge` (scope: `320`); `462.3/1/def/judge` (scope: Part XII.2); `487.011/def/judge` (scope: `487.011`, `487.012`, `487.013`, `487.0131`, `487.014`, `487.0141`, `487.015`, `487.016`, `487.017`, `487.018`, `487.019`, `487.0191`, `487.0192`, `487.01921`, `487.0193`, `487.0194`, `487.0195`, `487.0196`, `487.0197`, `487.0198`, `487.0199`); `488.1/1/def/judge` (scope: `488.1`); `490.2/5` (scope: `490.2`, `490.5`, `490.8`); `492.1/8/def/judge` (scope: `492.1`); `492.2/6/def/judge` (scope: `492.2`); `493/def/judge` (scope: Part XVI); `552/def/judge` (scope: Part XIX); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…nduct that is the subject-matter of the charge, a judge, if satisfied that there is sufficient evidence a…” / “…orroboration is required for a conviction and the judge shall not instruct the jury that it is unsafe to …” / “…any other person, shall not be adduced unless the judge, provincial court judge or justice determines, in…” / “… evidence is admissible under subsection (2), the judge, provincial court judge or justice shall take int…” / …

## M3-F283 — “keeper” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/231/4/b`.

1 occurrence at `231/4/b`. The Code defines “keeper” at `197/1/def/keeper` (scope: Part VII); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…a warden, deputy warden, instructor, keeper, jailer, guard or other officer or a permanent em…”

## M3-F284 — “offence” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/215/2`.

558 occurrences at `215/2`, `215/3`, `215/3/a`, `215/3/b`, `218/a`, `218/b`, `220`, `220/a`, `221/a`, `221/b`, `222/3`, `231/5`, `231/5.1/c`, `231/5.1/c`, `231/6`, `231/6.01`, `231/6.01`, `231/6.1/b`, `231/6.2`, `232/2`, `235/1`, `236/1`, `236/1/a`, `236/2/c`, `236/2/c`, `237/a`, `237/b`, `238/1`, `239/1`, `239/1/a`, `239/1/a`, `239/1/a`, `239/1/a/i`, `239/1/a/ii`, `239/1/a.1`, `239/2`, `239/2`, `239/2`, `239/2`, `239/2/a`, `239/2/b`, `239/2/c`, `239/2/c`, `239/2/continued`, `239/2/continued`, `239/2/continued`, `239/3`, `239/3`, `240`, `240.1/1`, `240.1/2`, `240.1/3`, `240.1/3`, `241/1`, `241/2`, `241/3`, `241/4`, `241/5`, `241/5.1`, `241.3/a`, `241.3/b`, `241.31/4/a`, `241.31/4/b`, `241.31/5/a`, `241.31/5/b`, `241.4/1`, `241.4/2`, `241.4/3`, `241.4/3/a`, `241.4/3/b`, `242/a`, `242/b`, `243/a`, `243/b`, `244/1`, `244/2`, `244/2`, `244/2/a`, `244/2/a`, `244/2/a/i`, `244/2/a/ii`, `244/3`, `244/3`, `244/3`, `244/3`, `244/3/a`, `244/3/b`, `244/3/c`, `244/3/c`, `244/3/continued`, `244/3/continued`, `244/3/continued`, `244/4`, `244/4`, `244.1/continued`, `244.2/1`, `244.2/3`, `244.2/3`, `244.2/3/a`, `244.2/3/a`, `244.2/3/a/i`, `244.2/3/a/ii`, `244.2/4`, `244.2/4`, `244.2/4`, `244.2/4`, `244.2/4/a`, `244.2/4/b`, `244.2/4/c`, `244.2/4/c`, `244.2/4/continued`, `244.2/4/continued`, `244.2/4/continued`, `244.2/5`, `244.2/5`, `245/1/a`, `245/1/b`, `245/1/b`, `246`, `246/continued`, `247/1`, `247/1`, `247/2`, `247/2/a`, `247/2/b`, `247/3`, `247/3`, `247/3/a`, `247/3/b`, `247/4`, `247/4`, `247/4`, `247/5`, `247/5`, `248`, `262`, `262`, `263/3/b`, `263/3/c`, `263.1/1`, `263.1/1`, `263.1/1/a`, `263.1/1/b`, `263.1/2/a`, `263.1/2/b`, `263.1/3`, `263.1/3/a`, `263.1/3/b`, `263.1/3/c`, `263.1/3/d`, `263.1/4`, `263.1/4`, `264/1`, `264/3`, `264/3/a`, `264/3/b`, `264/4`, `264/4`, `264.1/1`, `264.1/2`, `264.1/2/a`, `264.1/2/b`, `264.1/3`, `264.1/3/a`, `264.1/3/b`, `266/a`, `266/b`, `267`, `267`, `268/2`, `269/a`, `269/b`, `269.01/1`, `269.01/1`, `269.01/1`, `269.1/1`, `269.1/4`, `270/1`, `270/2`, `270/2/a`, `270/2/b`, `270.01/1`, `270.01/2`, `270.01/2/a`, `270.01/2/b`, `270.02`, `270.03`, `270.03`, `270.1/1`, `270.1/3`, `270.1/3/a`, `270.1/3/b`, `271/a`, `271/b`, `272/1`, `272/1/d`, `272/2`, `272/2`, `272/2/a`, `272/2/a`, `272/2/a`, `272/2/a/i`, `272/2/a/ii`, `272/2/a.1`, `272/3`, `272/3`, `272/3`, `272/3`, `272/3/a`, `272/3/b`, `272/3/c`, `272/3/c`, `272/3/continued`, `272/3/continued`, `272/3/continued`, `272/4`, `272/4`, `273/2`, `273/2/a`, `273/2/a`, `273/2/a`, `273/2/a/i`, `273/2/a/ii`, `273/2/a.1`, `273/3`, `273/3`, `273/3`, `273/3`, `273/3/a`, `273/3/b`, `273/3/c`, `273/3/c`, `273/3/continued`, `273/3/continued`, `273/3/continued`, `273/4`, `273/4`, `273.3/1/a`, `273.3/1/b`, `273.3/1/c`, `273.3/1/d`, `273.3/1/d`, `273.3/2/a`, `273.3/2/b`, `274`, `275`, `276/1`, `276/1`, `276/2`, `276/3/b`, `276.03/2`, `276.07/2`, `276.11/2`, `277`, `278`, `278.1/def/record`, `278.11/1`, `278.11/1`, `278.11/1`, `278.11/1/a`, `278.11/1/a`, `278.11/1/b`, `278.11/1/b`, `278.18/2`, `278.2/1`, `278.2/1`, `278.2/1`, `278.2/1/a`, `278.2/1/a`, `278.2/1/b`, `278.2/1/b`, `278.27/2`, `278.29/1`, `278.29/1`, `278.29/1`, `278.29/1/a`, `278.29/1/a`, `278.29/1/b`, `278.29/1/b`, `278.29/3/b`, `278.32/2`, `278.36/2`, `278.98/1`, `278.98/2`, `278.98/2`, `279/1`, `279/1.1`, `279/1.1`, `279/1.1/a`, `279/1.1/a`, `279/1.1/a`, `279/1.1/a/i`, `279/1.1/a/ii`, `279/1.1/a.1`, `279/1.1/a.2`, `279/1.2`, `279/1.2`, `279/1.2`, `279/1.2`, `279/1.2/a`, `279/1.2/b`, `279/1.2/c`, `279/1.2/c`, `279/1.2/continued`, `279/1.2/continued`, `279/1.2/continued`, `279/1.3`, `279/1.3`, `279/2/a`, `279/2/b`, `279.01/1`, `279.01/1/a`, `279.011/1`, `279.011/1/a`, `279.02/1`, `279.02/1/a`, `279.02/1/b`, `279.02/2`, `279.02/2`, `279.03/1`, `279.03/1/a`, `279.03/1/b`, `279.03/2`, `279.03/2`, `279.1/2`, `279.1/2/a`, `279.1/2/a`, `279.1/2/a`, `279.1/2/a/i`, `279.1/2/a/ii`, `279.1/2/a.1`, `279.1/2.1`, `279.1/2.1`, `279.1/2.1`, `279.1/2.1`, `279.1/2.1/a`, `279.1/2.1/b`, `279.1/2.1/c`, `279.1/2.1/c`, `279.1/2.1/continued`, `279.1/2.1/continued`, `279.1/2.1/continued`, `279.1/2.2`, `279.1/2.2`, `280/1/a`, `280/1/b`, `281/a`, `281/b`, `282/1/a`, `282/1/b`, `282/2`, `282/2`, `282/2`, `282/2`, `283/1/a`, `283/1/b`, `284`, `285`, `285`, `286`, `286.1/1/a`, `286.1/1/a/i`, `286.1/1/a/i/A`, `286.1/1/a/i/B`, `286.1/1/a/ii/A`, `286.1/1/a/ii/B`, `286.1/1/b`, `286.1/1/b/i/A`, `286.1/1/b/i/B`, `286.1/1/b/ii/A`, `286.1/1/b/ii/B`, `286.1/2`, `286.1/2/a`, `286.1/2/b`, `286.1/3`, `286.1/3`, `286.1/3`, `286.1/3`, `286.1/3/a`, `286.1/3/b`, `286.1/4`, `286.1/4`, `286.1/4`, `286.1/4`, `286.2/1`, `286.2/1/a`, `286.2/1/b`, `286.2/2`, `286.2/2`, `286.2/5`, `286.2/5/d`, `286.2/6`, `286.3/1`, `286.3/1`, `286.3/2`, `286.3/2`, `286.4/a`, `286.4/b`, `286.5/1/a`, `286.5/1/b`, `286.5/2`, `286.5/2`, `286.5/2`, `290/3`, `291/1/a`, `291/1/b`, `292/1/a`, `292/1/b`, `292/2`, `293/1`, `293/1`, `293/2`, `293.1/a`, `293.1/b`, `293.2/a`, `293.2/b`, `294`, `294`, `295/a`, `295/b`, `300/a`, `300/b`, `301/a`, `301/b`, `302/1`, `302/2`, `302/3`, `302/3/a`, `302/3/b`, `318/1`, `319/1/a`, `319/1/b`, `319/2/a`, `319/2/b`, `319/2.1/a`, `319/2.1/b`, `319/2.2`, `319/2.3`, `319/2.3/a`, `319/2.3/b`, `319/3`, `319/3.1`, `319/3.2`, `319/4`, `319/4`, `319/6.1`, `320/8/def/hate-propaganda`, `320.1001/1`, `320.1001/1`, `320.1001/1`, `320.1001/1/a`, `320.1001/1/b`, `320.1001/3`, `320.1001/4`, `320.1001/5`, `320.1001/5/a`, `320.1001/5/b`, `320.1001/5/c`, `320.1001/5/d`, `320.1001/6`, `320.1001/6`, `320.102/a`, `320.102/b`, `320.103/a`, `320.103/b`, `320.104/a`, `320.104/b`, `320.13/1`, `320.13/2`, `320.13/3`, `320.14/1`, `320.14/2`, `320.14/2`, `320.14/3`, `320.14/3`, `320.14/4`, `320.14/5`, `320.14/6`, `320.14/7`, `320.15/1`, `320.15/2`, `320.15/2`, `320.15/3`, `320.15/3`, `320.15/4`, `320.15/4`, `320.16/1`, `320.16/2`, `320.16/2`, `320.16/2`, `320.16/3`, `320.16/3`, `320.16/3`, `320.17`, `320.18/1`, `320.18/2`, `320.19/1`, `320.19/1/a`, `320.19/1/a/i`, `320.19/1/a/ii`, `320.19/1/a/iii`, `320.19/1/b`, `320.19/1/b/i`, `320.19/1/b/ii`, `320.19/1/b/iii`, `320.19/2`, `320.19/3`, `320.19/3`, `320.19/4`, `320.19/4`, `320.19/5`, `320.19/5/a`, `320.19/5/b`, `320.2`, `320.2/a`, `320.2/a/i`, `320.2/a/ii`, `320.2/a/iii`, `320.2/b`, `320.21`, `320.21/a`, `320.21/b`, `320.21/c`, `320.22`, `320.22/a`, `320.22/e`, `320.23/1`, `320.24/1`, `320.24/1`, `320.24/2/a`, `320.24/2/b`, `320.24/2/c`, `320.24/3`, `320.24/3`, `320.24/4`, `320.24/4`, `320.24/5/a`, `320.24/5/b`, `320.24/9`, `320.24/10/a`, `320.24/10/b`, `320.24/10/c`, `320.25/1`, `320.26`, `320.26`, `320.26`, `320.26`, `320.26`, `320.26/a`, `320.26/b`, `320.28/1`, `320.28/2`, `320.31/10`, `320.32/6`, `320.34/1`, `320.35`, `320.36/4`, `320.37/1`. The Code defines “offence” at `183/def/offence` (scope: Part VI); `715.3/1/def/offence` (scope: Part XXII.1); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…Every person commits an offence who, being under a legal duty within the meaning …” / “…Every one who commits an offence under subsection (2)…” / “…is guilty of an indictable offence and liable to imprisonment for a term not exceedi…” / “…is guilty of an offence punishable on summary conviction.…” / …

## M3-F285 — “office” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/278.16/4/d`.

4 occurrences at `278.16/4/d`, `278.25/4/d`, `302/1/b`, `302/2`. The Code defines “office” at `118/def/office` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ecord or therapeutic record be viewed only at the offices of the court;…” / “…ecord or therapeutic record be viewed only at the offices of the court;…” / “…n or procure for another person an appointment or office of profit or trust,…” / “…xtorted or to confer or procure an appointment or office of profit or trust, publishes or threatens to pub…”

## M3-F286 — “official” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/291/2`.

4 occurrences at `291/2`, `320.32/1`, `320.32/6`, `320.33`. The Code defines “official” at `118/def/official` (scope: Part IV); `269.1/2/def/official` (scope: `269.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…hich it relates without proof of the signature or official character of the person by whom it purports to be…” / “…certificate without proof of the signature or the official character of the person who signed the certificat…” / “…alleged in them without proof of the signature or official character of the person who signed them:…” / “…in the document without proof of the signature or official character of the person who signed it.…”

## M3-F287 — “place” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/214/def/form-of-marriage/a`.

19 occurrences at `214/def/form-of-marriage/a`, `214/def/form-of-marriage/b`, `214/def/form-of-marriage/b`, `247/1/a`, `247/1/b`, `247/1/b`, `247/3`, `247/4`, `248`, `264/2/a`, `264/2/a`, `264/2/c`, `273.1/1.1`, `278.16/4/f`, `278.25/4/f`, `290/3`, `308/d`, `319/7/def/public-place`, `320/4`. The Code defines “place” at `98/2` (scope: `98`); `197/1/def/place` (scope: Part VII); `244.2/2` (scope: `244.2/1/a`); `286.1/5` (scope: `286.1`); `348/3` (scope: `348`, `351`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…by the law of the place where it was celebrated, or…” / “…by the law of the place where an accused is tried, notwithstanding that i…” / “…t it is not recognized as valid by the law of the place where it was celebrated; (formalité de mariage)…” / “…sets or places a trap, device or other thing that is likely to c…” / …

## M3-F288 — “police officer” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/231/4/a`.

1 occurrence at `231/4/a`. The Code defines “police officer” at `183/def/police-officer` (scope: Part VI); `462.48/17` (scope: `462.48`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…a police officer, police constable, constable, sheriff, deputy she…”

## M3-F289 — “prescribed” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/235/2`.

8 occurrences at `235/2`, `241/5`, `320.11/def/evaluating-officer`, `320.14/1/c`, `320.14/1/d`, `320.14/4`, `320.14/4`, `320.27/1/a`. The Code defines “prescribed” at `84/1/def/prescribed` (scope: Part III); `672.1/1/def/prescribed` (scope: Part XX.1); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…Part XXIII, the sentence of imprisonment for life prescribed by this section is a minimum punishment.…” / “…rson to self-administer a substance that has been prescribed for that other person as part of the provision of…” / “… means a peace officer who has the qualifications prescribed by regulation that are required in order to act a…” / “…the blood drug concentration for the drug that is prescribed by regulation; or…” / …

## M3-F290 — “prohibition order” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/320.23/2`.

10 occurrences at `320.23/2`, `320.24/5.1`, `320.24/6`, `320.24/7`, `320.24/8`, `320.24/9`, `320.24/9`, `320.25/1`, `320.25/3`, `320.25/3`. The Code defines “prohibition order” at `84/1/def/prohibition-order` (scope: Part III); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…imum punishment under section 320.19 or to make a prohibition order under section 320.24, but it shall not direct a d…” / “…Subject to subsection (9), a prohibition order takes effect on the day that it is made.…” / “…A court that makes a prohibition order under this section shall cause the order to be re…” / “…ubsection (6) does not affect the validity of the prohibition order.…” / …

## M3-F291 — “public place” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/320.22/b`.

2 occurrences at `320.22/b`, `320.24/8`. The Code defines “public place” at `150/def/public-place` (scope: Part V); `197/1/def/public-place` (scope: Part VII); `213/2` (scope: `213`); `286.1/5` (scope: `286.1`); `319/7/def/public-place` (scope: `319`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…speed, on a street, road or highway or in another public place;…” / “…tion on a street, road or highway or in any other public place.…”

## M3-F292 — “record” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/276.02/5`.

8 occurrences at `276.02/5`, `276.06/8`, `278.1/def/record`, `278.1/def/record`, `278.1/def/record`, `278.1/def/record`, `278.1/def/therapeutic-record`, `278.98/3`. The Code defines “record” at `278.1/def/record` (scope: `278.11`, `278.12`, `278.13`, `278.14`, `278.15`, `278.16`, `278.17`, `278.18`, `278.19`, `278.2`, `278.21`, `278.22`, `278.23`, `278.24`, `278.25`, `278.26`, `278.27`, `278.28`, `278.29`, `278.3`, `278.31`, `278.32`, `278.33`, `278.34`, `278.35`, `278.36`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. One occurrence lies in the defining provision itself, outside the scope that provision states for its own definition. Contexts: “…vided under subsection (4) must be entered in the record of the proceedings or, if the proceedings are not…” / “…vided under subsection (7) must be entered in the record of the proceedings or, if the proceedings are not…” / “…record means any form of record that contains personal information for which ther…” / “…ment, child welfare, adoption and social services records, personal journals and diaries, and any record co…” / …

## M3-F293 — “report” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/297`.

6 occurrences at `297`, `307/1`, `307/2`, `307/2`, `308`, `308/b`. The Code defines “report” at `107/3` (scope: `107`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…eriodical containing public news, intelligence or reports of events, or any remarks or observations thereon…” / “… faith, for the information of the public, a fair report of the proceedings of the Senate or House of Comm…” / “…ection does not apply to a person who publishes a report of evidence taken or offered in any proceeding be…” / “…ting to any matter of marriage or divorce, if the report is published without authority from or leave of t…” / …

## M3-F294 — “sell” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/303/3`.

3 occurrences at `303/3`, `304/1`, `304/2`. The Code defines “sell” at `183/def/sell` (scope: Part VI); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…publish a defamatory libel by reason only that he sells a number or part of a newspaper that contains a d…” / “…publish a defamatory libel by reason only that he sells a book, magazine, pamphlet or other thing, other …” / “…Where a servant, in the course of his employment, sells a book, magazine, pamphlet or other thing, other …”

## M3-F295 — “sexual activity” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/273.1/1`.

7 occurrences at `273.1/1`, `273.1/1.1`, `273.1/2/e`, `276.1/5`, `276.1/6`, `278.12/4/h`, `278.21/4/h`. The Code defines “sexual activity” at `276/4` (scope: `276`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ary agreement of the complainant to engage in the sexual activity in question.…” / “…Consent must be present at the time the sexual activity in question takes place.…” / “…the complainant, having consented to engage in sexual activity, expresses, by words or conduct, a lack of agreem…” / “…udge or justice is satisfied that the evidence of sexual activity is admissible under subsection 276(2), taking int…” / …

## M3-F296 — “statement” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/269.1/2/def/torture/a/i`.

9 occurrences at `269.1/2/def/torture/a/i`, `269.1/4`, `269.1/4`, `276.06/3`, `278.12/4/d`, `278.21/4/d`, `319/6`, `320.31/9`, `320.31/9`. The Code defines “statement” at `107/3` (scope: `107`); `118/def/evidence` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…he person or from a third person information or a statement,…” / “…dings over which Parliament has jurisdiction, any statement obtained as a result of the commission of an offe…” / “…missible in evidence, except as evidence that the statement was so obtained.…” / “… from any preliminary inquiry or any sworn police statement.…” / …

## M3-F297 — “third party” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/231/5/c`.

2 occurrences at `231/5/c`, `265/2`. The Code defines “third party” at `278.11/2` (scope: `278.11/1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…n 272 (sexual assault with a weapon, threats to a third party or causing bodily harm);…” / “…sault, sexual assault with a weapon, threats to a third party or causing bodily harm and aggravated sexual assa…”

## M3-F298 — “transfer” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/279.01/1`.

2 occurrences at `279.01/1`, `279.011/1`. The Code defines “transfer” at `84/1/def/transfer` (scope: Part III); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…Every person who recruits, transports, transfers, receives, holds, conceals or harbours a person, …” / “…Every person who recruits, transports, transfers, receives, holds, conceals or harbours a person u…”

## M3-F299 — “vehicle” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/244.2/2`.

1 occurrence at `244.2/2`. The Code defines “vehicle” at `269.01/2/def/vehicle` (scope: `269.01`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…— or any motor vehicle, vessel, aircraft, railway vehicle, container or trailer.…”

## M3-F300 — “witness” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/241.2/3/c`.

72 occurrences at `241.2/3/c`, `241.2/3.1/c`, `241.2/5`, `241.2/5.1`, `276.02/2`, `276.03/1.1/b`, `276.03/1.1/b`, `276.03/1.1/c`, `276.03/1.1/c`, `276.06/6`, `276.07/1.1/b`, `276.07/1.1/b`, `276.07/1.1/c`, `276.07/1.1/c`, `276.11/1.1/b`, `276.11/1.1/b`, `276.11/1.1/c`, `276.11/1.1/c`, `278.11/1`, `278.12/3/b`, `278.12/4`, `278.12/4/b`, `278.12/4/d`, `278.12/4/e`, `278.12/4/f`, `278.12/4/f`, `278.12/5`, `278.13/2`, `278.13/2`, `278.14/1/b`, `278.14/2`, `278.16/1`, `278.16/3`, `278.16/4`, `278.18/1.1/b`, `278.18/1.1/b`, `278.18/1.1/c`, `278.18/1.1/c`, `278.2/1`, `278.2/2/b`, `278.21/3/b`, `278.21/4`, `278.21/4/b`, `278.21/4/d`, `278.21/4/e`, `278.21/4/f`, `278.21/4/f`, `278.21/5`, `278.22/2`, `278.22/2`, `278.23/1/b`, `278.23/2`, `278.25/1`, `278.25/3`, `278.25/4`, `278.27/1.1/b`, `278.27/1.1/b`, `278.27/1.1/c`, `278.27/1.1/c`, `278.31/2`, `278.32/1.1/b`, `278.32/1.1/b`, `278.32/1.1/c`, `278.32/1.1/c`, `278.35/1`, `278.35/8`, `278.36/1.1/b`, `278.36/1.1/b`, `278.36/1.1/c`, `278.36/1.1/c`, `292/2`, `292/2`. The Code defines “witness” at `118/def/witness` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…rson under subsection (4) — before an independent witness who then also signed and dated the request;…” / “…rson under subsection (4) — before an independent witness who then also signed and dated the request;…” / “…al assist­ance in dying may act as an independent witness, except if they…” / “…ce in dying is permitted to act as an independent witness, except for…” / …

## M3-F301 — “young person” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/284`.

5 occurrences at `284`, `284`, `285`, `285`, `286`. The Code defines “young person” at `153/2` (scope: `153`); `169.1/5` (scope: `169.1`); `487.04/def/young-person` (scope: `487.04`, `487.05`, `487.051`, `487.052`, `487.053`, `487.054`, `487.055`, `487.0551`, `487.0552`, `487.056`, `487.057`, `487.058`, `487.06`, `487.07`, `487.071`, `487.08`, `487.09`, `487.091`, `487.0911`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ealing, detaining, receiving or harbouring of any young person was done with the consent of the parent, guardian…” / “…ing the lawful possession, care or charge of that young person.…” / “…ealing, detaining, receiving or harbouring of any young person was necessary to protect the young person from da…” / “… of any young person was necessary to protect the young person from danger of imminent harm or if the person cha…” / …

## M3-F302 — Terms the Code defines only for other Parts, used in tranche 4

**Kind:** used-but-undefined (catalogue).
**Provision:** `CriminalCode/part/VIII`.

29 surface forms occur in tranche 4 text (556 occurrences) that the Code defines only in provisions whose stated scope does not reach tranche 4. In tranche 4 they bear their ordinary meaning; the list is a catalogue of shared vocabulary, not a claim of error. Occurrence sites are in `data/m3/tranche4/definitions.json`.

| Surface | tranche 4 occurrences | Defined at (division) |
|---|---|---|
| Minister | 4 | `672.68/1` (XX.1), `696.7/def/minister` (XXI.2) |
| accused | 148 | `493/def/accused` (XVI), `672.1/1/def/accused` (XX.1), `716/def/accused` (XXIII) |
| applicants | 8 | `696.7/def/applicant` (XXI.2) |
| assessment | 4 | `672.1/1/def/assessment` (XX.1) |
| assessments | 5 | `672.1/1/def/assessment` (XX.1) |
| change | 3 | `732.1/1/def/change` (XXIII), `742/def/change` (XXIII) |
| company | 2 | `400/2` (X) |
| costs | 2 | `809/5` (XXVII) |
| custodian | 4 | `488.1/1/def/custodian` (XV) |
| disposition | 1 | `672.1/1/def/disposition` (XX.1) |
| fine | 19 | `716/def/fine` (XXIII) |
| function | 1 | `342.1/2/def/function` (IX) |
| functions | 2 | `342.1/2/def/function` (IX) |
| goods | 2 | `379` (X) |
| information | 70 | `785/def/information` (XXVII) |
| interest | 14 | `347.1/1/def/interest` (IX), `347/2/def/interest` (IX) |
| interests | 27 | `347.1/1/def/interest` (IX), `347/2/def/interest` (IX) |
| officer | 3 | `488.01/1/def/officer` (XV), `488.1/1/def/officer` (XV) |
| order | 77 | `462.371/1` (XII.2), `785/def/order` (XXVII) |
| orders | 16 | `462.371/1` (XII.2), `785/def/order` (XXVII) |
| parties | 3 | `672.1/1/def/party` (XX.1) |
| party | 8 | `672.1/1/def/party` (XX.1) |
| proceedings | 61 | `785/def/proceedings` (XXVII) |
| sentence | 21 | `673/def/sentence` (XXI), `785/def/sentence` (XXVII) |
| sentences | 3 | `673/def/sentence` (XXI), `785/def/sentence` (XXVII) |
| sexual offences | 5 | `487.055/3` (XV) |
| trial | 35 | `785/def/trial` (XXVII) |
| utters | 2 | `448/def/utter` (XII) |
| warrant | 6 | `493/def/warrant` (XVI) |

## M3-F303 — Homonym definitions: “counsel” (noun, s. 2) and “counsel” (verb, s. 22(3))

**Kind:** ambiguous use (reported, not decided).
**Provision:** `CriminalCode/22/3`.

Both definitions at `2/def/counsel` and `22/3` apply to the whole Act. The verb forms (counsels, counselled, counselling) belong to s. 22(3) alone, but the bare form “counsel” is both, so 10 uses resolve to two term nodes of different meaning: `276.02/3` “…ing of their right to be represented by counsel.…”; `276.1/7` “…nant has the right to be represented by counsel.…”; `278.13/3` “…ing of their right to be represented by counsel.…”; `278.16/4/c` “…that the accused and counsel for the accused not disclose the conten…”; `278.22/3` “…ing of their right to be represented by counsel.…”; `278.25/4/c` “…that the accused and counsel for the accused not disclose the conten…”; `278.31/3` “…ing of their right to be represented by counsel.…”; `278.35/8` “…ness has the right to be represented by counsel.…”; `283/2` “… the consent of the Attorney General or counsel instructed by him for that purpose.…”; `286.2/4/d` “…the benefit is derived, if they did not counsel or encourage that person to provide sex…”. In `286.2/4/d` the word is the verb (“did not counsel or encourage”); in the others grammar suggests the noun, but choosing is interpretation and is left to the reader.

## M3-F304 — Two local definitions of “guardian”: section 214 (for Part VIII) and subsection 280(2) (for sections 280 to 283)

**Kind:** ambiguous use (reported, not decided).
**Provision:** `CriminalCode/280/2`.

Section 214 defines “guardian” for the purposes of Part VIII (“guardian includes a person who has in law or in fact the custody or control of a child”), and subsection 280(2) defines it again for the purposes of sections 280 to 283 (“guardian includes any person who has in law or in fact the custody or control of another person”). Both stated scopes are local, and the resolution rule displaces an Act-wide definition by a local one without ranking two local scopes, so 7 uses in sections 280 to 283 resolve to two term nodes of different meaning: `280/1` “…f and against the will of the parent or guardian of that person or of any other person w…”; `281` “…Every person who, not being the parent, guardian or person having the lawful care or cha…”; `281` “…rson with intent to deprive a parent or guardian, or any other person who has the lawful…”; `282/1` “…Every one who, being the parent, guardian or person having the lawful care or cha…”; `282/1` “…ada, with intent to deprive a parent or guardian, or any other person who has the lawful…”; `283/1` “…Everyone who, being the parent, guardian or person having the lawful care or cha…”; `283/1` “…hild , with intent to deprive a parent, guardian or any other person who has the lawful …”. The section-list definition is the narrower one, but ranking a section scope above a Part scope would refine the stated rule; that is left to the reader, and the uses are reported, not decided.

## M3-F305 — Terms followed by a pointer to a unit that defines them nowhere

**Kind:** unmatched pointer (reported, not decided).
**Provision:** `CriminalCode/215/2`.

3 tranche-4 uses are followed by an explicit pointer (“as defined in”, “within the meaning of”) whose target the definition index does not read as a definition of that term, so the use resolves to no term node: `215/2` “duty” — within the meaning of subsection (1) (target: 215/1); `231/5.1/b` “victim” — within the meaning of section 279.04 (target: 279.04); `236/2/b` “victim” — within the meaning of section 279.04 (target: 279.04). Each pointer is recorded with its targets and is never redirected to a definition the text does not name. The pointer of “duty” in subsection 215(2) (“a legal duty within the meaning of subsection (1)”) names a unit that uses the word and defines nothing; the pointer of “victim” in paragraphs 231(5.1)(b) and 236(2)(b) names section 279.04, which states when a person exploits another and defines no victim. Section 2 defines “victim” for the whole Act; whether these pointers narrow that meaning is interpretation and is left to the reader.

## M3-F306 — Definitions whose own text uses the defined term

**Kind:** self-use (catalogue).
**Provision:** `CriminalCode/2`.

6 uses lie inside a definition of the term that governs them. The mechanical resolution is circular there; the word in the definiens bears its ordinary sense, which is interpretation.

| Definition text | Surface | Context |
|---|---|---|
| `219/2` | duty | …of this section, duty means a duty imposed by law.… |
| `241.1/def/nurse-practitioner` | nurse practitioner | … is entitled to practise as a nurse practitioner — or under an equivalent desi… |
| `269.01/2/def/vehicle` | vehicle | …e includes a bus, paratransit vehicle, licensed taxi cab, train, su… |
| `319/7/def/communicating` | communicating | …communicating includes communicating by telephone, broadcasting or… |
| `320/8/def/judge` | judge | …judge means a judge of a court. (juge)… |
| `320.11/def/evaluating-officer` | evaluating officer | …equired in order to act as an evaluating officer. (agent évaluateur)… |

## M3-F307 — Definitions naming a different number of terms in the two versions

**Kind:** bilingual definition asymmetry (catalogue).
**Provision:** `CriminalCode/2`.

At these tranche-4 definition sites the versions name different numbers of terms (the French often gives two equivalents for one English term), or only one version has a term node at the site (the one-language finding lists those). Term nodes are kept per language; pairing is by site.

| Site | English terms | French terms |
|---|---|---|
| `214/def/aircraft` | aircraft | — |
| `214/def/fr-aeronef` | — | aéronef |
| `214/def/fr-bateau` | — | bateau |
| `214/def/fr-conduire` | — | conduire |
| `214/def/operate` | operate | — |
| `214/def/vessel` | vessel | — |
| `273.1/1` | consent | — |

## M3-F308 — Tranche-4 definition sites with a term node in one language only

**Kind:** bilingual definition asymmetry.
**Provision:** `CriminalCode/214/def/aircraft`.

At these tranche-4 definition sites only one language has a term node. Where the other version has the unit but the definition index does not recognize its lead-in, nothing is inferred: the asymmetry is recorded, and term nodes stay per language.

| Site | Language | Terms | The other version |
|---|---|---|---|
| `214/def/aircraft` | English | “aircraft” | the consolidation has no French unit at this path; the French version’s repealed definitions under `214/def` are keyed `214/def/child`, `214/def/fr-aeronef`, `214/def/fr-bateau`, `214/def/fr-conduire` |
| `214/def/operate` | English | “operate” | the consolidation has no French unit at this path; the French version’s repealed definitions under `214/def` are keyed `214/def/child`, `214/def/fr-aeronef`, `214/def/fr-bateau`, `214/def/fr-conduire` |
| `214/def/vessel` | English | “vessel” | the consolidation has no French unit at this path; the French version’s repealed definitions under `214/def` are keyed `214/def/child`, `214/def/fr-aeronef`, `214/def/fr-bateau`, `214/def/fr-conduire` |
| `273.1/1` | English | “consent” | the French unit exists, but the definition index records no terms for it (“Sous réserve du paragraphe (2) et du paragraphe 265(3), le consentement consiste, pour l’application des artic…”) |
| `214/def/fr-aeronef` | French | “aéronef” | the consolidation has no English unit at this path; the English version’s repealed definitions under `214/def` are keyed `214/def/aircraft`, `214/def/child`, `214/def/operate`, `214/def/vessel` |
| `214/def/fr-bateau` | French | “bateau” | the consolidation has no English unit at this path; the English version’s repealed definitions under `214/def` are keyed `214/def/aircraft`, `214/def/child`, `214/def/operate`, `214/def/vessel` |
| `214/def/fr-conduire` | French | “conduire” | the consolidation has no English unit at this path; the English version’s repealed definitions under `214/def` are keyed `214/def/aircraft`, `214/def/child`, `214/def/operate`, `214/def/vessel` |

<!-- end of generated M3 tranche-4 findings -->

<!-- M3 tranche-5 findings: generated by tools/m3_faults.py; do not edit by hand -->

## M3 tranche-5 findings (Criminal Code)

M3 tranche 5 adds **110 findings** (M3-F309–M3-F418), generated from `data/m3/tranche5/`: the nodes, citations and definition graph of Parts IX, X, XI, XII, XII.1, XII.2 and XIII over the joined catalogue. They are catalogue observations about the pinned consolidation and its encoding, not conclusions about the validity or meaning of any provision.

## M3-F309 — Section 462.33: “paragraph 462.43(a)” names no unit of the consolidation

**Kind:** unresolved citation (source defect; nothing guessed).
**Provision:** `CriminalCode/462.33/10/a`.

EN “paragraph 462.43(a)”; FR “alinéa 462.43a)”. In both versions section 462.43 is divided into subsections, and the only paragraph (a) in it is `462.43/1/a`: the citation leaves the subsection out. It is not completed here: in each language it is recorded as unresolved with its reason and is never given a Code witness.

## M3-F310 — Citations of repealed text from `429/2`

**Kind:** reference to repealed text.
**Provision:** `CriminalCode/429/2`.

EN “sections 430 to 446”; FR “articles 430 à 446”. The census records each target below as repealed in the pinned consolidation, while the citing provision is in force and still lists it. Internal edges are kept with the target status recorded (`internal_repealed_targets_exact`); forward edges are kept as typed forward references with the target status recorded, not dropped.

| Target | Status | Division | Built by tranche | Edge |
|---|---|---|---|---|
| `444` | repealed | XI | 5 | internal |

## M3-F311 — Section 333.2: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/333.2`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `333.2/1` (subsection): “subsection (1) or (2)” | `333.2/3`, `333.2/4`, `333.2/5` | `333.2/3`, `333.2/4` |
| `333.2/2` (subsection): “subsection (1) or (2)” | `333.2/3`, `333.2/4`, `333.2/5` | `333.2/3`, `333.2/4` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F312 — Section 342.01: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/342.01`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `342.01/1` (subsection): “subsection (1)” | `342.01/2`, `342.01/3` | `342.01/2` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F313 — Section 342.2: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/342.2`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `342.2/1` (subsection): “subsection (1)” | `342.2/2`, `342.2/3` | `342.2/2` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F314 — Section 353: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/353`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `353/1/a` (paragraph): “paragraph (1)(a) or (b)” | `353/2`, `353/2.1` | `353/2` |
| `353/1/b` (paragraph): “paragraph (1)(a) or (b)”, “paragraph (1)(b)” | `353/2`, `353/2.1`, `353/3/a` | `353/2`, `353/3/a` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F315 — Section 354: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/354`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `354/1` (subsection): “subsection (1)” | `354/2`, `354/4` | `354/2` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F316 — Section 368: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/368`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `368/1/a` (paragraph): “paragraph (a) or (b)”, “paragraphs (a) to (c)” | `368/1/c`, `368/1/d` | `368/1/b`, `368/1/c`, `368/1/d` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F317 — Section 394.1: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/394.1`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `394` (section): “section 394” | `394.1/1`, `394.1/2` ×2 | `394.1/1`, `394.1/2` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F318 — Section 395: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/395`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `395/1` (subsection): “subsection (1)” | `395/1.1`, `395/2` | `395/2` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F319 — Section 425.1: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/425.1`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `425.1/1/a` (paragraph): “paragraph (a)” | `425.1/1/b` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F320 — Section 462.3: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/462.3`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `462.3/1/def/designated-offence/a` (paragraph): “paragraph (a)” | `462.3/1/def/designated-offence/b` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F321 — Section 462.33: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/462.33`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `462.33/1` (subsection): “subsection (1)” | `462.33/2`, `462.33/3`, `462.33/3.01` | — |
| `462.33/2` (subsection): “subsection (2)” | `462.33/1` | — |
| `462.33/3` (subsection): “subsection (3)” | `462.33/1`, `462.33/10`, `462.33/11`, `462.33/2`, `462.33/4`, `462.33/5`, `462.33/6`, `462.33/8`, `462.33/9` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written. The English text does not name the order consistently: subsection (3.01) begins “A restraint order issued under subsection (1)”, but subsection (1) provides for the application, and subsections (1), (8), (9) and (10) place the order under subsection (3). The French of subsection (3.01) cites no subsection. The English citation is recorded as printed.

## M3-F322 — Section 462.331: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/462.331`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `462.331/1/a` (paragraph): “paragraph (a)” | `462.331/1/b` | — |
| `462.331/1` (subsection): “subsection (1)” | `462.331/2`, `462.331/3` | `462.331/2` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F323 — Section 462.34: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/462.34`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `462.34/1/a` (paragraph): “paragraph (1)(a)” | `462.34/2`, `462.34/4` | — |
| `462.34/1/b` (paragraph): “paragraph (1)(b)” | `462.34/3` | — |
| `462.34/2/b` (paragraph): “paragraph (2)(b)” | `462.34/4` | — |
| `462.34/1` (subsection): “paragraphe (1)” | — | `462.34/2`, `462.34/3`, `462.34/4` |
| `462.34/2` (subsection): “paragraphe (2)” | — | `462.34/4` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F324 — Section 462.37: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/462.37`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `462.37/1` (subsection): “subsection (1)”, “subsection (1) or (2.01)” | `462.37/2` ×2, `462.37/2.06`, `462.37/3` | `462.37/2`, `462.37/2.06` |
| `462.37/2.01` (subsection): “subsection (1) or (2.01)”, “subsection (2.01)” | `462.37/2.03`, `462.37/2.06`, `462.37/2.07`, `462.37/3` | `462.37/2.03`, `462.37/2.06`, `462.37/2.07` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F325 — Section 462.371: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/462.371`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `462.371/3` (subsection): “subsection (3) or (4)” | `462.371/5`, `462.371/6`, `462.371/7`, `462.371/8`, `462.371/9` | — |
| `462.371/4` (subsection): “subsection (3) or (4)” | `462.371/5`, `462.371/6`, `462.371/7`, `462.371/8`, `462.371/9` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F326 — Section 462.38: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/462.38`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `462.38/1` (subsection): “subsection (1)” | `462.38/2` | — |
| `462.38/2` (subsection): “subsection (2)” | `462.38/1` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F327 — Section 462.4: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/462.4`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `462.33` (section): “section 462.33” | `462.4/b`, `462.4/continued` | `462.4` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F328 — Section 462.41: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/462.41`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `462.41/3/a` (paragraph): “paragraph (a)” | `462.41/3/b`, `462.41/3/continued` | — |
| `462.41/2` (subsection): “subsection (2)” | `462.41/1` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F329 — Section 462.42: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/462.42`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `462.42/1/a` (paragraph): “paragraph (1)(a) or (b)”, “paragraph (a)” | `462.42/1/b`, `462.42/4` | — |
| `462.42/1/b` (paragraph): “paragraph (1)(a) or (b)” | `462.42/4` | — |
| `462.42/1` (subsection): “subsection (1)” | `462.42/2`, `462.42/3`, `462.42/4` | `462.42/2`, `462.42/4` |
| `462.42/4` (subsection): “subsection (4)” | `462.42/1`, `462.42/5`, `462.42/6` | `462.42/1`, `462.42/5` |
| `462.42/5` (subsection): “subsection (5)” | `462.42/6` | — |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F330 — Section 462.43: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/462.43`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `462.32` (section): “section 462.32 or 462.321” | `462.43/1`, `462.43/1/c` | `462.43/1` |
| `462.321` (section): “section 462.32 or 462.321” | `462.43/1`, `462.43/1/c` | `462.43/1` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F331 — Section 462.48: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/462.48`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `462.48/2/c` (paragraph): “paragraph (c)” | `462.48/2/b`, `462.48/2/d` | — |
| `462.48/1.1` (subsection): “subsection (1.1)” | `462.48/2`, `462.48/2/d`, `462.48/3` | `462.48/2/d` |
| `462.48/3` (subsection): “subsection (3)” | `462.48/1.1`, `462.48/14`, `462.48/15`, `462.48/16`, `462.48/4`, `462.48/5`, `462.48/6` | `462.48/1.1`, `462.48/14`, `462.48/15`, `462.48/5`, `462.48/6` |
| `462.48/7` (subsection): “subsection (7)” | `462.48/10`, `462.48/12`, `462.48/13`, `462.48/8`, `462.48/9` | `462.48/10`, `462.48/12`, `462.48/9` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F332 — Section 467.13: citations differ between the language versions

**Kind:** bilingual citation asymmetry.
**Provision:** `CriminalCode/467.13`.

The two versions of this section do not cite the same targets. Each row is a cited target with a different number of citations; the citing units are listed per version, each unit once per citation.

| Target | English citing units | French citing units |
|---|---|---|
| `467.13/1` (subsection): “subsection (1)” | `467.13/2`, `467.13/2/a` | `467.13/2` |

The citation graph differs between the authoritative versions at this point. Both edge sets are recorded as written.

## M3-F333 — Citations placed in different units in the two versions

**Kind:** bilingual citation placement.
**Provision:** `CriminalCode/465`.

Per section, both versions cite the same targets, but these citations sit in different units because the versions divide the text differently (see the unit-structure findings):

| Node | English only | French only |
|---|---|---|
| `465/6` | — | `465/5` |

## M3-F334 — Unit structure differs between the versions at `374/continued`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/374/continued`.

English only (continued text): `374/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F335 — Unit structure differs between the versions at `376/2`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/376/2`.

English only (continued text): `376/2/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F336 — Unit structure differs between the versions at `418/2`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/418/2`.

English only (continued text): `418/2/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F337 — Unit structure differs between the versions at `425/continued`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/425/continued`.

English only (continued text): `425/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F338 — Unit structure differs between the versions at `437/continued`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/437/continued`.

French only (continued text): `437/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F339 — Unit structure differs between the versions at `455/continued`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/455/continued`.

English only (continued text): `455/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F340 — Unit structure differs between the versions at `456/continued`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/456/continued`.

English only (continued text): `456/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F341 — Unit structure differs between the versions at `457/4`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/457/4`.

English only (paragraphs): `457/4/a`, `457/4/b`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F342 — Unit structure differs between the versions at `462.3/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/462.3/1`.

English only (definitions): `462.3/1/def/designated-substance-offence`, `462.3/1/def/enterprise-crime-offence`; French only (definition): `462.3/1/def/fr-infraction-de-criminalite-organisee`. Subsection 462.3(1) still prints definitions that are repealed. Those repealed by 2001, c. 32, s. 12 are two in English (“designated substance offence”, “enterprise crime offence”) and one in French (“infraction de criminalité organisée”). The French one names no English equivalent, so the source does not say which of the two it answers: the French node keeps an `fr-` key, and the three nodes are reported as one-language units above and kept as marked repealed nodes. “Designated drug offence” (repealed 1996, c. 19, s. 68) pairs, because one definition in each version carries that repeal citation.

## M3-F343 — Unit structure differs between the versions at `462.34/2`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/462.34/2`.

English only (paragraphs): `462.34/2/a`, `462.34/2/b`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F344 — Unit structure differs between the versions at `462.4/a`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/462.4/a`.

English only (paragraph): `462.4/a`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F345 — Unit structure differs between the versions at `462.4/b`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/462.4/b`.

English only (paragraph): `462.4/b`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F346 — Unit structure differs between the versions at `462.4/continued`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/462.4/continued`.

English only (continued text): `462.4/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F347 — Unit structure differs between the versions at `462.41/3`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/462.41/3`.

English only (paragraphs and continued text): `462.41/3/a`, `462.41/3/b`, `462.41/3/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F348 — Unit structure differs between the versions at `462.42/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/462.42/1`.

English only (paragraphs): `462.42/1/a`, `462.42/1/b`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F349 — Unit structure differs between the versions at `462.43/1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/462.43/1`.

English only (subparagraph): `462.43/1/c/iii`; French only (continued text): `462.43/1/c/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F350 — Unit structure differs between the versions at `462.48/1.1`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/462.48/1.1`.

English only (subparagraphs): `462.48/1.1/f/i`, `462.48/1.1/f/ii`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F351 — Unit structure differs between the versions at `462.48/12`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/462.48/12`.

English only (paragraphs): `462.48/12/a`, `462.48/12/b`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F352 — Unit structure differs between the versions at `462.48/3`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/462.48/3`.

English only (paragraphs and continued text): `462.48/3/c`, `462.48/3/continued2`, `462.48/3/d`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F353 — Unit structure differs between the versions at `465/6`

**Kind:** bilingual structure asymmetry.
**Provision:** `CriminalCode/465/6`.

English only (continued text): `465/6/continued`. The other version expresses the same content without these units (run-in text or a different division). Keys pair only where both versions have the unit; the asymmetry is recorded, not normalized.

## M3-F354 — tranche 5 definitions used nowhere in tranche 5

**Kind:** defined-but-unused (catalogue).
**Provision:** `CriminalCode/2`.

2 tranche-5 English term nodes govern no use in tranche 5 text. Each applies only within the scope its text states; the last columns count occurrences of their surface forms in the whole Code and within the stated scope. Both entries are repealed definitions of subsection 462.3(1), and neither term occurs anywhere else in the English text.

| Term | Definition | Status | Code occurrences | In scope |
|---|---|---|---|---|
| designated drug offence | `462.3/1/def/designated-drug-offence` | repealed | 0 | 0 |
| enterprise crime offence | `462.3/1/def/enterprise-crime-offence` | repealed | 0 | 0 |

## M3-F355 — “Canadian” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/339/6/def/coastal-waters-of-canada`.

6 occurrences at `339/6/def/coastal-waters-of-canada`, `347/4`, `380.1/1/b`, `457/2/b`, `457/2/c`, `457/4`. The Code defines “Canadian” at `83.01/1/def/canadian` (scope: Part II.1); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…harlotte Sound, all the Strait of Georgia and the Canadian waters of the Strait of Juan de Fuca; (eaux côtiè…” / “…er this section, a certificate of a Fellow of the Canadian Institute of Actuaries stating that they have cal…” / “…tential to adversely affect, the stability of the Canadian economy or financial system or any financial mark…” / “…the Royal Canadian Mounted Police or its members or employees when t…” / …

## M3-F356 — “Chief Justice” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/462.48/7`.

4 occurrences at `462.48/7`, `462.48/7`, `462.48/9`, `462.48/9`. The Code defines “Chief Justice” at `188/4` (scope: `188`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…cation, in accordance with subsection (8), by the Chief Justice of the Federal Court, or by such other judge of t…” / “…ourt, or by such other judge of that Court as the Chief Justice may designate to hear such applications.…” / “…de or within such greater or lesser period as the Chief Justice of the Federal Court, or such other judge of that…” / “…l Court, or such other judge of that Court as the Chief Justice may designate to hear such applications, consider…”

## M3-F357 — “abandon” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/446/1/b`.

1 occurrence at `446/1/b`. The Code defines “abandon” at `214/def/abandon` (scope: Part VIII); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…al or a bird wild by nature that is in captivity, abandons it in distress or wilfully neglects or fails to p…”

## M3-F358 — “agent” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/325`.

16 occurrences at `325`, `339/5`, `339/5`, `376/3/def/mark/c`, `385/1`, `386`, `389/1/a`, `394/2`, `394/3`, `394/4/a`, `394/4/b`, `422/2/b`, `425`, `425/c`, `430/6/b`, `431.2/1/def/explosive-or-other-lethal-device/b`. The Code defines “agent” at `426/4` (scope: `426`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…A factor or an agent does not commit theft by pledging or giving a lie…” / “…Where an accused or his servants or agents are in possession of lumber or lumbering equipmen…” / “… possession or into possession of his servants or agents is, in proceedings under subsection (1), on the a…” / “…any department, board, commission or agent established by a government mentioned in paragrap…” / …

## M3-F359 — “aircraft” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/348/3/c`.

1 occurrence at `348/3/c`. The Code defines “aircraft” at `214/def/aircraft` (scope: Part VIII, repealed); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…a railway vehicle, a vessel, an aircraft or a trailer; or…”

## M3-F360 — “association” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/333.1/4`.

9 occurrences at `333.1/4`, `344/1/a`, `346/1.1/a`, `408/b`, `425/a`, `425/b`, `462.31/2.1`, `467.12/1`, `467.13/1`. The Code defines “association” at `204/11` (scope: `204`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…eft for the benefit of, at the direction of or in association with a criminal organization is, if the property …” / “…ed for the benefit of, at the direction of, or in association with, a criminal organization, to imprisonment fo…” / “…ed for the benefit of, at the direction of, or in association with, a criminal organization, to imprisonment fo…” / “…makes use, in association with wares or services, of any description that i…” / …

## M3-F361 — “break” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/422/1`.

2 occurrences at `422/1`, `422/2`. The Code defines “break” at `98/2` (scope: `98`); `321/def/break` (scope: Part IX); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…Every one who wilfully breaks a contract, knowing or having reasonable cause to…” / “…No person wilfully breaks a contract within the meaning of subsection (1) b…”

## M3-F362 — “cheque” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/347.1/1/def/payday-loan`.

1 occurrence at `347.1/1/def/payday-loan`. The Code defines “cheque” at `362/5` (scope: `362`); `364/3` (scope: `364`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…advancement of money in exchange for a post-dated cheque, a pre-authorized debit or a future payment of a …”

## M3-F363 — “child” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/423/1/a`.

1 occurrence at `423/1/a`. The Code defines “child” at `172/3` (scope: `172`); `214/def/child` (scope: Part VIII, repealed); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…lence to that person or their intimate partner or children, or injures the person’s property;…”

## M3-F364 — “communicating” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/423/2`.

4 occurrences at `423/2`, `423.2/4`, `423.3/4`, `430/7`. The Code defines “communicating” at `319/7/def/communicating` (scope: `319`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…se or place, for the purpose only of obtaining or communicating information, does not watch or beset within the m…” / “…t subsection for the purpose only of obtaining or communicating information.…” / “…r a cemetery for the purpose only of obtaining or communicating information.…” / “…use or place for the purpose only of obtaining or communicating information.…”

## M3-F365 — “company” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/383/1`.

3 occurrences at `383/1`, `384/1`, `384/1`. The Code defines “company” at `400/2` (scope: `400`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…of the stock of an incorporated or unincorporated company or undertaking, whether in or outside Canada, or …” / “…n any shares of an incorporated or unincorporated company or undertaking, whether in or outside Canada, lat…” / “…a, later sells or causes to be sold shares of the company or undertaking for any account in which they or t…”

## M3-F366 — “computer system” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/321/def/document`.

1 occurrence at `321/def/document`. The Code defines “computer system” at `83.223/11/def/computer-system` (scope: `83.223`); `102.1/4` (scope: `102.1`); `164.1/10` (scope: `164.1`); `342.1/2/def/computer-system` (scope: `342.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… capable of being read or understood by a person, computer system or other device, and includes a credit card, but …”

## M3-F367 — “consent” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/335/1`.

23 occurrences at `335/1`, `335/1`, `335/1.1`, `338/1`, `339/1`, `339/2`, `339/3`, `339/3`, `342/2`, `385/2`, `390/b`, `402.2/4`, `405`, `406/a`, `410/a`, `410/b`, `422/3`, `432/1`, `432/2`, `462.32/4.1`, `462.321/5`, `462.331/1`, `462.34/2/a`. The Code defines “consent” at `153.1/2` (scope: `153.1`); `273.1/1` (scope: `271`, `272`, `273`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…t to subsection (1.1), every one who, without the consent of the owner, takes a motor vehicle or vessel wit…” / “…e or vessel knowing that it was taken without the consent of the owner, is guilty of an offence punishable …” / “…, on becoming aware that it was taken without the consent of the owner, attempted to leave the motor vehicl…” / “…punishable on summary conviction who, without the consent of the owner,…” / …

## M3-F368 — “conveyance” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/345`.

7 occurrences at `345`, `392/a/i`, `431.2/1/def/public-transportation-system`, `462.331/3/c`, `462.331/7.1`, `462.4/continued`, `462.4/continued`. The Code defines “conveyance” at `320.11/def/conveyance` (scope: Part VIII.1); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…Every one who stops a mail conveyance with intent to rob or search it is guilty of an i…” / “…makes or causes to be made any gift, conveyance, assignment, sale, transfer or delivery of his pr…” / “…tem means a publicly or privately owned facility, conveyance or other thing that is used in connection with pu…” / “…r to have property, other than real property or a conveyance, forfeited to Her Majesty in accordance with subs…” / …

## M3-F369 — “court” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/334.1/1`.

92 occurrences at `334.1/1`, `334.1/2`, `342/2`, `346/1.4`, `346/1.4`, `347/6`, `348.1`, `362/4`, `369/b`, `380/1.1`, `380.1/1`, `380.1/1.1`, `380.1/2`, `380.1/3`, `380.2/1`, `380.2/1`, `380.2/2`, `380.2/3`, `380.2/3`, `380.2/3`, `380.2/3`, `380.2/3`, `394/6`, `394.1/4`, `401/2`, `402.2/4`, `405`, `412/2`, `432/3`, `435/2`, `436/2`, `447.1/1`, `447.1/1/a`, `461/4`, `462.31/2.3`, `462.32/4/a/ii`, `462.321/4/b/ii`, `462.33/8`, `462.331/4`, `462.331/5`, `462.331/5`, `462.331/6/a`, `462.331/6/a`, `462.331/6/b`, `462.331/6/b`, `462.331/7`, `462.331/7.1`, `462.331/7.1/a`, `462.331/7.1/a`, `462.331/7.1/b`, `462.37/1`, `462.37/1`, `462.37/2`, `462.37/2`, `462.37/2`, `462.37/2.01`, `462.37/2.01`, `462.37/2.03`, `462.37/2.04`, `462.37/2.04/b`, `462.37/2.04/c`, `462.37/2.04/d`, `462.37/2.05`, `462.37/2.05`, `462.37/2.07`, `462.37/2.07`, `462.37/3`, `462.37/3`, `462.37/3`, `462.37/4`, `462.37/4`, `462.371/3`, `462.371/4`, `462.371/5`, `462.371/5`, `462.371/6`, `462.371/6`, `462.371/9`, `462.39`, `462.39`, `462.4`, `462.41/1`, `462.41/1`, `462.41/2/a`, `462.41/2/a`, `462.41/2/b`, `462.41/2/b`, `462.41/2/b`, `462.41/3`, `462.41/3/continued`, `462.48/4`, `462.48/6/c`. The Code defines “court” at `83.222/8/def/court` (scope: `83.222`); `83.223/11/def/court` (scope: `83.223`); `164/8/def/court` (scope: `164`); `164.1/10` (scope: `164.1`); `320/8/def/court` (scope: `320`); `492.21/def/court` (scope: Part XV.1); `601/10` (scope: `601`); `672.1/1/def/court` (scope: Part XX.1); `715.3/1/def/court` (scope: Part XXII.1); `716/def/court` (scope: Part XXIII); `752/def/court` (scope: Part XXIV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… limiting the generality of section 718.2, when a court imposes a sentence for an offence referred to in …” / “… limiting the generality of section 718.2, when a court imposes a sentence for an offence referred to in …” / “…r subsection (1) may be tried and punished by any court having jurisdiction to try that offence in the pl…” / “…If a person has been determined by a court to be guilty of an offence under this section, th…” / …

## M3-F370 — “credit card” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/402.1`.

2 occurrences at `402.1`, `402.2/3/e`. The Code defines “credit card” at `321/def/credit-card` (scope: Part IX); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ectronic signature, digital signature, user name, credit card number, debit card number, financial institution …” / “…section 342 (theft, forgery, etc., of credit card);…”

## M3-F371 — “data” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/342/3`.

4 occurrences at `342/3`, `342/3`, `342/4/def/traffic`, `342.01/1/a`. The Code defines “data” at `83.223/11/def/data` (scope: `83.223`, repealed); `342.1/2/def/data` (scope: `342.1`, repealed); `487.011/def/data` (scope: `487.011`, `487.012`, `487.013`, `487.0131`, `487.014`, `487.0141`, `487.015`, `487.016`, `487.017`, `487.018`, `487.019`, `487.0191`, `487.0192`, `487.01921`, `487.0193`, `487.0194`, `487.0195`, `487.0196`, `487.0197`, `487.0198`, `487.0199`); `488.01/1/def/data` (scope: `488.01`, `488.02`); `492.1/8/def/data` (scope: `492.1`); `492.2/6/def/data` (scope: `492.2`); `841/def/data` (scope: `841`, `842`, `843`, `844`, `845`, `846`, `847`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…s in or permits another person to use credit card data, including personal authentication information, w…” / “…al authentication information, whether or not the data is authentic, that would enable a person to use a…” / “…eans, in relation to a credit card or credit card data, to sell, export from or import into Canada, dist…” / “…in the copying of credit card data for use in the commission of an offence under sub…”

## M3-F372 — “device” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/321/def/credit-card`.

23 occurrences at `321/def/credit-card`, `321/def/credit-card/b`, `321/def/credit-card/b`, `321/def/document`, `333.2/1`, `333.2/2`, `333.2/2`, `333.2/4`, `342.01/1`, `342.01/2`, `342.1/2/def/computer-system`, `342.1/2/def/computer-system`, `342.1/2/def/electro-magnetic-acoustic-mechanical-or-other-device`, `352`, `352`, `356/1/a.1`, `368.1`, `394/1/a`, `419/b`, `431.2/1/def/explosive-or-other-lethal-device/a`, `431.2/1/def/explosive-or-other-lethal-device/b`, `436.1`, `454`. The Code defines “device” at `52.2/3` (scope: `52.2`); `82.2` (scope: `82.3`, `82.4`, `82.5`); `327/4` (scope: `327`); `342.2/4` (scope: `342.2`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… card means any card, plate, coupon book or other device issued or otherwise distributed for the purpose o…” / “…emote service unit or a similar automated banking device to obtain any of the services offered through the…” / “…the services offered through the machine, unit or device; (carte de crédit)…” / “… understood by a person, computer system or other device, and includes a credit card, but does not include…” / …

## M3-F373 — “distinguishing mark” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/416`.

2 occurrences at `416`, `421/2`. The Code defines “distinguishing mark” at `417/3` (scope: `417`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… to be published in the Canada Gazette, prescribe distinguishing marks that are appropriated for use on public stores to…” / “… offence is alleged to have been committed bore a distinguishing mark within the meaning of that subsection at the time…”

## M3-F374 — “document” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/386/b`.

29 occurrences at `386/b`, `397/1/a`, `397/1/b`, `402.2/3/h`, `462.46/1`, `462.46/1`, `462.46/1`, `462.46/2`, `462.48/2/b`, `462.48/2/c`, `462.48/2/d`, `462.48/3/b`, `462.48/3/c`, `462.48/3/d`, `462.48/3/d`, `462.48/6`, `462.48/6`, `462.48/6/a`, `462.48/6/b`, `462.48/6/c`, `462.48/6/d`, `462.48/7`, `462.48/8`, `462.48/8`, `462.48/14`, `462.48/14`, `462.48/14`, `462.48/15`, `462.48/15`. The Code defines “document” at `241.4/4` (scope: `241.4/2`); `321/def/document` (scope: Part IX); `487.011/def/document` (scope: `487.011`, `487.012`, `487.013`, `487.0131`, `487.014`, `487.0141`, `487.015`, `487.016`, `487.017`, `487.018`, `487.019`, `487.0191`, `487.0192`, `487.01921`, `487.0193`, `487.0194`, `487.0195`, `487.0196`, `487.0197`, `487.0198`, `487.0199`); `488.01/1/def/document` (scope: `488.01`, `488.02`); `488.1/1/def/document` (scope: `488.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…loyed by or assisting the registrar, any material document, fact, matter or information, or…” / “…y in a book, paper, writing, valuable security or document, or…” / “… in, a book, paper, writing, valuable security or document.…” / “…ion 368 (use, trafficking or possession of forged document);…” / …

## M3-F375 — “duty” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/324`.

24 occurrences at `324`, `353/1.1`, `354/4`, `368.2`, `382.1/1/d`, `393/1`, `393/2`, `395/1`, `421/1`, `423.1/1/b`, `423.2/1/b`, `423.2/1/c`, `425.1/1/a`, `425.1/1/b`, `429/1`, `430/5.1`, `431.2/3`, `445.01/1`, `445.01/1`, `445.01/4/def/law-enforcement-animal`, `445.01/4/def/military-animal`, `457/2/a`, `457/2/b`, `462.31/3`. The Code defines “duty” at `219/2` (scope: `219`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…officer or public officer in the execution of the duties of his office, and who is obliged by law or agree…” / “…purposes of the execution of the police officer’s duties.…” / “…otherwise in the execution of the peace officer’s duties.…” / “…ity for use in the course of the public officer’s duties or employment.…” / …

## M3-F376 — “evidence” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/338/3`.

42 occurrences at `338/3`, `338/3`, `339/4`, `347/3`, `347/4`, `347/5`, `348/2`, `348/2/a`, `348/2/b`, `349/2`, `349/2`, `354/2`, `354/2`, `362/4`, `364/2`, `364/2/continued`, `394/4`, `394.1/2`, `396/2`, `396/2/continued`, `414`, `414`, `421/1`, `421/1`, `445.1/3`, `445.1/3`, `445.1/4`, `445.1/4`, `446/3`, `446/3`, `448/def/counterfeit-token-of-value`, `461/2`, `461/3`, `462/2/continued`, `462.34/6`, `462.35/3`, `462.37/2`, `462.39`, `462.43/1`, `462.46/2`, `462.46/2`, `462.48/14`. The Code defines “evidence” at `118/def/evidence` (scope: Part IV); `136/2` (scope: `136`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…In any proceedings under this Act, evidence that cattle are marked with a brand or mark that …” / “…accordance with any Act is, in the absence of any evidence to the contrary, proof that the cattle are owned …” / “… under subsection (1), and, in the absence of any evidence to the contrary, proof that it is the property of…” / “…t at a criminal rate, he shall, in the absence of evidence to the contrary, be deemed to have knowledge of t…” / …

## M3-F377 — “export” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/333.2/2`.

7 occurrences at `333.2/2`, `342/4/def/traffic`, `342.01/1`, `342.1/2/def/traffic`, `355.1`, `368.1`, `452/b`. The Code defines “export” at `84/1/def/export` (scope: Part III); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…irs, sells, offers for sale, imports into Canada, exports from Canada, distributes or makes available an el…” / “…on to a credit card or credit card data, to sell, export from or import into Canada, distribute or deal wi…” / “…ification or excuse, makes, repairs, buys, sells, exports from Canada, imports into Canada or possesses any…” / “…eans, in respect of a computer password, to sell, export from or import into Canada, distribute or deal wi…” / …

## M3-F378 — “expose” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/376/2/b`.

3 occurrences at `376/2/b`, `411`, `422/1/c`. The Code defines “expose” at `214/def/abandon` (scope: Part VIII); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…sells, or exposes for sale, or has in his possession a counterfeit …” / “…Every one commits an offence who sells, exposes or has in his possession for sale, or advertises …” / “…to expose valuable property, real or personal, to destructi…”

## M3-F379 — “function” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/423.2/1/c`.

2 occurrences at `423.2/1/c`, `423.2/1/c`. The Code defines “function” at `342.1/2/def/function` (scope: `342.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…a person, whose functions are to assist a health professional in the perfor…” / “…to impede that person in the performance of those functions.…”

## M3-F380 — “goods” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/321/def/credit-card/a`.

5 occurrences at `321/def/credit-card/a`, `325`, `325/a`, `339/2`, `347/2/def/credit-advanced`. The Code defines “goods” at `379` (scope: Part X); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…on presentation to obtain, on credit, money, goods, services or any other thing of value, or…” / “… not commit theft by pledging or giving a lien on goods or documents of title to goods that are entrusted…” / “…unt due to him from his principal at the time the goods or documents are pledged or the lien is given; an…” / “…Every one who, being a dealer in second-hand goods of any kind, trades or traffics in or has in his …” / …

## M3-F381 — “government” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/366/5`.

10 occurrences at `366/5`, `366/5`, `376/3/def/mark/a`, `376/3/def/mark/b`, `376/3/def/mark/c`, `376/3/def/mark/c`, `376/3/def/stamp`, `376/3/def/stamp`, `418/2/b`, `457/1/b`. The Code defines “government” at `118/def/government` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…n Forces or a department or agency of the federal government or of a provincial government.…” / “…ency of the federal government or of a provincial government.…” / “…the government of Canada or a province,…” / “…the government of a state other than Canada, or…” / …

## M3-F382 — “import” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/327/1`.

8 occurrences at `327/1`, `333.2/2`, `342/4/def/traffic`, `342.01/1`, `342.1/2/def/traffic`, `342.2/1`, `355.1`, `368.1`. The Code defines “import” at `84/1/def/import` (scope: Part III); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…excuse, makes, possesses, sells, offers for sale, imports, obtains for use, distributes or makes available …” / “…l excuse, makes, repairs, sells, offers for sale, imports into Canada, exports from Canada, distributes or …” / “…card or credit card data, to sell, export from or import into Canada, distribute or deal with in any other…” / “…makes, repairs, buys, sells, exports from Canada, imports into Canada or possesses any instrument, device, …” / …

## M3-F383 — “interest” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/322/1/a`.

48 occurrences at `322/1/a`, `322/1/a`, `322/5`, `323/1`, `328/a`, `328/b`, `328/d`, `384/1`, `394/1/a/ii`, `403/1/b`, `425/a`, `426/1/b/i`, `429/3/a`, `429/3/b`, `445.2/3/c`, `462.32/4/c`, `462.32/5`, `462.321/4/d`, `462.321/6`, `462.33/3`, `462.33/5`, `462.331/5`, `462.331/7.1/b`, `462.34/1`, `462.34/2/b`, `462.34/4`, `462.34/4/c/i`, `462.341`, `462.37/2.07`, `462.37/3`, `462.37/3`, `462.37/3`, `462.37/3`, `462.371/6`, `462.371/7`, `462.371/9`, `462.41/1`, `462.41/2/b`, `462.42/1`, `462.42/4`, `462.42/4`, `462.42/6/a`, `462.42/6/b`, `462.43/1`, `462.43/1`, `462.48/3/b`, `462.48/3/continued`, `462.48/6/d`. The Code defines “interest” at `347/2/def/interest` (scope: `347`); `347.1/1/def/interest` (scope: `347.1/2`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… of it, or a person who has a special property or interest in it, of the thing or of his property or interes…” / “…nterest in it, of the thing or of his property or interest in it;…” / “…ity shall be deemed to have a special property or interest in it while it is in captivity and after it has e…” / “…son shall be deemed to have a special property or interest in them.…” / …

## M3-F384 — “judge” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/386/b`.

2 occurrences at `386/b`, `405`. The Code defines “judge” at `83.039/4` (scope: `83.039`); `83.05/11` (scope: `83.05`); `83.222/8/def/judge` (scope: `83.222`); `83.223/11/def/judge` (scope: `83.223`); `164/8/def/judge` (scope: `164`); `164.1/10` (scope: `164.1`); `320/8/def/judge` (scope: `320`); `462.3/1/def/judge` (scope: Part XII.2); `487.011/def/judge` (scope: `487.011`, `487.012`, `487.013`, `487.0131`, `487.014`, `487.0141`, `487.015`, `487.016`, `487.017`, `487.018`, `487.019`, `487.0191`, `487.0192`, `487.01921`, `487.0193`, `487.0194`, `487.0195`, `487.0196`, `487.0197`, `487.0198`, `487.0199`); `488.1/1/def/judge` (scope: `488.1`); `490.2/5` (scope: `490.2`, `490.5`, `490.8`); `492.1/8/def/judge` (scope: `492.1`); `492.2/6/def/judge` (scope: `492.2`); `493/def/judge` (scope: Part XVI); `552/def/judge` (scope: Part XIX); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…suppresses or conceals from a judge or registrar, or any person employed by or assist…” / “…in the name of another person before a court or a judge or other person authorized to receive the acknowl…”

## M3-F385 — “keeper” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/389/1/a`.

1 occurrence at `389/1/a`. The Code defines “keeper” at `197/1/def/keeper` (scope: Part VII); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…having shipped or delivered to the keeper of a warehouse or to a factor, an agent or a carr…”

## M3-F386 — “mark” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/338/1/b/i`.

28 occurrences at `338/1/b/i`, `338/1/b/ii`, `338/3`, `338/3`, `338/4`, `339/1/b`, `339/2`, `339/2`, `339/3`, `339/4`, `339/4`, `339/4`, `339/5`, `339/5`, `353.1/2`, `354/3`, `406/a`, `415/a`, `419/b`, `419/b`, `419/b`, `443/1/a`, `443/1/a`, `443/1/b`, `443/1/b`, `443/2/a`, `443/2/b`, `443/2/b`. The Code defines “mark” at `376/3/def/mark` (scope: `376`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…obliterates, alters or defaces a brand or mark on cattle, or…” / “…makes a false or counterfeit brand or mark on cattle.…” / “…, evidence that cattle are marked with a brand or mark that is recorded or registered in accordance with…” / “…re owned by the registered owner of that brand or mark.…” / …

## M3-F387 — “offence” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/327/1/a`.

668 occurrences at `327/1/a`, `327/1/b`, `327/2`, `327/2`, `327/2`, `327/3`, `327/3`, `333.1/1`, `333.1/1/a`, `333.1/2`, `333.1/2`, `333.1/2`, `333.1/3`, `333.1/4`, `333.11/1`, `333.11/1`, `333.11/2`, `333.11/2`, `333.2/1`, `333.2/1`, `333.2/2`, `333.2/2`, `333.2/3`, `333.2/3/a`, `333.2/3/b`, `333.2/4`, `333.2/4`, `333.2/5`, `334/a/i`, `334/a/ii`, `334/b/i`, `334/b/ii`, `334.1/1`, `334.1/1`, `334.1/2`, `334.1/2`, `335/1`, `336`, `338/1`, `338/1`, `338/2/a`, `338/2/b`, `338/4`, `339/1`, `339/1`, `339/2`, `340`, `340`, `341/a`, `341/b`, `342/1/c/i`, `342/1/c/ii`, `342/1/e`, `342/1/f`, `342/2`, `342/2`, `342/2`, `342/2`, `342/2`, `342/3/a`, `342/3/b`, `342.01/1`, `342.01/1`, `342.01/1/a`, `342.01/2`, `342.01/2`, `342.01/2`, `342.01/3`, `342.1/1`, `342.1/1`, `342.1/1/c`, `342.1/1/d`, `342.2/1`, `342.2/1`, `342.2/1/a`, `342.2/1/b`, `342.2/2`, `342.2/2`, `342.2/2`, `342.2/3`, `344/1`, `344/1/a`, `344/1/a`, `344/1/a`, `344/1/a/i`, `344/1/a/ii`, `344/2`, `344/2`, `344/2`, `344/2`, `344/2/a`, `344/2/b`, `344/2/c`, `344/2/c`, `344/2/continued`, `344/2/continued`, `344/2/continued`, `344/3`, `344/3`, `345`, `346/1.1`, `346/1.1/a`, `346/1.1/a`, `346/1.1/a`, `346/1.1/a/i`, `346/1.1/a/ii`, `346/1.2`, `346/1.2`, `346/1.2`, `346/1.2`, `346/1.2/a`, `346/1.2/b`, `346/1.2/c`, `346/1.2/c`, `346/1.2/continued`, `346/1.2/continued`, `346/1.2/continued`, `346/1.3`, `346/1.3`, `346/1.4`, `346/1.4`, `346.1`, `346.1`, `347/1/a`, `347/1/b`, `348/1/a`, `348/1/b`, `348/1/c/i`, `348/1/c/ii`, `348/1/d`, `348/1/d`, `348/1/e`, `348/1/e`, `348/1/e`, `348/2/a`, `348/2/b/i`, `348/2/b/ii`, `348.1`, `348.1`, `348.1`, `349/1`, `349/1`, `349/1`, `349/2`, `351/1/a`, `351/1/b`, `351/2`, `351/2/a`, `351/2/b`, `352/a`, `352/b`, `353/1`, `353/1`, `353/1.1`, `353/4`, `353.1/1`, `353.1/3`, `353.1/4`, `353.1/4/a`, `353.1/4/b`, `354/1`, `354/1/a`, `354/1/b`, `354/2`, `354/2/a`, `354/2/b`, `354/4`, `355`, `355/a`, `355/a`, `355/a/i`, `355/a/ii`, `355/b`, `355/b/i`, `355/b/ii`, `355.2`, `355.2/a`, `355.2/b`, `355.3/a`, `355.3/b`, `355.4`, `355.4/a`, `355.4/b`, `355.5`, `355.5/a`, `355.5/a`, `355.5/b`, `355.5/b/i`, `355.5/b/ii`, `356/1`, `356/1/a.1`, `356/1/b`, `356/1/b`, `356/2`, `356/2`, `356/3`, `356/3/a`, `356/3/b`, `357`, `357`, `357/a`, `357/b`, `358`, `362/1`, `362/1/a`, `362/2`, `362/2/a/i`, `362/2/a/ii`, `362/2/b/i`, `362/2/b/ii`, `362/3`, `362/3/a`, `362/3/b`, `363`, `363`, `364/1`, `367/a`, `367/b`, `368/1`, `368/1/c`, `368/1/d`, `368/1.1`, `368/1.1/a`, `368/1.1/b`, `368.1`, `368.1`, `368.2`, `368.2`, `369`, `372/1`, `372/2`, `372/3`, `372/4`, `372/4/a`, `372/4/b`, `374/continued`, `375`, `376/1`, `376/2/continued`, `377/1`, `377/1`, `378`, `378`, `380/1/a`, `380/1/a`, `380/1/a`, `380/1/b/i`, `380/1/b/ii`, `380/1/b/continued`, `380/1.1`, `380/1.1`, `380/2`, `380.1/1`, `380.1/1/b`, `380.1/1/c`, `380.1/1/c.1`, `380.1/1/d`, `380.1/1/e`, `380.1/1.1`, `380.1/2`, `380.1/2`, `380.2/1`, `380.2/1`, `380.2/4/a`, `380.2/4/b`, `381/a`, `381/b`, `382`, `382`, `382.1/1`, `382.1/1`, `382.1/2/a`, `382.1/2/b`, `382.1/3`, `383/1`, `383/1`, `384/1`, `384/2`, `384/2/a`, `384/2/b`, `385/1`, `385/1`, `386`, `386`, `387/a`, `387/b`, `388`, `388`, `389/1`, `389/1`, `389/2`, `390`, `390`, `391/1`, `391/2`, `391/2`, `391/3`, `391/3/a`, `391/3/b`, `391/4`, `392`, `392`, `392/b`, `393/1`, `393/1`, `393/2`, `393/2`, `393/3`, `394/5/a`, `394/5/b`, `394/6`, `394/6`, `394/7`, `394.1/3/a`, `394.1/3/b`, `394.1/4`, `394.1/4`, `394.1/5`, `396/1`, `396/1`, `397/1`, `397/1`, `397/2`, `397/2/a`, `397/2/b`, `398`, `399`, `399`, `400/1`, `400/1`, `401/1`, `401/2`, `401/2`, `402.2/1`, `402.2/1`, `402.2/1`, `402.2/2`, `402.2/2`, `402.2/2`, `402.2/3`, `402.2/3`, `402.2/4`, `402.2/4`, `402.2/4`, `402.2/4`, `402.2/4`, `402.2/5`, `402.2/5/a`, `402.2/5/b`, `403/1`, `403/3`, `403/3/a`, `403/3/b`, `405/a`, `405/b`, `407`, `408`, `409/1`, `409/2`, `410`, `411`, `412/1`, `412/1/a`, `412/1/b`, `412/2`, `412/2`, `414`, `415/f`, `415/g`, `417/1`, `417/1`, `417/2/a`, `417/2/b`, `418/1`, `418/2`, `418/2/continued`, `419`, `420/1/a`, `420/1/b`, `420/2`, `420/2`, `421/2`, `421/2`, `421/2`, `422/1/f`, `422/1/g`, `423/1`, `423/1`, `423.1/3`, `423.2/1`, `423.2/2`, `423.2/3`, `423.2/3/a`, `423.2/3/b`, `423.2/4`, `423.3/1`, `423.3/2`, `423.3/3`, `423.3/3/a`, `423.3/3/b`, `423.3/4`, `424`, `424`, `424/a`, `424/b`, `424.1`, `424.1`, `424.1/a`, `424.1/b`, `425/continued`, `425.1/1/a`, `425.1/2/a`, `425.1/2/b`, `426/1`, `426/2`, `426/2`, `426/3`, `426/3/a`, `426/3/b`, `429/2`, `429/3`, `429/3/a`, `429/3/b`, `430/2`, `430/3/a`, `430/3/b`, `430/4/a`, `430/4/b`, `430/4.1/a`, `430/4.1/b`, `430/4.11`, `430/4.11`, `430/4.11/a`, `430/4.11/a/i`, `430/4.11/a/ii`, `430/4.11/a/iii`, `430/4.11/b`, `430/4.11/c`, `430/4.2/a`, `430/4.2/b`, `430/5/a`, `430/5/b`, `430/5.1/a`, `430/5.1/b`, `431`, `431.1`, `431.2/2`, `432/1/a`, `432/1/b`, `432/2/a`, `432/2/b`, `432/3`, `432/3`, `432/4`, `433`, `434`, `434.1`, `435/1/a`, `435/1/b`, `435/2`, `435/2`, `436/1/a`, `436/1/b`, `436/2`, `436.1`, `436.1/a`, `436.1/b`, `437/a`, `437/b`, `438/1`, `438/1`, `438/2`, `439/1`, `439/2/a`, `439/2/b`, `440/a`, `440/b`, `441/a`, `441/b`, `442`, `443/1`, `443/1`, `443/2`, `445/1`, `445/2`, `445/2/a`, `445/2/b`, `445.01/1`, `445.01/2`, `445.01/2/a`, `445.01/2/a`, `445.01/2/b`, `445.01/3`, `445.01/3`, `445.1/1`, `445.1/2`, `445.1/2/a`, `445.1/2/b`, `445.2/2`, `445.2/4`, `445.2/5`, `445.2/5`, `446/1`, `446/2`, `446/2/a`, `446/2/b`, `447/1`, `447/2`, `447/2/a`, `447/2/b`, `447.1/1/a`, `447.1/1/b`, `447.1/2`, `449`, `450`, `451/a`, `451/b`, `452`, `453`, `453`, `454`, `455/continued`, `456/continued`, `457/3`, `457/4`, `458`, `459`, `460/1`, `460/1`, `460/2`, `460/2`, `461/1`, `462.3/1/def/designated-offence/a`, `462.3/1/def/designated-offence/a`, `462.3/1/def/designated-offence/a`, `462.3/1/def/designated-offence/b`, `462.3/2`, `462.31/1`, `462.31/2`, `462.31/2/a`, `462.31/2/b`, `462.31/2.1`, `462.31/2.1`, `462.31/2.2`, `462.31/2.3`, `462.31/3`, `462.33/2/a`, `462.33/11`, `462.33/11`, `462.34/6/b`, `462.37/2.01`, `462.37/2.01/a`, `462.37/2.02`, `462.37/2.02/b`, `462.37/2.02/b`, `462.37/2.02/c`, `462.37/2.02/c`, `462.37/2.02/d`, `462.37/2.04/a`, `462.37/2.04/b`, `462.37/2.04/b`, `462.37/2.04/c`, `462.37/2.04/c`, `462.37/2.05/a`, `462.37/2.05/b`, `462.38/2/c`, `462.38/3/a`, `462.39`, `462.39`, `462.39`, `462.41/3/continued`, `462.41/3/continued`, `462.42/4`, `462.48/1/a`, `462.48/1/a.1`, `462.48/1/b`, `462.48/1.1/b`, `462.48/1.1/b`, `462.48/1.1/b.1`, `462.48/1.1/b.1`, `462.48/1.1/b.2`, `462.48/1.1/b.2`, `462.48/1.1/b.3`, `462.48/1.1/b.3`, `462.48/1.1/c`, `462.48/1.1/c`, `462.48/1.1/e`, `462.48/1.1/e`, `462.48/1.1/f`, `462.48/1.1/f`, `462.48/1.1/f`, `462.48/1.1/f/i`, `462.48/1.1/f/ii`, `462.48/2/a`, `462.48/2/d`, `462.49/2`, `463`, `463/a`, `463/a`, `463/b`, `463/b`, `463/b`, `463/c`, `463/c`, `463/d`, `463/d/i`, `463/d/i`, `463/d/ii`, `464`, `464/a`, `464/a`, `464/a`, `464/a`, `464/b`, `464/b`, `464/b`, `465/1/a`, `465/1/b`, `465/1/b`, `465/1/b/i`, `465/1/b/i`, `465/1/b/i`, `465/1/b/ii`, `465/1/b/ii`, `465/1/b/ii`, `465/1/c`, `465/1/c`, `465/1/c`, `465/1/d`, `465/1/d`, `465/3`, `465/5`, `465/5`, `465/5`, `465/5`, `465/7`, `465/7`, `467/1`, `467/1/b`, `467.1/1/def/criminal-organization/continued`, `467.1/1/def/serious-offence`, `467.1/1/def/serious-offence`, `467.1/2`, `467.1/2`, `467.1/2`, `467.1/3`, `467.1/4`, `467.11/1`, `467.11/1/a`, `467.11/1/b`, `467.11/2`, `467.11/2/a`, `467.11/2/b`, `467.11/2/c`, `467.111`, `467.111`, `467.12/1`, `467.12/1`, `467.12/2`, `467.13/1`, `467.13/1`, `467.13/2`, `467.13/2/a`, `467.13/2/a`, `467.13/2/b`, `467.14`, `467.14`, `467.14`. The Code defines “offence” at `183/def/offence` (scope: Part VI); `715.3/1/def/offence` (scope: Part XXII.1); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…guilty of an indictable offence and liable to imprisonment for a term of not more…” / “…guilty of an offence punishable on summary conviction.…” / “…If a person is convicted of an offence under subsection (1) or paragraph 326(1)(b), in a…” / “…t is imposed, any device in relation to which the offence was committed or the possession of which constitu…” / …

## M3-F388 — “office” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/324`.

3 occurrences at `324`, `356/1/a/i`, `382.1/1/d`. The Code defines “office” at `118/def/office` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…lic officer in the execution of the duties of his office, and who is obliged by law or agreement to produc…” / “…ing sent by post, after it is deposited at a post office and before it is delivered, or after it is delive…” / “…, or obtained in the course of, their employment, office, duties or occupation with that issuer or with a …”

## M3-F389 — “official” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/340/c`.

6 occurrences at `340/c`, `347/4`, `431`, `431.1`, `431.2/3`, `461/2`. The Code defines “official” at `118/def/official` (scope: Part IV); `269.1/2/def/official` (scope: `269.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…a judicial or official document.…” / “…ate of interest without proof of the signature or official character of the person appearing to have signed …” / “…Every one who commits a violent attack on the official premises, private accommodation or means of trans…” / “…Every one who commits a violent attack on the official premises, private accommodation or means of trans…” / …

## M3-F390 — “operate” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/335/1`.

2 occurrences at `335/1`, `353/5/def/automobile-master-key`. The Code defines “operate” at `214/def/operate` (scope: Part VIII, repealed); `320.11/def/operate` (scope: Part VIII.1); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… or vessel with intent to drive, use, navigate or operate it or cause it to be driven, used, navigated or o…” / “…er key or other instrument designed or adapted to operate the ignition or other switches or locks of a seri…”

## M3-F391 — “order” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/327/3`.

150 occurrences at `327/3`, `333.2/5`, `342.01/3`, `342.2/3`, `347.1/3`, `347.1/4`, `363/b`, `380.2/1`, `380.2/1`, `380.2/1`, `380.2/3`, `380.2/3`, `380.2/4`, `380.2/4`, `382/b`, `382/b`, `382/c`, `382/c`, `394/6`, `394.1/4`, `395/2`, `395/3`, `412/2`, `415/e`, `419/b`, `419/b`, `423.1/1/a`, `423.1/1/b`, `423.1/1/c`, `423.2/1/a`, `423.2/1/b`, `423.2/1/c`, `423.3/1`, `432/3`, `432/4`, `445.2/1`, `447.1/1/a`, `447.1/1/b`, `447.1/2`, `447.1/3`, `462.33/1`, `462.33/2`, `462.33/3`, `462.33/3`, `462.33/3`, `462.33/3`, `462.33/3.01`, `462.33/3.1`, `462.33/4`, `462.33/5`, `462.33/5`, `462.33/5`, `462.33/6`, `462.33/8`, `462.33/8`, `462.33/9`, `462.33/10`, `462.33/10/c`, `462.33/11`, `462.33/11`, `462.33/11`, `462.331/4`, `462.331/5`, `462.331/7`, `462.331/7.1`, `462.331/8`, `462.331/8`, `462.331/8.1`, `462.331/8.1`, `462.331/9`, `462.34/1`, `462.34/1/a`, `462.34/1/c`, `462.34/3`, `462.34/4`, `462.34/4`, `462.34/4`, `462.34/4`, `462.34/4`, `462.34/4`, `462.34/4/c/i`, `462.34/5.2`, `462.34/5.2/a`, `462.34/6`, `462.34/6/a`, `462.34/7`, `462.34/7`, `462.35/1`, `462.35/1`, `462.35/1`, `462.35/2`, `462.35/3`, `462.36`, `462.36`, `462.37/1`, `462.37/2`, `462.37/2`, `462.37/2.01`, `462.37/2.03`, `462.37/2.07`, `462.37/2.1`, `462.37/3`, `462.37/3`, `462.37/3`, `462.37/3`, `462.37/4`, `462.38/1`, `462.38/2/continued`, `462.38/2.1`, `462.4/b`, `462.4/b`, `462.4/continued`, `462.41/1`, `462.41/3/continued`, `462.42/1`, `462.42/4`, `462.42/5`, `462.42/6`, `462.42/6`, `462.42/6`, `462.42/6/b`, `462.43/1`, `462.43/1/a`, `462.43/1/a`, `462.43/1/c/i`, `462.43/1/c/ii`, `462.43/1/c/iii`, `462.43/2`, `462.44`, `462.44`, `462.44`, `462.45`, `462.45/b`, `462.45/continued`, `462.46/1`, `462.48/1.1`, `462.48/3/continued`, `462.48/3/c`, `462.48/3/continued2`, `462.48/4`, `462.48/4`, `462.48/5`, `462.48/5`, `462.48/6`, `462.48/6/c`, `462.48/8`, `462.48/15`, `462.48/15`, `462.48/16`, `465/7`. The Code defines “order” at `462.371/1` (scope: `462.371`); `785/def/order` (scope: Part XXVII); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…No order for forfeiture is to be made in respect of teleco…” / “…No order of forfeiture may be made under subsection (4) in…” / “…No order of forfeiture may be made under subsection (2) in…” / “…No order of forfeiture may be made under subsection (2) in…” / …

## M3-F392 — “passport” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/402.1`.

2 occurrences at `402.1`, `402.2/3/a`. The Code defines “passport” at `57/5` (scope: `57`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ard number, financial institution account number, passport number, Social Insurance Number, health insurance…” / “…section 57 (forgery of or uttering forged passport);…”

## M3-F393 — “payday loan” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/347.1/3`.

1 occurrence at `347.1/3`. The Code defines “payday loan” at `347.1/1/def/payday-loan` (scope: `347.1/2`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…s legislative measures that protect recipients of payday loans and that provide for limits on the total cost of …”

## M3-F394 — “place” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/324`.

48 occurrences at `324`, `330/2`, `339/3`, `339/3`, `342/2`, `342/2`, `342/2`, `342/2`, `364/1`, `364/2`, `368/2`, `395/1`, `395/1`, `395/1.1`, `395/1.1`, `395/2/b/ii`, `401/1`, `402.2/4`, `402.2/4`, `414`, `422/1/d`, `423/1/f`, `423/2`, `423.2/2`, `423.2/4`, `430/7`, `431.2/1/def/place-of-public-use`, `431.2/2`, `431.2/2`, `431.2/3`, `445/1/b`, `462.31/1`, `462.31/2.3`, `462.32/1`, `462.32/1/a`, `462.32/2.1`, `462.32/2.1`, `462.32/4/a`, `462.32/4/a`, `462.321/3.1`, `462.321/3.1`, `462.321/4/b`, `462.321/4/b`, `462.37/2.04/c`, `462.37/2.05/b`, `465/3`, `465/3`, `465/4`. The Code defines “place” at `98/2` (scope: `98`); `197/1/def/place` (scope: Part VII); `244.2/2` (scope: `244.2/1/a`); `286.1/5` (scope: `286.1`); `348/3` (scope: `348`, `351`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…her person entitled thereto at a certain time and place, or on demand, steals it if he does not produce a…” / “…ereby accounted for shall be deemed to have taken place.…” / “…k of that person is kept or detained in or on any place without the knowledge or consent of that person, …” / “…consent of that person, may enter into or on that place to ascertain whether or not it is detained there …” / …

## M3-F395 — “police officer” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/353/1.1`.

4 occurrences at `353/1.1`, `353/1.1`, `353/1.1`, `445.01/4/def/law-enforcement-officer`. The Code defines “police officer” at `183/def/police-officer` (scope: Part VI); `462.48/17` (scope: `462.48`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…A police officer specially authorized by the chief of the police f…” / “…ence under subsection (1) by reason only that the police officer possesses an automobile master key for the purpos…” / “…ster key for the purposes of the execution of the police officer’s duties.…” / “…law enforcement officer means a police officer, a police constable or any person referred to in …”

## M3-F396 — “prescribed” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/380.2/1`.

7 occurrences at `380.2/1`, `380.2/1`, `380.2/3`, `462.3/1/def/designated-offence/a`, `462.33/8`, `462.48/4`, `467.1/1/def/serious-offence`. The Code defines “prescribed” at `84/1/def/prescribed` (scope: Part III); `672.1/1/def/prescribed` (scope: Part XX.1); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… is convicted, or is discharged on the conditions prescribed in a probation order under section 730, of an off…” / “…e imposed for that offence or any other condition prescribed in the order of discharge, may make, subject to t…” / “…g the parties, that court may vary the conditions prescribed in the order if, in the opinion of the court, the…” / “…t of Parliament, other than an indictable offence prescribed by regulation, or…” / …

## M3-F397 — “principal” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/325/a`.

3 occurrences at `325/a`, `325/b`, `386`. The Code defines “principal” at `426/4` (scope: `426`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…the amount due to him from his principal at the time the goods or documents are pledged or…” / “…nge that he has accepted for or on account of his principal.…” / “… offence punishable on summary conviction who, as principal, agent or mandatary in a proceeding to register t…”

## M3-F398 — “record” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/342.1/2/def/intercept`.

13 occurrences at `342.1/2/def/intercept`, `353/3/a`, `353/3/b`, `378/a`, `378/b`, `378/c`, `380.1/1/f`, `380.1/3`, `398`, `432/1`, `432/2`, `443/2/b`, `462.48/2/c`. The Code defines “record” at `278.1/def/record` (scope: `278.11`, `278.12`, `278.13`, `278.14`, `278.15`, `278.16`, `278.17`, `278.18`, `278.19`, `278.2`, `278.21`, `278.22`, `278.23`, `278.24`, `278.25`, `278.26`, `278.27`, `278.28`, `278.29`, `278.3`, `278.31`, `278.32`, `278.33`, `278.34`, `278.35`, `278.36`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…intercept includes listen to or record a function of a computer system, or acquire the s…” / “…shall keep a record of the transaction showing the name and address o…” / “…shall produce the record for inspection at the request of a peace officer.…” / “…act from or certificate in respect of a register, record or document, knowingly makes or issues a false ce…” / …

## M3-F399 — “report” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/462.32/4/a/ii`.

11 occurrences at `462.32/4/a/ii`, `462.32/4/b`, `462.32/4/b`, `462.32/4/c`, `462.32/4.1/c`, `462.321/4/b/ii`, `462.321/4/c`, `462.321/4/c`, `462.321/4/d`, `462.321/5/c`, `462.36`. The Code defines “report” at `107/3` (scope: `107`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…the address of the court from which a copy of the report on the property seized may be obtained;…” / “…od not exceeding seven days thereafter, prepare a report in Form 5.3, identifying the property seized and …” / “…ere the property is being detained, and cause the report to be filed with the clerk of the court; and…” / “…cause a copy of the report to be provided, on request, to the person from wh…” / …

## M3-F400 — “sell” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/327/1`.

33 occurrences at `327/1`, `331`, `333.2/2`, `334.1/1`, `338/1/a`, `339/1/a`, `342/4/def/traffic`, `342.01/1`, `342.1/2/def/traffic`, `342.2/1`, `353/1/a`, `353/3`, `355.1`, `368/1/c`, `368/1/c`, `368.1`, `376/2/b`, `382.1/1`, `382.1/2`, `382.1/2`, `383/2`, `384/1`, `387`, `394/2`, `402.2/2`, `411`, `415/c`, `417/2`, `418/1`, `448/def/utter`, `454`, `458`, `460/1/a`. The Code defines “sell” at `183/def/sell` (scope: Part VI); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…son who, without lawful excuse, makes, possesses, sells, offers for sale, imports, obtains for use, distr…” / “…sition of real or personal property, fraudulently sells, mortgages, pledges or otherwise disposes of the …” / “…fence who, without lawful excuse, makes, repairs, sells, offers for sale, imports into Canada, exports fr…” / “…act that the offence was committed with intent to sell or barter the stolen property or to fraudulently …” / …

## M3-F401 — “stamp” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/321/def/revenue-paper`.

3 occurrences at `321/def/revenue-paper`, `448/def/counterfeit-token-of-value`, `448/def/counterfeit-token-of-value`. The Code defines “stamp” at `376/3/def/stamp` (scope: `376`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…revenue paper means paper that is used to make stamps, licences or permits or for any purpose connected…” / “…terfeit token of value means a counterfeit excise stamp, postage stamp or other evidence of value, by wha…” / “…f value means a counterfeit excise stamp, postage stamp or other evidence of value, by whatever technical…”

## M3-F402 — “statement” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/342.1/2/def/computer-program`.

17 occurrences at `342.1/2/def/computer-program`, `362/1/c`, `362/1/d`, `362/1/d`, `364/2/e`, `386/a`, `390/a`, `394/1/b`, `399`, `400/1`, `402.2/3/f`, `419/c`, `419/d`, `426/1/b/ii`, `461/2`, `462.32/2`, `462.321/3`. The Code defines “statement” at `107/3` (scope: `107`); `118/def/evidence` (scope: Part IV); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… means computer data representing instructions or statements that, when executed in a computer system, causes …” / “…auses to be made, directly or indirectly, a false statement in writing with intent that it should be relied o…” / “…knowing that a false statement in writing has been made with respect to the fina…” / “…he or she acts for, procures on the faith of that statement, whether for his or her benefit or for the benefi…” / …

## M3-F403 — “theatre” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/432/1`.

4 occurrences at `432/1`, `432/1`, `432/2`, `432/2`. The Code defines “theatre” at `150/def/theatre` (scope: Part V); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…A person who, without the consent of the theatre manager, records in a movie theatre a performance…” / “…onsent of the theatre manager, records in a movie theatre a performance of a cinematographic work within th…” / “…A person who, without the consent of the theatre manager, records in a movie theatre a performance…” / “…onsent of the theatre manager, records in a movie theatre a performance of a cinematographic work within th…”

## M3-F404 — “third party” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/462.37/3/b`.

1 occurrence at `462.37/3/b`. The Code defines “third party” at `278.11/2` (scope: `278.11/1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…has been transferred to a third party;…”

## M3-F405 — “traffic” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/339/2`.

3 occurrences at `339/2`, `339/2`, `410/b`. The Code defines “traffic” at `342/4/def/traffic` (scope: `342`); `342.1/2/def/traffic` (scope: `342.1`); `355.1` (scope: `355.2`, `355.4`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ealer in second-hand goods of any kind, trades or traffics in or has in his possession for sale or traffic a…” / “… traffics in or has in his possession for sale or traffic any lumbering equipment that is marked with the m…” / “…other liquid commodity for the purpose of sale or traffic.…”

## M3-F406 — “transfer” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/355.1`.

6 occurrences at `355.1`, `368/1/c`, `392/a/i`, `462.31/1`, `462.4/continued`, `462.4/continued`. The Code defines “transfer” at `84/1/def/transfer` (scope: Part III); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…ons 355.2 and 355.4, traffic means to sell, give, transfer, transport, export from Canada, import into Canad…” / “…transfers, sells or offers to sell it or makes it available…” / “…o be made any gift, conveyance, assignment, sale, transfer or delivery of his property, or…” / “…Every one commits an offence who uses, transfers the possession of, sends or delivers to any perso…” / …

## M3-F407 — “utter” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/374/b`.

1 occurrence at `374/b`. The Code defines “utter” at `448/def/utter` (scope: Part XII); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…makes use of or utters a document knowing that it has been made, execute…”

## M3-F408 — “vehicle” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/348/3/c`.

3 occurrences at `348/3/c`, `353.1/3`, `353.1/3`. The Code defines “vehicle” at `269.01/2/def/vehicle` (scope: `269.01`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…a railway vehicle, a vessel, an aircraft or a trailer; or…” / “…intenance or any repair or other work done on the vehicle for a legitimate purpose, including a modificatio…” / “…gitimate purpose, including a modification of the vehicle.…”

## M3-F409 — “vessel” used in tranche 5 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/335/1.1`.

8 occurrences at `335/1.1`, `335/1.1`, `335/1.1`, `348/3/c`, `415/e`, `438/1/a`, `438/1/b`, `439/1`. The Code defines “vessel” at `214/def/vessel` (scope: Part VIII, repealed); `320.11/def/vessel` (scope: Part VIII.1); `335/2` (scope: `335/1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Subsection 335(2) defines the word “for the purposes of subsection (1)” only; subsection (1.1), the exception to subsection (1), uses it three times. Contexts: “…es not apply to an occupant of a motor vehicle or vessel who, on becoming aware that it was taken without …” / “…he owner, attempted to leave the motor vehicle or vessel, to the extent that it was feasible to do so, or …” / “…e to do so, or actually left the motor vehicle or vessel.…” / “…a railway vehicle, a vessel, an aircraft or a trailer; or…” / …

## M3-F410 — Terms the Code defines only for other Parts, used in tranche 5

**Kind:** used-but-undefined (catalogue).
**Provision:** `CriminalCode/part/IX`.

24 surface forms occur in tranche 5 text (322 occurrences) that the Code defines only in provisions whose stated scope does not reach tranche 5. In tranche 5 they bear their ordinary meaning; the list is a catalogue of shared vocabulary, not a claim of error. Occurrence sites are in `data/m3/tranche5/definitions.json`.

| Surface | tranche 5 occurrences | Defined at (division) |
|---|---|---|
| DNA | 1 | `487.04/def/dna` (XV) |
| Minister | 16 | `672.68/1` (XX.1), `696.7/def/minister` (XXI.2) |
| accused | 51 | `493/def/accused` (XVI), `672.1/1/def/accused` (XX.1), `716/def/accused` (XXIII) |
| applicant | 17 | `696.7/def/applicant` (XXI.2) |
| change | 1 | `732.1/1/def/change` (XXIII), `742/def/change` (XXIII) |
| costs | 2 | `809/5` (XXVII) |
| disposition | 3 | `672.1/1/def/disposition` (XX.1) |
| fine | 21 | `716/def/fine` (XXIII) |
| information | 56 | `785/def/information` (XXVII) |
| journalist | 1 | `488.01/1/def/journalist` (XV) |
| lawyer | 1 | `488.1/1/def/lawyer` (XV) |
| officer | 11 | `488.01/1/def/officer` (XV), `488.1/1/def/officer` (XV) |
| pardon | 1 | `490.011/1/def/pardon` (XV) |
| parties | 1 | `672.1/1/def/party` (XX.1) |
| party | 11 | `672.1/1/def/party` (XX.1) |
| penalty | 3 | `734.8/1` (XXIII) |
| proceedings | 42 | `785/def/proceedings` (XXVII) |
| registrar | 3 | `673/def/registrar` (XXI) |
| schedule | 2 | `762/2/def/schedule` (XXV) |
| sentence | 24 | `673/def/sentence` (XXI), `785/def/sentence` (XXVII) |
| sentences | 1 | `673/def/sentence` (XXI), `785/def/sentence` (XXVII) |
| the court of appeal | 1 | `696.3/1` (XXI.1) |
| trial | 6 | `785/def/trial` (XXVII) |
| warrant | 46 | `493/def/warrant` (XVI) |

## M3-F411 — Homonym definitions: “counsel” (noun, s. 2) and “counsel” (verb, s. 22(3))

**Kind:** ambiguous use (reported, not decided).
**Provision:** `CriminalCode/22/3`.

Both definitions at `2/def/counsel` and `22/3` apply to the whole Act. The verb forms (counsels, counselled, counselling) belong to s. 22(3) alone, but the bare form “counsel” is both, so 1 use resolves to two term nodes of different meaning: `464` “…visions apply in respect of persons who counsel other persons to commit offences, namel…”. The word is the verb here (“persons who counsel other persons to commit offences”), but choosing is interpretation and is left to the reader.

## M3-F412 — “designated substance offence”: a repealed definition beside the one in force

**Kind:** ambiguous use (reported, not decided).
**Provision:** `CriminalCode/462.48/1`.

Subsection 462.3(1) still prints “designated substance offence” for Part XII.2, as a repeal marker (2001, c. 32, s. 12), and subsection 462.48(1) defines the term for the purposes of section 462.48. The resolution rule reads the scope a definition states and not its status, and it ranks nothing between two local scopes, so 1 use resolves to two term nodes: `462.48/1.1/a` “…a designated substance offence;…”. Only subsection 462.48(1) is in force, so the two do not compete as law; the rule is not refined here, and the use is reported.

## M3-F413 — Two local definitions of “property”: section 428 (for Part XI) and subsection 430(4.101) (for subsection 430(4.1))

**Kind:** ambiguous use (reported, not decided).
**Provision:** `CriminalCode/430/4.101`.

Section 428 defines “property” for the purposes of Part XI (“real or personal corporeal property”), and subsection 430(4.101) defines it again for the purposes of subsection 430(4.1) (the buildings, structures, objects and cemeteries of its paragraphs (a) to (d)). Both stated scopes are local, and the resolution rule displaces an Act-wide definition by a local one without ranking two local scopes, so 1 use resolves to two term nodes of different meaning: `430/4.1` “…Everyone who commits mischief in relation to property described in any of paragraphs (4.101)(a) to (d), if the co…”. The text itself describes the property by paragraphs (4.101)(a) to (d), and that definition is the narrower one, but ranking a subsection scope above a Part scope would refine the stated rule; that is left to the reader, and the use is reported, not decided.

## M3-F414 — Conditional definition: s. 2.1 “authorization”, “licence”, “registration certificate”

**Kind:** conditional definition (condition not evaluated).
**Provision:** `CriminalCode/2.1`.

Section 2.1 gives these words the meaning in subsection 84(1) only “when used in relation to those words and expressions” (the firearm terms). 11 tranche 5 uses are governed only by this conditional definition: `321/def/revenue-paper` “…eans paper that is used to make stamps, licences or permits or for any purpose connected…”; `353/5/def/licence` “…licence includes any authorization. (licence)…”; `394/1` “… person who is the holder of a lease or licence issued under an Act relating to the min…”; `394/1/a/i` “…ained under or reserved by the lease or licence, or…”; `394/1/a/ii` “…ined or rights reserved by the lease or licence; or…”; `394/1/b` “…le minerals obtained under the lease or licence.…”; `402.1` “…mber, health insurance number, driver’s licence number or password.…”; `445.2/3/c` “…of the cetacean’s welfare pursuant to a licence issued by the Lieutenant Governor in Co…”; `445.2/3.1` “…cting scientific research pursuant to a licence issued by the Lieutenant Governor in Co…”; `445.2/4` “…s the performance is authorized under a licence issued by the Lieutenant Governor in Co…”; `457/2/c` “…any person acting under a contract or licence from the Bank of Canada or Royal Canadi…”. They are the licences made of revenue paper (section 321), the authorization that a licence for automobile master keys includes (subsection 353(5)), mining licences (section 394), a driver’s licence number (section 402.1), licences for cetaceans (section 445.2) and a licence to reproduce bank notes (section 457): none relates a word or expression to the firearm terms of subsection 84(1), so the condition appears unmet; the kernel records the conditional link and does not evaluate the condition.

## M3-F415 — Uses that resolve to a repealed definition

**Kind:** use resolved to a repealed definition (reported, not decided).
**Provision:** `CriminalCode/342.1/2/def/data`.

2 uses in tranche 5 text resolve to a term node whose definition the consolidation prints only as its repeal marker. The resolution rule reads the scope a definition states and not its status, and the lead-in the marker stands under still states one. A repealed definition gives the word no meaning: where the last column has no definition in force, the word bears its ordinary meaning unless a reader decides otherwise. The uses are listed (`repealed_uses_exact`), and the rule is not changed.

| Term | Repealed definition | As printed | Uses | Provisions | Definition in force that also governs |
|---|---|---|---|---|---|
| data | `342.1/2/def/data` | “data[Repealed, 2014, c. 31, s. 16]” | 1 | `342.1/2/def/computer-service` | none |
| designated substance offence | `462.3/1/def/designated-substance-offence` | “designated substance offence[Repealed, 2001, c. 32, s. 12]” | 1 | `462.48/1.1/a` | `462.48/1` |

## M3-F416 — Definitions whose own text uses the defined term

**Kind:** self-use (catalogue).
**Provision:** `CriminalCode/2`.

14 uses lie inside a definition of the term that governs them. The mechanical resolution is circular there; the word in the definiens bears its ordinary sense, which is interpretation.

| Definition text | Surface | Context |
|---|---|---|
| `321/def/break/a` | break | …to break any part, internal or externa… |
| `327/4/a` | device | …a component of a device; and… |
| `339/6/def/lumber` | lumber | …spar, shingle bolt, sawlog or lumber of any description; (bois)… |
| `342.2/4/a` | device | …a component of a device; and… |
| `376/3/def/mark` | mark | …mark means a mark, brand, seal, wrapper or desi… |
| `376/3/def/stamp` | stamp | …eans an impressed or adhesive stamp used for the purpose of reven… |
| `400/2` | company | … syndicate, body corporate or company, whether existing or proposed… |
| `417/3` | distinguishing mark | …, distinguishing mark means a distinguishing mark that is appropriated for use … |
| `428` | property | …ns real or personal corporeal property.… |
| `445.01/4/def/service-animal` | service animal | …een trained by a professional service animal institution to assist a perso… |
| `445.2/1` | cetacean | …an includes any member of the cetacean order, including a whale, dol… |
| `448/def/current` | current | …current means lawfully current in Canada or elsewhere by vir… |
| `462.3/1/def/judge` | judge | …s defined in section 552 or a judge of a superior court of crimin… |
| `462.371/1` | order | … this section, order means an order made under section 462.37 or … |

## M3-F417 — Definitions naming a different number of terms in the two versions

**Kind:** bilingual definition asymmetry (catalogue).
**Provision:** `CriminalCode/2`.

At these tranche-5 definition sites the versions name different numbers of terms (the French often gives two equivalents for one English term), or only one version has a term node at the site (the one-language finding lists those). Term nodes are kept per language; pairing is by site.

| Site | English terms | French terms |
|---|---|---|
| `361/1` | — | faux semblant, faux prétexte |
| `362/5` | cheque | — |
| `364/3` | cheque | — |
| `462.3/1/def/designated-substance-offence` | designated substance offence | — |
| `462.3/1/def/enterprise-crime-offence` | enterprise crime offence | — |
| `462.3/1/def/fr-infraction-de-criminalite-organisee` | — | infraction de criminalité organisée |
| `467/2` | trade combination | entente industrielle, coalition industrielle |

## M3-F418 — Tranche-5 definition sites with a term node in one language only

**Kind:** bilingual definition asymmetry.
**Provision:** `CriminalCode/362/5`.

At these tranche-5 definition sites only one language has a term node. Where the other version has the unit but the definition index does not recognize its lead-in, nothing is inferred: the asymmetry is recorded, and term nodes stay per language.

| Site | Language | Terms | The other version |
|---|---|---|---|
| `362/5` | English | “cheque” | the French unit exists, but the definition index records no terms for it (“Au présent article, est assimilée à un chèque une lettre de change tirée sur toute institution où il est de pr…”) |
| `364/3` | English | “cheque” | the French unit exists, but the definition index records no terms for it (“Au présent article, est assimilée à un chèque une lettre de change tirée sur toute institution où il est de pr…”) |
| `462.3/1/def/designated-substance-offence` | English | “designated substance offence” | the consolidation has no French unit at this path; the French version’s repealed definitions under `462.3/1/def` are keyed `462.3/1/def/designated-drug-offence`, `462.3/1/def/fr-infraction-de-criminalite-organisee` |
| `462.3/1/def/enterprise-crime-offence` | English | “enterprise crime offence” | the consolidation has no French unit at this path; the French version’s repealed definitions under `462.3/1/def` are keyed `462.3/1/def/designated-drug-offence`, `462.3/1/def/fr-infraction-de-criminalite-organisee` |
| `361/1` | French | “faux semblant”, “faux prétexte” | the English unit exists, but the definition index records no terms for it (“A false pretence is a representation of a matter of fact either present or past, made by words or otherwise, t…”) |
| `462.3/1/def/fr-infraction-de-criminalite-organisee` | French | “infraction de criminalité organisée” | the consolidation has no English unit at this path; the English version’s repealed definitions under `462.3/1/def` are keyed `462.3/1/def/designated-drug-offence`, `462.3/1/def/designated-substance-offence`, `462.3/1/def/enterprise-crime-offence` |

<!-- end of generated M3 tranche-5 findings -->

<!-- M3 later findings from M3-F419: generated by tools/m3_faults.py; do not edit by hand -->

## M3 later findings on tranche 2 (Criminal Code)

Findings on tranche 2 made after a later tranche was numbered: **1** (M3-F419). They stand here, at the end of the catalogue as it then was, so that no other ID moves.

## M3-F419 — “passport” used in tranche 2 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/83.3/11.1`.

1 occurrence at `83.3/11.1`. The Code defines “passport” at `57/5` (scope: `57`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “… the person deposit, in the specified manner, any passport or other travel document issued in their name tha…”

<!-- end of generated M3 later findings from M3-F419 -->

<!-- M3 later findings from M3-F420: generated by tools/m3_faults.py; do not edit by hand -->

## M3 later findings on tranche 4 (Criminal Code)

Findings on tranche 4 made after a later tranche was numbered: **2** (M3-F420–M3-F421). They stand here, at the end of the catalogue as it then was, so that no other ID moves.

## M3-F420 — “document” used in tranche 4 outside every definition’s scope

**Kind:** used-but-undefined.
**Provision:** `CriminalCode/276.03/1`.

16 occurrences at `276.03/1`, `276.07/1`, `276.11/1`, `278.18/1`, `278.27/1`, `278.32/1`, `278.36/1`, `279.03/1`, `279.03/1`, `279.03/1`, `279.03/2`, `279.03/2`, `279.03/2`, `279.04/2/d`, `320.33`, `320.33`. The Code defines “document” at `241.4/4` (scope: `241.4/2`); `321/def/document` (scope: Part IX); `487.011/def/document` (scope: `487.011`, `487.012`, `487.013`, `487.0131`, `487.014`, `487.0141`, `487.015`, `487.016`, `487.017`, `487.018`, `487.019`, `487.0191`, `487.0192`, `487.01921`, `487.0193`, `487.0194`, `487.0195`, `487.0196`, `487.0197`, `487.0198`, `487.0199`); `488.01/1/def/document` (scope: `488.01`, `488.02`); `488.1/1/def/document` (scope: `488.1`); no stated scope reaches these sites, so no definition governs them and the word bears its ordinary meaning unless a reader decides otherwise. Contexts: “…A person shall not publish in any document, or broadcast or transmit in any way, any of the …” / “…A person shall not publish in any document, or broadcast or transmit in any way, any of the …” / “…A person shall not publish in any document, or broadcast or transmit in any way, any of the …” / “…No person shall publish in any document, or broadcast or transmit in any way, any of the …” / …

## M3-F421 — Uses that resolve to a repealed definition

**Kind:** use resolved to a repealed definition (reported, not decided).
**Provision:** `CriminalCode/214/def/aircraft`.

42 uses in tranche 4 text resolve to a term node whose definition the consolidation prints only as its repeal marker. The resolution rule reads the scope a definition states and not its status, and the lead-in the marker stands under still states one. A repealed definition gives the word no meaning: where the last column has no definition in force, the word bears its ordinary meaning unless a reader decides otherwise. The uses are listed (`repealed_uses_exact`), and the rule is not changed.

| Term | Repealed definition | As printed | Uses | Provisions | Definition in force that also governs |
|---|---|---|---|---|---|
| aircraft | `214/def/aircraft` | “aircraft[Repealed, 2018, c. 21, s. 13]” | 2 | `231/5/a`, `244.2/2` | none |
| child | `214/def/child` | “child[Repealed, 2002, c. 13, s. 9]” | 39 | `214/def/abandon/a`, `214/def/abandon/b` ×2, `214/def/guardian`, `215/1/a`, `215/4/b` ×4, `215/4/c` ×2, `215/4/d`, `218`, `222/5/d`, `223/1`, `223/2` ×2, `228/continued`, `233` ×2, `238/1` ×2, `238/2` ×2, `242` ×3, `243` ×2, `278.1/def/record`, `282/1` ×4, `283/1` ×5 | none |
| vessel | `214/def/vessel` | “vessel[Repealed, 2018, c. 21, s. 13]” | 1 | `244.2/2` | none |

<!-- end of generated M3 later findings from M3-F420 -->
