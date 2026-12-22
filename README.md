# Canadian constitutional law in Lean 4

The constitutional corpus is complete. Every document named in the schedule to
the Constitution Act, 1982 — section 52(2)(a) and (b), all 30 schedule rows —
is present in English and French and traced to its root, and the headline
theorem `section52_ab_full_document_coverage` proves no row is pending.
2,633 provision nodes, 1,715 checked reference edges, bilingual pairing
theorems, standard axioms only, fully machine-checked with no gaps.

What is proved is the structural and reference layer: which provisions exist,
in which language, with what status, and where every cross-reference points —
plus a bounded semantic slice (division of powers classes, amendment
thresholds, Senate and Commons arithmetic). The legal meaning of the
provisions is not formalized, and no theorem here says what the law requires.
Using Lean is not the same as formally verifying the law; the exact trust
boundary is stated in [What is checked](#what-is-checked) below.

The Criminal Code is now being built the same way, Part by Part; Parts I to
XIII (ss. 1–467.2) have landed with their definition graphs
kernel-resolved.

M3 begins the **Criminal Code** (R.S.C. 1985, c. C-46), built in tranches by Part
([PIN-MANIFEST-M3.md](PIN-MANIFEST-M3.md)). Tranche 1 pins the English and French
Justice Laws consolidation, current to 2026-07-18: the XML, the full-text HTML and
the index pages. It builds the short title, the interpretation provisions and
Part I (ss. 1–45) as **708 English and 681 French provision nodes**, with
pair-completeness certificates and exact one-language exceptions.

Its citation layer classifies 307 English and 306 French occurrences, and none
is unresolved. Internal edges are M1 `ResolvedReference`s. Forward edges into
later Parts are typed and checked against the whole-Code census.

The definition graph resolves **831 Part I use sites** to 151 English term
nodes. For every use, the kernel recomputes the resolution from the definitions'
stated scopes. The findings are M3-F001–M3-F034 in [FAULTS.md](FAULTS.md). They
include terms defined but unused, terms used but undefined, homonyms,
conditional definitions, and bilingual structure asymmetries.

Tranche 2 adds **Parts II, II.1, III and IV (ss. 46–149)** as **1,640 English
and 1,549 French provision nodes**, a layer over the joined catalogue of
**4,578 nodes**: tranche 1's nodes keep their positions and every tranche-1
certificate is reused, never re-checked. The kernel checks that the new
section nodes are exactly the census sections of these Parts, that no two
joined nodes share a coordinate, and that every parent resolves. Pairing
gives 1,549 pairs; 91 keys are English-only (continued text and finer
paragraph, subparagraph and clause divisions), none French-only.

Its citation layer classifies 866 English and 810 French occurrences: 2,020
internal edges, built as `ResolvedReference`s over the joined catalogue; 154
of tranche 1's forward edges, now resolved; 600 typed forward edges into
later Parts; 175 external; and **one unresolved** French citation (83.31(3)(b)(i)
cites “alinéa 83.3(5)b)”, which the French consolidation does not print as a
paragraph). In each language 21 edges target repealed text; they are kept,
with the target status recorded.

The definition graph grows to 441 term nodes and resolves **3,201 further use
sites**. Every kernel certificate of the tranche is chunked, and the kernel
reaches a catalogue node by block arithmetic instead of walking the list.
The findings are M3-F035–M3-F159 in [FAULTS.md](FAULTS.md): the unresolved
citation, citations of repealed text, bilingual citation and structure
asymmetries, and the tranche-2 definition-graph catalogue.

Tranche 3 adds **Parts V, VI and VII (ss. 150–213)** as **1,138 English
and 1,135 French provision nodes**, a layer over the joined catalogue of
**6,851 nodes**. Pairing gives 1,126 pairs; 12 keys are English-only and 9
French-only (the four subsection 164(8) definitions, keyed differently in the
two versions; continued text; and finer divisions at ss. 161(2) and 207.1(1)(d)).

