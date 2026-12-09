# Canadian constitutional law in Lean 4

The current corpus combines M1 with **20 audited additional scheduled documents**:
**1,087 provision/version and structural nodes across 23 document identities**.
All 30 rows of the Constitution Act, 1982 schedule are inventoried; **nine remain
pending and are explicitly excluded from the completeness claim**. M2 texts are
labelled **DERIVED consolidations**, backed by official historical bases and
individually provenanced amendment/repeal chains. They are not represented as
Justice Laws current consolidations.

The joined reference layer contains **659 extracted occurrences and 813 checked
target edges**, including 142 former M1 external mentions promoted through their
schedule rows. It retains 166 typed external/pending mentions with reasons.
The coverage theorem is
`CanadianLaw.ScheduledCoverage.section52_ab_closed_subset_coverage`:
M1 and closed-document roots are present, every joined node belongs to that scope,
and pending documents contribute no nodes. Source completeness and interpretation
remain external editorial judgments.

See [PIN-MANIFEST-M2.md](PIN-MANIFEST-M2.md), [M2-SOURCE-REVIEW.md](M2-SOURCE-REVIEW.md),
[M2-REFERENCE-REVIEW.md](M2-REFERENCE-REVIEW.md), and
[M2-FAULT-DETAILS.md](M2-FAULT-DETAILS.md) for the full inventory and qualifications.
The following M1 results remain preserved as an exact corpus prefix.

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
[FAULTS.md](FAULTS.md) for M1 and M2 findings and qualifications, and the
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
inventory comparison; [BLOCKED.md](BLOCKED.md) retains the superseded access
record. The PDF is marked current to January 1, 2024; inventory agreement does
not establish complete textual identity with the later-modified HTML page.
