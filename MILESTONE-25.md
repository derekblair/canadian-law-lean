# Milestone 25 — M3 tranche 2: data layer (Parts II, II.1, III, IV)

**Status: tranche-2 nodes, cross-references and definition graph generated
offline; tranche-1 data, Lean, faults and paper statistics reproduce
byte-identically. The Lean layer, faults catalogue, paper and release gate are
the next milestones.**

## Scope

Tranche 2 is the tranche plan's second tranche: Part II (Offences against
public order), Part II.1 (Terrorism), Part III (Firearms and other weapons)
and Part IV (Administration of justice), ss. 46–149 with the terrorism and
weapons provisions inserted between. The tranche map
(`data/m3/tranches.json`) is unchanged from tranche 1.

## Predecessor WIP, reviewed and kept

The capped predecessor lane left uncommitted work: `tools/m3_tranches.py`
(the tranche join model), multi-tranche generalizations of
`tools/m3_extract.py`, `m3_references.py` and `m3_citations.py`, and generated
`data/m3/tranche2/{nodes,references}.json`. All of it is reviewed and kept:
the join model (tranche n appends to the joined catalogue; earlier positions
and certificates stay valid; tranche 1 keeps its original locations and
namespace) is the architecture this tranche builds on. The predecessor's
unbounded `decide +kernel` whole-corpus experiments (`.work/exp/E2.lean` and
successors, blocked 1 h 40 m+) are dropped, not rerun; every kernel certificate
in this tranche is chunked, following the tranche-1 edge/term/use chunk
convention.

## Grammar and census repairs (this milestone)

The predecessor's tranche-2 references left 7 unresolved citations (2 EN,
5 FR). Each was investigated against the pinned XML:

- **In-text definitions were invisible to the resolver.** The census recorded
  defined terms only for `Definition` elements. The census now also records
  the terms of in-text definitions (a unit whose own text defines a marked
  term: "In this section, essential infrastructure means …", 52.1(2);
  "Au présent article, combat concerté s'entend …", 83(2); section-level
  82.2), using the same rule as the definition index. The resolver's
  definition lookup and "this definition" self-reference accept those units.
  This resolves EN/FR 52.1(6) and FR 83(2).
- **English "the definition of X"** (83.02(a), "the definition of terrorist
  activity"): the lead grammar now treats the "of" as introducing the term
  name. The reviewed anaphor "of that term" is matched first, unchanged.
- **Abbreviated range ends inside a definition** ("subparagraphs (a)(i) to
  (ix) of the definition …"): a range end now also resolves against the first
  designator's parent, not only the definition container. EN and FR 83.02(a).
- **French definition location at a paragraph** ("la définition de
  infrastructure essentielle à l'alinéa (2)i)", 52.1(6)): the location grammar
  accepts `alinéa`; the definition containing the located unit is found by
  ancestry.
- **Reviewed instrument anaphora** ("le paragraphe 15(2) de cette dernière",
  117.13(1)): a new guarded table `INSTRUMENT_ANAPHORA`, parallel to the
  existing reviewed anaphora tables, records the tail and its instrument (the
  Export and Import Permits Act, named earlier in the same provision; English
  writes "subsection 15(2) of that Act"). The edge stays anaphoric-external.
- **One genuine source defect remains unresolved, and is fault-reported:**
  FR 83.31(3)(b)(i) cites "l'alinéa 83.3(5)b)", but the French consolidation
  encodes 83.3(5) as run-in text with no paragraphs (the English prints
  paragraphs (a) and (b)). The designator is not in the French census; nothing
  is guessed. The English parallel resolves to 83.3(5)(b).

The definition graph's pointer rule was aligned with the stated Lean rule
(`pointedGoverning`): a cited unit inside an in-text definition names that
definition (52.1(6)'s mention of "essential infrastructure"). Incorporation
links now cover only the terms the adoption clause governs (98(2): "break has
the same meaning as in section 321, and place means …" — place states its own
meaning).

Every repair was checked against tranche 1: `nodes.json`, `references.json`,
`definitions.json`, all generated Lean, the FAULTS.md M3 block and
`paper/m3-statistics.tex` regenerate byte-identically. Only `census.json`
changes (the in-text term inventory, whole Code).

## Counts (offline, pinned data)

- Nodes: 1,640 English + 1,549 French = 3,189. Joined catalogue through
  tranche 2: 4,578 nodes.
- Citation occurrences: 866 English / 810 French. Internal edges 1,041 / 979
  (including 11 / 11 into tranche-1 nodes); forward 300 / 300 into tranches
  4–11; external 88 / 87; unresolved 0 / 1 (the 83.3(5)b) defect).
- Promoted edges: 77 per language — tranche 1's forward edges into tranche 2,
  now resolved against the joined catalogue.
- Repealed targets: 21 per language (1 internal: 117.11 cites the repealed
  s. 97; 20 forward range members).
- Bilingual citation differences: 37 section-level, 76 node-level. Reviewed:
  9 sections carry individual structural stories; 28 are the systematic
  drafting-style difference (English repeats a numbered citation where French
  uses anaphora). All are catalogue findings, not errors.
- Definition graph: 130 new term nodes (65 English: 58 defined in tranche 2,
  2 in tranche 4, 5 in tranche 5, reaching tranche 2 by scope/incorporation;
  65 French parallel), joining tranche 1's 311 for 441 total. 3,201 English
  use sites (3,190 scope, 6 mention, 3 pointer, 2 external). Findings: 351
  ungoverned uses (23 lemmas), 2 ambiguous (the s. 2 / s. 22(3) "counsel"
  homonym), 28 self-uses, 2 defined-but-unused, 56 surfaces defined only for
  later tranches (1,298 occurrences), 7 bilingual term-count sites, 9
  incorporations (all mirrored in French).
- Unit-structure asymmetries: 44 roots, all English-only units (continued
  text, paragraph/subparagraph splits the French prints run-in).

## Next

Lean layer (`CanadianLaw/CriminalCode/Tranche2/`, namespace
`CanadianLaw.CriminalCode.Tranche2`): chunked kernel certificates over the
joined catalogue, promoted-edge certificates, tranche-2 definition graph;
tranche-1 modules stay byte-identical. Then the tranche-2 FAULTS block, paper
section and PDF, and the full release gate.