Its citation layer classifies 641 English and 636 French occurrences: 1,290
internal edges, built as `ResolvedReference`s over the joined catalogue; 26
of tranche 1's forward edges (subsection 7(4.1)), now resolved; 500 typed
forward edges into later Parts; 128 external; and **eight unresolved**
citations (paragraph 161(1.1)(d) cites subsections of section 212, which the
consolidation prints only as its repeal marker). In each language 3 edges
target repealed text; they are kept, with the target status recorded.

The definition graph grows to 565 term nodes and resolves **1,933 further use
sites**. The findings are M3-F160–M3-F235 in [FAULTS.md](FAULTS.md): the
unresolved citations, citations of repealed text, bilingual citation and
structure asymmetries, and the tranche-3 definition-graph catalogue.

Tranche 3's toolchain corrects two tranche-2 modules, which are regenerated
and rebuilt with it: `Tranche2/References.lean` (2,038 internal and 616 forward
edges: the citation grammar now reads historical glosses, list connectors and
instruments introduced by a parent unit) and `Tranche2/Definitions.lean`
(134 new term nodes: the definition index now reads “have the same meanings
as”). The tranche-2 findings are then M3-F035–M3-F159 and the tranche-3
findings M3-F160–M3-F235.

Tranche 4's scope rule corrects the stated scope of one term node in each of
tranches 2 and 3, whose `Definitions.lean` modules are regenerated and
rebuilt with it: the definition index no longer reads the citations of an
opening exception clause as a definition's scope, and reads the purpose clause
that follows the definiendum. The term node of subsection 136(2) states the
scope of section 136 and that of subsection 153.1(2) the scope of section
153.1. With them tranche 2 has 445 term nodes, 3,206 use sites, 356 ungoverned
uses, 13 ambiguous uses (the two of “counsel” and eleven of “evidence” in
section 136), 29 self-uses and 5 defined-but-unused term nodes, and tranche 3
has 507 ungoverned uses. No term node was added or removed.

Tranche 4 adds **Parts VIII and VIII.1 (ss. 214–320.4)** as **1,618 English
and 1,616 French provision nodes**, a layer over the joined catalogue of
**10,085 nodes**. Pairing gives 1,613 pairs; 5 keys are English-only and 3
French-only (the three repealed definitions of section 214 — aircraft, operate
and vessel — which the two versions key differently, and continued text that
the French prints run-in).

Its citation layer classifies 699 English and 681 French occurrences: 2,237
internal edges, built as `ResolvedReference`s over the joined catalogue; 354
of the forward edges of tranches 1 to 3 (124, 46 and 184), now resolved; 152
typed forward edges into tranches 5–11; 2 external (section 2 of the
*Accessible Canada Act*); and **two unresolved** citations, one per language
(paragraph 286.1(3)(b) cites subsection 212(4), which the consolidation prints
only as its repeal marker). In each language 5 edges target repealed text;
they are kept, with the target status recorded.

The definition graph grows to 690 term nodes and resolves **3,328 further use
sites**. Subsection 273.1(1) gives “consent” for the purposes of sections 271,
272 and 273, where the word does not occur: with the scope rule its term node
states that scope and governs no use. The findings are M3-F236–M3-F308 in
[FAULTS.md](FAULTS.md): the unresolved citation, citations of repealed text,
22 sections whose versions cite different targets, bilingual structure
asymmetries, two homonyms (“counsel” and “guardian”), three uses followed by a
pointer to a unit that defines the term nowhere, and the tranche-4
definition-graph catalogue.

Tranche 5 adds **Parts IX to XIII (ss. 321–467.2)** — property offences, fraud,
mischief, currency, proceeds of crime, attempts and conspiracies — as **1,546
English and 1,520 French provision nodes**, a layer over the joined catalogue of
**13,151 nodes**. Pairing gives 1,517 pairs; 29 keys are English-only and 3
French-only (paragraphs and continued text that one version sets apart and the
other runs in, most of them in Part XII.2, and three repealed definitions of
subsection 462.3(1)).

