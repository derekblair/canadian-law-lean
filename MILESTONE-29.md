# Milestone 29 — M3 tranche 5: Parts IX to XIII

**Status: the whole Criminal Code layer, tranche 5 included, builds from
nothing in this lane with exit 0 and the full kernel check (no `sorry`). Its named
theorems pass the axiom audit by the gate's own rule. The faults block, the
statistics and the paper section are generated, and the paper is built and
inspected. The library-wide release gate does not fit this lane and was not run,
so the tranche ends PARTIAL on that one item.**

This milestone is the work of one lane in a fresh worktree of `main` at
`7bd87e9` (tranche 4 and the settlement of F1 to F3). Nothing was inherited: no
WIP, no build product.

## Scope

Tranche 5 is the tranche plan's fifth tranche: Part IX (offences against rights
of property), Part X (fraudulent transactions relating to contracts and trade),
Part XI (wilful and forbidden acts in respect of certain property), Part XII
(offences relating to currency), Part XII.1 (repealed), Part XII.2 (proceeds of
crime) and Part XIII (attempts, conspiracies, accessories), sections 321 to
467.2. It is one tranche; tranche 6 (Parts XIV, XV and XV.1) is not in this
branch.

| | |
|---|---|
| Nodes | 1,546 English + 1,520 French = 3,066, in 221 section nodes per language (18 repealed) |
| Joined catalogue | 13,151 nodes |
| Pairing | 1,517 pairs; 29 English-only and 3 French-only keys |
| Citations | 599 / 556 occurrences: 1,550 internal (801 / 749), 330 promoted (165 / 165), 54 forward (27 / 27), 62 external (31 / 31), 2 unresolved (1 / 1) |
| Definition graph | 846 term nodes (75 new English, all defined in tranche 5); 3,316 use sites |
| Lean layer | `CanadianLaw/CriminalCode/Tranche5/`, 10 files, 4,829 named theorems |
| Findings | M3-F309–M3-F418 (110), and M3-F419–M3-F421 (3) on tranches 2 and 4; catalogue 483 = 62 + 421 |

## The data layer

The pipeline of tranches 1 to 4 generated the tranche's nodes and citations
unchanged. The definition index had to be corrected (next section). Three checks
were made on the data, beyond the generators' own assertions:

- **The text, against the second rendering.** The pinned full-text HTML prints the
  same consolidation, and the generators use it only for its currency date. Every
  tranche-5 node with text of its own (1,433 English, 1,407 French) occurs in it,
  in document order. Between them it prints only marginal notes, labels, defined
  terms, Part numbers and amendment history, so no provision is missing. Tranches 2
  to 4 give the same result. The comparison ignores white space. Its script is not
  in the branch.
- **Citation recall.** All 56 `XRefExternal` spans of the tranche-5 nodes lie inside
  one of the 1,155 parsed citations (the source marks no internal reference here),
  and no head word followed by a number ("section 271", "paragraphe (2)") lies
  outside one. The 36 bare three-digit numbers outside a citation are the sections
  of amending Acts in repeal notes, and amounts of money.
- **The 22 sections whose versions cite different targets** were read in both
  languages. Each is a difference of drafting, not a gap of the grammar. One is
  a likely slip in the English: subsection 462.33(3.01) speaks of a restraint
  order "issued under subsection (1)", though subsections (1), (8), (9) and (10)
  all place the order under subsection (3) (its finding says so).

## The definition index, and what it corrects

The index had read a provision as defining a term only where the source marks
the word as a defined term. Where a provision adopts another definition, the
source may mark the word as a reference instead: "In this section, computer data
has the same meaning as in subsection 342.1(2)" (subsection 430(8)). The index
passed over those provisions. Tranche 5 has two, and without them it would have
reported "vessel" in subsection 335(1) and "computer data" in section 430 as
governed by no definition.

The rule, in `tools/m3_extract.py`:

