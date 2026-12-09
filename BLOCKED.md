# Source-gate history — canadian-law-m2

**SUPERSEDED SOURCE GATE — 2026-12-09 ~14:57 PST.** The owner's BOSSMAN
steer authorizes option 2 below: audited **DERIVED consolidations** from
official historical bases and complete, individually provenanced amendment/
repeal chains. These are never described as Justice Laws current consolidations.
Authentic enacted French is required for the eight Canadian enactments; the
committee's French drafts remain distinct. Documents with unclosed chains are
marked pending with the exact missing link while work continues on closed
documents. The first meaningful inventory/derived-snapshot/counts milestone
must be committed and pushed; completeness is restricted to closed documents,
with pending documents expressly excluded. Clean-build, zero-placeholder,
standard-axiom and paper-PDF requirements remain in force.

Current work has20 closed additions and9 document-level pending chains. These pending records do not block the authorized subset milestone; see `PIN-MANIFEST-M2.md` and `M2-SOURCE-REVIEW.md`. The source milestone is pushed and draft PR#2 is open.

The following initial source-gate record is historical. It no longer prevents
work. Current per-document closure and pending evidence will be recorded in
`data/m2-inventory.json` and `PIN-MANIFEST-M2.md`.

Date: 2026-12-09. Owner: Derek. Branch: `canadian-law-m2`.
Base/head: `80579d1c69eed05602262bf28b9a86e2977c7d17`.

## Historical failed requirement

The M2 brief requires **consolidated current text**, sourced from **each scheduled
document's consolidation on Justice Laws**, with authoritative French where it
has force of law. Its first commit must contain every document's source snapshot
and exact provision/status counts. The checked official routes have not yielded
a verified complete set of those consolidations for the 29 additional documents.

The accessible DOJ French Constitutional Drafting Committee collection contains
historical English texts and proposed French versions. It is not a complete set
of current consolidations. In particular, its French redrafts cannot substitute
for the already-enacted French versions of the eight Canadian enactments.

This is a source-method blocker, not a Lean failure or proof of source
nonexistence. Reconstructing current texts from historical official sources and
amending instruments may be possible, but would change the brief's stipulated
source method. No current-text count or completeness claim is made from stale
source text.

## Concrete evidence and research performed