Its citation layer classifies 599 English and 556 French occurrences: 1,550
internal edges, built as `ResolvedReference`s over the joined catalogue; 330
of the forward edges of tranches 1 to 4 (68, 64, 156 and 42), now resolved; 54
typed forward edges into tranches 6–11; 62 external; and **two unresolved**
citations, one per language (paragraph 462.33(10)(a) cites “paragraph
462.43(a)”, but section 462.43 is divided into subsections and its only
paragraph (a) stands under subsection (1)). In each language one edge targets
repealed text (section 444, inside the range that subsection 429(2) cites); it
is kept, with the target status recorded.

The definition graph grows to 846 term nodes and resolves **3,316 further use
sites**. The findings are M3-F309–M3-F418 in [FAULTS.md](FAULTS.md): the
unresolved citation, the citation of repealed text, 22 sections whose versions
cite different targets, bilingual structure asymmetries, three words with two
definitions in reach (“counsel”, “property” and “designated substance
offence”), two uses that resolve to a repealed definition, and the tranche-5
definition-graph catalogue.

Tranche 5's toolchain corrects the definition index, and the three earlier
`Definitions.lean` modules it reaches (tranches 2 to 4) are regenerated and
rebuilt with it. The index had missed the definitions that the source marks as
references (“In this section, computer data has the same meaning as in
subsection 342.1(2)”). Tranche 2 gains “passport” (subsection 57(5)) and tranche
4 “document” (subsection 241.4(4), with the definition of section 321 it
adopts). With them tranche 2 has 447 term nodes, 3,216 use sites and 357
ungoverned uses; tranche 4 has 696 term nodes, 3,345 use sites and 1,158
ungoverned uses. No use that was resolved before is resolved differently. The
correction and a new exact list, the uses that resolve to a repealed definition
(42 in tranche 4), add three findings on these tranches, M3-F419–M3-F421.

M2e closes the last pending schedule row. The Manitoba Act, 1870 (row 2) was
held back by one link: the pre-repeal wording of RSC 1927 c. 124 ss. 19–20,
the last statutory successors of its s. 32. RSC 1906 c. 99 is openly digitized,
and official King's Printer reprints of the 1927 chapter supply ss. 19–20.
Transcribed from page images, they agree word for word and mark for mark with
1906 ss. 21–22, at a reprint fidelity measured against the actual 1927 print
([source review](M2E-SOURCE-REVIEW.md), [collation](data/m2e/continuity.md)).
Manitoba now has **120 DERIVED nodes (60 English, 60 French)** built from the
M2c reviewed bilingual base, with the 1877 boundary description, the CA1982 long
title and the repeals of ss. 20, 35 and 36 applied, and a recorded status basis
for every node ([decisions](data/m2e/manitoba-decisions.json)).

The corpus contains **2,633 provision/version and structural nodes across 32
document identities**: 889 unchanged M1 nodes and 1,744 nodes from the 29
scheduled documents other than CA1867, which M1 supplies. Every schedule row is
now represented: row 1 by M1 and rows 2–30 by closed packages. M2b closed eight of the nine documents M2 left pending; M2c narrowed
Manitoba's gap and M2d recorded its exact blocker.

Texts added after M1 are labelled **DERIVED consolidations**, with pinned sources,
amendment chains, language authority and editorial status qualifications. They
are not presented as Justice Laws current consolidations. The nine follow-up
verdicts appear in [M2B-COVERAGE.md](M2B-COVERAGE.md).

