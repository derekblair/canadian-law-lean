# Canadian constitutional law in Lean 4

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

M2c narrows Manitoba's source gap but keeps it **pending**: the actual
pre-repeal wording of RSC1927 c124 ss19–20 remains unpinned. The primary
revision entries,1875/1877 modifiers and authentic1876 French witness were
recovered. [The source verdict](M2C-SOURCE-REVIEW.md) records the exact remaining
link; [the provision ledger](M2C-PROVISION-INVENTORY.md) and
[mention audit](M2C-MENTION-REVIEW.md) preserve the findings. No Manitoba nodes
or full-coverage claim are added. Counts and the exact-subset scope below remain.

M2b closes **eight of the nine previously pending documents**. The current corpus
contains **2,513 provision/version and structural nodes across 31 document
identities**: 889 unchanged M1 nodes and 1,624 nodes from 28 additional scheduled
documents. All 30 schedule rows are inventoried; **Manitoba Act, 1870 remains
pending**, with its remaining successor-text gap recorded.

Texts added after M1 are labelled **DERIVED consolidations**, with pinned sources,
amendment chains, language authority and editorial status qualifications. They
are not presented as Justice Laws current consolidations. The eight new closures
and all nine verdicts appear in [M2B-COVERAGE.md](M2B-COVERAGE.md).

The joined reference layer contains **1,104 occurrences and 1,651 checked target
edges**, including 184 former M1 external mentions promoted through their schedule
rows. It retains 367 typed external mentions, including 13 pending-document
mentions. Of the **53 original M2 pending occurrences**, **42 resolve and 11 have
individual fault records** in [M2B-MENTION-REVIEW.md](M2B-MENTION-REVIEW.md).
The total residual count also includes two mentions in newly added text.

The headline theorem is
`CanadianLaw.ScheduledCoverage.section52_ab_exact_closed_subset_coverage`.
It names schedule rows 1 and 3–30 as included and row 2 as pending; proves the M1
and closed scheduled roots are present; traces every joined node to that scope;
and excludes pending identities from the nodes. **Full section 52(2)(b) coverage
is not claimed.** Source closure and interpretation remain external judgments.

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
[FAULTS.md](FAULTS.md) for M1, M2, M2b and M3 findings and qualifications, and the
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