- a reference mark that the adopting words follow directly ("has the same
  meaning as", "s'entend au sens de") marks the term defined. Of the 26
  reference marks in tranche-5 text, 4 are of this kind; the other 22 stand
  where a term is used or its definition is cited, and stay out of the index;
- in French, the defining words may come before the term: "on entend par
  infraction désignée …" (subsection 462.48(1)).

It adds 13 sites to the index of the whole Code (6 English, 7 French), each with
the scope its text states, and removes or changes none: 57(5), 241.4(4), 335(2),
430(8), 729.1(2) and 811.1(2) in both languages, and the French 462.48(1). The
Code itself treats 57(5) as a definition: subsection 56.1(3) cites it for
"passport" ("as defined in subsection 57(5)"), and that use now resolves to it.

Three built tranches change. No use that was resolved before is resolved
differently.

| | Before (`main`) | Now |
|---|---|---|
| Tranche 2: joined term nodes | 445 | 447 ("passport", 57(5)) |
| Tranche 2: use sites | 3,206 | 3,216 (ten of "passport") |
| Tranche 2: ungoverned uses | 356 | 357 (subsection 83.3(11.1)) |
| Tranche 3: joined term nodes | 565 | 567 (tranche 2's two; nothing else changes) |
| Tranche 4: joined term nodes | 690 | 696 (with "document", 241.4(4), and section 321's, which it adopts) |
| Tranche 4: use sites | 3,328 | 3,345 (seventeen of "document") |
| Tranche 4: ungoverned uses | 1,142 | 1,158 (sixteen of them) |
| Tranche 4: terms defined only elsewhere | 31, 574 occurrences | 29, 556 ("document" and "documents" leave the list) |

`Tranche2/Definitions.lean`, `Tranche3/Definitions.lean` and
`Tranche4/Definitions.lean` are regenerated. Term nodes after an added one take
the next ids. Tranche 1's counts, terms and uses do not change. Its two whole-Code
files do: `data/m3/census.json` records the terms of the 13 units, and
`data/m3/definitions.json` indexes the 13 sites, names them in the
used-but-undefined records of "document", "documents" and "vessel", and gains an
empty list of uses that resolve to a repealed definition.

## Uses that resolve to a repealed definition

The resolution rule reads the scope a definition states, not its status. A
repealed definition is printed as its repeal marker, under a lead-in that still
states a scope, so a use can resolve to it. Tranche 4 has 42 such uses ("child",
"aircraft" and "vessel" in section 214), which no list showed. Tranche 5 has 2:
"data" in the definition of "computer service" (subsection 342.1(2)), and
"designated substance offence" in paragraph 462.48(1.1)(a), which a definition in
force also governs.

The rule is unchanged. Each tranche that has such uses now lists them exactly
(`repealed_uses_exact`), and they are findings M3-F415 and M3-F421. Whether the
rule should read status is a question for the owner of the rule: it would leave
all 42 uses of tranche 4 and one of tranche 5 without a governing definition.

## Build

The lane allows 12 GiB, throttles at 9 GiB and allows 256 tasks. Lake drives, one
job and one thread, the full kernel check of every module, no skip list, under a
watchdog (`verification/tranche5-build.log`). After `lake clean`, `lake build
CanadianLaw.CriminalCode` compiled all 51 modules of the layer from nothing at
`936c4bc`: **"Build completed successfully (55 jobs)", exit 0**, in 86 minutes. No
module was throttled, swapped or stopped, and the kernel refuted no statement.

| Module (tranche 5 unless named) | Time | Peak |
|---|---|---|
| `Corpus` | 165 s | 1,002 MiB |
| `Uniqueness` | 129 s | 5,622 MiB |
| `Parents` | 889 s | 3,612 MiB |
| `Bilingual` | 197 s | 1,203 MiB |
| `References` | 27 s | 1,031 MiB |
| `Definitions` | 478 s | 4,060 MiB |
| `Tranche2.Definitions` (regenerated) | 203 s | 3,787 MiB |
| `Tranche3.Definitions` (regenerated) | 187 s | 1,896 MiB |
| `Tranche4.Definitions` (regenerated) | 347 s | 4,126 MiB |
| `Tranche2.Uniqueness`, the largest | 70 s | 5,765 MiB |

**`CriminalCode.Uniqueness` (tranche 1) is now elaborated synchronously.** Under
the asynchronous default it starts a thread per certificate, and at 178 threads
it met this lane's 256-task cap and aborted, as it did in the gate run of
`9b12883`. The generator now gives it the option that every later tranche's module
already sets (`Elab.async false`). No statement changes. That run's other failure,
`JoinedCorpus`, needs more memory than this lane has, and is not addressed here.

## What the layer proves

Every statement is tranche 4's, over the joined catalogue of 13,151 nodes, with
one list more and one fewer: `repealed_uses_exact` is new, and there is no
unmatched pointer to list. So `every_use_governed_or_reported` has no exception
here: every use is governed, points to another instrument, or is a scope use
reported as ungoverned. A pointer or mention use without a term node would make
it false.

| Theorem | Statement |
|---|---|
| `corpus_sizes` | 1,546 English, 1,520 French, 3,066 tranche-5, 13,151 joined nodes |
| `tranche_five_scope`, `tranche_five_sections_complete` | every new node lies in Parts IX to XIII or is a Part heading; the new section nodes are exactly the census sections of those Parts |
| `repealed_exact`, `no_coordinate_collisions`, `every_parent_resolves`, `roots_exact` | the standing certificates, over the joined catalogue |
| `bilingual_pair_completeness`, `one_language_lists_exact` | 1,517 pairs; 29 English-only and 3 French-only keys, exactly |
| `internal_edges_checked`, `internal_repealed_targets_exact` | 1,550 internal edges as `ResolvedReference` values; the 2 into repealed text, exactly |
| `promoted_edges_checked`, `promoted_occurrences_exact` | 330 forward edges of tranches 1 to 4 (68, 64, 156, 42), now resolved, keeping their ids |
| `forward_edges_checked`, `forward_repealed_targets_exact` | 54 typed forward edges into tranches 6 to 11; none into repealed text |
| `unresolved_sources_checked`, `unresolved_count` | the two unresolved citations, never given a witness |
| `term_sites_checked`, `uses_checked` | the sites of all 846 term nodes; the governing term nodes of all 3,316 use sites, recomputed by the kernel |
| `ungoverned_uses_exact`, `ambiguous_uses_exact`, `conditional_uses_exact`, `self_uses_exact`, `repealed_uses_exact`, `defined_but_unused_exact` | the tranche-5 finding lists |
| `english_only_sites_exact`, `french_only_sites_exact` | the definition sites with a term node in one language only |

The layer has 4,829 named theorems, 89 of them whole-list statements; the rest
are the chunk certificates they compose.

## Faults

Tranche 5 adds **110 findings, M3-F309–M3-F418**: 55 used-but-undefined terms
(1,408 ungoverned uses), 22 sections whose versions cite different targets, 20
bilingual structure asymmetries, 3 homonyms, 1 unresolved citation, 1 citation of
repealed text, 1 citation-placement table and 7 definition-graph catalogue
entries. Building it adds 3 on earlier tranches, numbered after its own by the F1
rule: "passport" in tranche 2 (M3-F419), "document" in tranche 4 (M3-F420) and
tranche 4's uses of repealed definitions (M3-F421). **No released ID moved.** The
text of 16 released findings changed with the counts above.

Four things a reader of the list should know:

- The unresolved citation (M3-F309) is in both versions: paragraph 462.33(10)(a)
  cites "paragraph 462.43(a)", and section 462.43 has a paragraph (a) only under
  subsection (1). It is not completed.
- The three homonyms are of three kinds. "Counsel" in section 464 is the verb
  (M3-F411). "Property" in subsection 430(4.1) is defined for Part XI and again
  for that subsection (M3-F413), and the rule ranks nothing between two local
  scopes. "Designated substance offence" is defined twice for paragraph
  462.48(1.1)(a), once by a repealed definition (M3-F412).
- Three repealed definitions of subsection 462.3(1) stand in one language only:
  under one repeal citation the English prints two and the French one, which
  names no English equivalent. Nothing was paired by hand.
- "Criminal organization" and "serious offence" stay reported once, as M3-F032.

## Paper, README, gate

`tools/m3_report.py` writes the tranche-5 macros and, new, the uses that resolve
to a repealed definition and the number of later findings. The preprint gains a
tranche-5 section. Its abstract, its faults paragraph and the passages on
tranches 2 and 4 state the present counts. README and `CONTENTS.md` state the
tranche. `tools/verify.py` needed no change.

## For the lanes that build tranches 6 to 11

- **`Parents.lean` wants block access before tranche 6.** It took 119 s at 4,578
  nodes, 248 s at 6,851, 542 s at 10,085 and 889 s at 13,151. Each chunk
  certificate evaluates the joined list from its head, so the time is quadratic in
  the catalogue. The edge and use certificates use `joined_get` and are not. It is
  not changed here: that alters the shape of a proof, and nothing is wrong.
- **What the generator still does not assert.** The incorporation links and the
  one-language site lists of a tranche are not checked against a recomputation
  before the kernel sees them. A false one costs a kernel run. For tranche 5
  they were recomputed in Python by hand first, and all were right.
- **`m3_faults.py` has template sentences that a tranche can falsify.** Three
  were untrue of tranche 5 and are now computed or guarded. Read the generated
  block of a new tranche against its data before trusting it.

## What was verified, and what was not

Verified at `936c4bc`; later commits change records only:

- **Build:** the clean build above (`verification/tranche5-build.log`).
- **Axioms:** 15,909 named theorems in 37 modules (609, 3,100, 2,777, 4,594 and
  4,829 by tranche) depend only on subsets of `propext`, `Classical.choice` and
  `Quot.sound`; 6,665 depend on none (`verification/tranche5-axioms.log`).
- **Forbidden constructs:** 0 in all 108 Lean files. Toolchain `v4.35.0`, no
  packages. These are the gate's own checks, run by its `main()`.
- **Regeneration:** the gate's pre-Lean stage leaves a clean export byte-identical,
  under eight hash seeds for the M3 generators and four for the whole stage
  (`verification/tranche5-regeneration-seeds.log`).
- **The governance claim can fail:** in a scratch file, the kernel proves it false
  of tranche 5's uses with one pointer or one mention added that has no term node.
- **Paper:** 21 pages, built and inspected (`verification/pdf-review.md`).

Not verified in this lane:

- **`python3 tools/verify.py`, the library-wide gate.** It rebuilds the M2 layer,
  and `CanadianLaw.JoinedCorpus` needs more than this lane's 12 GiB
  (`verification/f1f3-gate-bakkie.log`). It needs a run outside the lane.
  `verification/result.json`, `axioms.log` and `build.log` are those of its last
  run, at `1608bbe`, and say nothing of this head.
- **The 699 theorems of M1 to M2e** were not audited again. Their sources are
  byte-identical to `1608bbe`, where the gate audited them.