The joined reference layer contains **1,166 occurrences and 1,715 checked target
edges**, including 192 former M1 external mentions promoted through their schedule
rows. It retains 355 typed external mentions, none of them to a pending document.
All **53 original M2 pending occurrences** now resolve
([M2B-MENTION-REVIEW.md](M2B-MENTION-REVIEW.md)), as do the 13 retained
Manitoba-related mentions ([M2C-MENTION-REVIEW.md](M2C-MENTION-REVIEW.md)).

The headline theorem is
`CanadianLaw.ScheduledCoverage.section52_ab_full_document_coverage`.
It states that the schedule rows are exactly 1–30; proves the M1 section
52(2)(a) roots and every scheduled root are present; traces every joined node to
those documents; and shows that no row is pending. Source closure, exhaustive
transcription and interpretation remain external judgments.

See [PIN-MANIFEST-M2.md](PIN-MANIFEST-M2.md) for the full inventory,
[M2B-INTEGRATION-REVIEW.md](M2B-INTEGRATION-REVIEW.md) for author-team review,
and [M2-REFERENCE-REVIEW.md](M2-REFERENCE-REVIEW.md) and
[M2-FAULT-DETAILS.md](M2-FAULT-DETAILS.md) for reference qualifications.
Earlier M1/M2 completion tokens remain historical records. The following M1
results remain preserved as an exact corpus prefix.

M1 models the Justice Laws office consolidation of the Constitution Act, 1867
(English), Constitution Act, 1982 (English/French, including the Charter), and
Canada Act 1982 (English/French). Lean is pinned to **v4.35.0**, using its
bundled core and Std libraries with no external packages.

The snapshot contains **889 provision/version and structural nodes**, including
293 section instances representing 224 distinct Act-qualified sections. It retains
repealed and spent text, all six 1867 schedules, and the 1982 modernization table.
The official PDF and HTML section inventories agree in every Act/language group.

The reference layer records **358 internal occurrences and 485 resolved target
links**, plus **277 typed external mentions**. Every internal link carries
kernel-checked source identity, target identity, language, and status. The
bilingual model pairs 230 nodes and checks their numbering, hierarchy and status.
Literal reference target sets agree at 228 keys; two documented exceptions are
preserved and checked rather than silently altered.

The semantic slice covers federal/provincial power classes and residual POGG,
s. 92A, Charter headings, amendment subjects and thresholds, declaration expiry
and re-enactment, qualified legislative duration, Senate arithmetic and the
Commons floor. The source's s. 37 allocations sum to 309 although its sentence
states 308; a theorem verifies the discrepancy without changing the source.

Read [CONTENTS.md](CONTENTS.md) for the module catalogue,
[PIN-MANIFEST.md](PIN-MANIFEST.md) for exact scope and counts,
[FAULTS.md](FAULTS.md) for M1 to M3 findings and qualifications, and the
[preprint](paper/preprint.pdf) for the methods and trust boundary.

## Build and reproduce

With the already installed pinned toolchain:

```sh
lake build
lake env lean CanadianLaw/Audit.lean
```

The full offline release check regenerates data, checks that generated files
were already current, runs a clean build, audits every named theorem, and checks
the paper PDF:

```sh
python3 tools/verify.py
```

It writes evidence to `verification/`. The source and corpus generators use only
the Python standard library. `pdftotext` is required for the PDF inventory check;
the paper uses an existing Tectonic installation in cached-only mode. No script
installs a toolchain, downloads a dependency, or fetches a Mathlib cache.

## What is checked

The kernel checks the recorded structure, target resolutions and statuses,
bilingual structural correspondence, explicit reference-graph exceptions, and
the stated finite and arithmetic models. SHA-256 file verification, source
extraction, reference identification and legal classification are reproducible
external steps, not kernel proofs of natural-language interpretation.
Interpretation remains human.

CanLII returned HTTP 403. The owner expressly substituted the official PDF
inventory comparison; [the source-gate history](data/m2c/prior-source-gates.md) retains the superseded access
record. The PDF is marked current to January 1, 2024; inventory agreement does
not establish complete textual identity with the later-modified HTML page.