- The newly downloaded [Justice schedule](https://laws-lois.justice.gc.ca/eng/Const/page-14.html)
  has 30 entries, including CA1867 already in M1. All three text columns match
  the M1 source after excluding editorial endnote callouts and normalizing
  whitespace. Six entries expressly repeal entire Acts; they remain in scope.
- The [Justice foreword](https://laws-lois.justice.gc.ca/eng/Const/Const_index.html)
  describes its consolidation as CA1867, Canada Act 1982 and CA1982, and refers
  other enactments/orders to RSC1985 Appendix II and annual statutes. It does
  not provide their separate full current consolidations.
- The [DOJ committee introduction](https://justice.gc.ca/eng/rp-pr/csj-sjc/constitution/lawreg-loireg/intro.html?wbdisable=true)
  describes proposed French texts, including redrafts of Canadian enactments
  that already have official French versions. The report's 30 historical
  English first-page URLs were reviewed; longer documents require pagination.
- The historical Saskatchewan text still prints s.24. The successfully saved
  [2022 amendment](https://laws-lois.justice.gc.ca/eng/regulations/SI-2022-25/FullText.html)
  repeals it retroactively to 1966-08-29. Justice's saved Public Statutes S table
  confirms this. Thus an unmarked historical s.24 cannot be assigned current
  `inForce` status.
- Current Justice endnotes quote the Newfoundland Term 17 replacements; the
  Public Statutes N table also records 2001 substitutions throughout the
  schedule. A committee-era text needs substantive amendment integration.
- Justice consolidated Acts indexes, Public Statutes tables, the official XML
  repository's M1-pinned tree/lookup evidence, provincial official catalogs,
  UK-source leads, and Government of Canada Publications were investigated.
  The M and S Acts indexes inspected did not list Manitoba Act, 1870 or
  Saskatchewan Act. This is a bounded search result, not a global absence proof.
- Raw retrievals used the primary and official alternate Justice hostnames.
  The English schedule, constitutional index, Public Statutes A/C/S, 2022
  Saskatchewan amendment, and RSC appendices catalogue were saved. Other
  requests returned connection resets; exact attempts/timestamps are in
  `data/m2-acquisition.json`. Web retrieval independently read some pages whose
  raw downloads failed. No failed request is treated as proof of absence.
- The RSC1985 PDF URL returned HTTP 200 **archive-notice HTML**, not a PDF.
  Format validation caught this; the bytes are saved as
  `sources/m2/rsc-appendices-1985.response.html` with the redirected URL and an
  explicit validation note. No PDF text or inventory was obtained from it.
- Firecrawl reports `Not authenticated`. No installation, login/auth change,
  CanLII retry or access-control bypass was attempted.

Detailed independent research is in `data/m2-research-notes.md` and
`data/m2-source-gate-review.md`; M1 extension design is in
`data/m2-architecture-notes.md`.

## Preserved work and verification

- Lean and Lake report the installed Lean **4.35.0** toolchain. No installs.
- `PIN-MANIFEST-M2.md` and `data/m2-inventory.json` freeze every schedule row,
  its exact normalized names/amendments, original language position and source
  coverage. The 29 missing current-document count records are explicitly
  pending, not zero. No substitute historical node counts are presented.
- `sources/m2/MANIFEST.json` and `.md` record URL, retrieval time, byte count
  and SHA-256 for eight saved evidence files, including the archive notice.
  `python3 tools/snapshot_m2.py --verify` passed for all eight.
- `python3 tools/extract_m2_inventory.py` passed; fresh and M1 schedule columns
  agree. The extractor accounts for paginated `endNotes.html#endN` links.
- `FAULTS.md` records two preliminary M2 source/authority findings separately
  from the 21 M1 findings. Neither is described as a newly proved legal defect.

## Completion and resumption

**M2 is incomplete.** No Lean provision/reference modules or completeness theorem
were added. No M2 clean build or axiom audit was run, and no M2 paper/PDF was
produced. Existing M1 results remain historical M1 evidence only.

No milestone or DONE token was issued. No commit or push was made: the brief's
required first snapshot/counts commit is not ready. The source research and
inventory remain as uncommitted work in this worktree.

Resume with either (1) a verified complete set of the stipulated current Justice
consolidations, including authentic French where required, or (2) an explicit
source-method revision accepting audited derived consolidations from official
historical texts plus a complete amendment/repeal chain. For option 2, authentic
French bases and each later amendment still require individual provenance and
review; the committee's draft French remains distinct.

---

The superseded M1 blocker below is retained verbatim as historical evidence.

# BLOCKED — canadian-law-m1

**SUPERSEDED, 2026-12-09:** The owner's Bossman steer waived the CanLII gate.
Continue using the preserved Justice HTML and official PDF text layer for the
inventory cross-check. Do not retry or bypass CanLII's bot protection. The
historical failure evidence below is retained; it is no longer a work blocker.

Date: 2026-12-09. Owner: Derek. Branch: `canadian-law-m1`.

## Failed requirement

Milestone 1 requires a section-inventory cross-check against CanLII's consolidation before the first meaningful snapshot/counts commit. CanLII's constitutional index and document URLs are inaccessible from this session. The required cross-check has **not** been completed, and no source agreement or disagreement is asserted.

The brief explicitly directs: “If blocked (toolchain absent, source unreachable after real retries), BLOCKED.md with exactly what failed and what you tried, then end.” Work stopped at this source gate.

## Attempts and observed results

- Python `urllib` requests to CanLII's constitutional index, current document paths, legacy paths, and statute-style document paths returned **HTTP 403 Forbidden**. The exact URLs, retrieval timestamps, and failures are recorded in `sources/secondary/metadata.json`.
- The official CanLII blog's legislation guide was retrieved successfully and links to `https://www.canlii.org/en/ca/laws/const/`; that index itself returned HTTP 403.
- Both `https://www.canlii.org/en/ca/const/const1867.html` and `https://www.canlii.org/en/ca/const/const1982.html`, as well as corresponding `/en/ca/laws/const/` paths, returned HTTP 403.
- An independent `curl` request confirmed HTTP 403 and the response marker `x-datadome: protected`. No challenge bypass was attempted; response cookies were not retained in the project.
- The web retrieval tool independently reported the index and constitutional document URLs inaccessible. Search results yielded commentary rather than a complete current consolidation suitable for the required inventory comparison.
- Firecrawl's installed CLI reported “Not authenticated”; no installation or authentication change was attempted.

## Preserved progress

- `elan toolchain list` verified that `leanprover/lean4:v4.35.0` is already installed. Nothing was installed.
- Direct Justice Laws requests initially failed with connection resets. Genuine retries with Python and curl, including the official alternate `laws.justice.gc.ca` hostname, succeeded. English consolidation HTML, the bilingual PDF, and French consolidation HTML are preserved under `sources/`, with URL/date/SHA-256 records in `sources/MANIFEST.json` and `sources/MANIFEST.md`.
- These are Department of Justice **office-consolidation** materials, not a newly certified legislative source. The complete French source file includes the French Constitution Act, 1867 as source context; that translation remains excluded from the intended formal corpus. No corpus extraction has been completed.
- `SOURCE-AUDIT.md` records the GitHub XML repository investigation, source provenance, and the CanLII access failure. `SEMANTIC-NOTES.md` preserves preliminary text-based observations, not formal proofs.

## Completion state and resumption

The first snapshot/counts milestone is incomplete. No milestone token or DONE token has been issued, no Lean project or proof has been delivered, and `lake build` has not been run. No new commit or push was made: the brief requires the first meaningful commit to contain the completed snapshot, pin manifest, and exact counts.

Resume when the required CanLII consolidations can be retrieved or supplied as verifiable source files, then finish the cross-check and inventory before creating the first milestone commit. Successful downloads and their hashes remain in this worktree for reuse.
