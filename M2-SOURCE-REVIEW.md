# M2 source and coverage audit

Reviewed on 2026-12-09 against snapshot commit `8cad624` and the subsequent
generated coverage files. This is an independent review of the other source
packages and assembly; the reviewer authored the six whole-repeal derivations
and the nine-document pending ledger, so review of those two packages is not
independent authorship review.

The source milestone supports **20 added closed documents and 9 explicitly
pending documents**, plus the 3 M1 documents. It does not support the original
brief's full s.52(2)(b) completeness claim. The later authorization to proceed
with derived consolidations and explicit pending documents is essential to
the delivered scope.

## Checked

- All 29 added schedule identities occur exactly once across the five source
  packages; all 30 schedule rows occur in the inventory.
- The closed packages contain 198 nodes: 155 English and 43 French;
  151 `inForce`, 29 `repealed`, and 18 `spent`, under the qualifications below.
  These include structural containers and limited French amendment slices.
- All node text hashes match, every `(key, language)` is unique, and every
  recorded parent exists in its language. None of the nine pending documents
  contributes a provision node.
- All 54 raw-source manifest entries exist and match their SHA-256 hashes.
  Archive-notice HTML and XML metadata-only responses remain labelled as
  such; they are not substituted for full statutory text.
- The official bilingual RSC1985 Appendix II supplies the Canadian originals.
  Reviewed the Canadian-small transcription against complete Appendix Nos.
  39, 41 and 42 and the intervening 1977 amendments at No.43. The superseded
  short-title alternatives are provenance, not additional current sections.
- UK Acts use English originals. Whole-document French translations are
  excluded. The UK-simple package's French nodes are expressly limited to
  authoritative 1982 short-title amendments, rather than presented as full
  authoritative translations of the Acts.
- The Westminster package excludes later UK-only changes from Canadian
  text and marks the 1982 repeals as Canada-only. Its foreign-Dominion
  provisions expressly disclaim assertions about present foreign law.
- CA1974 is the scheduled Part I, not the entire Representation Act.
  Its Justice XML date is explicitly recorded as 2025-07-24; the later
  amendment table is a separate chain check, not a newer XML date.

## Material limitations

**Status labels are editorial and package-specific.** UK amending directives
such as CA1940/1 and CA1964/1 retain `inForce` to mean unrepealed instrument
text, with their historical operation expressly qualified. Canadian
directives CA1965/1 and CA1975No1/2 use `spent` for their completed act of
substitution. CA1974/2 retains the official `[Amendment]` marker and is
classified `inForce`. These choices do not assert that obsolete quoted
representation formulas govern today. Aggregate status counts must not be
described as a uniform judicial determination of current legal operation.

**Whole-repeal nodes retain a declared census, not every historical layer.**
The six wholly repealed instruments preserve their original top-level
sections, printed preambles and document roots, with the exact authoritative
whole-Act repeal sentence as current text. Nested historical quotations
are not independently counted. Terminal whole-Act repeal closes current
repeal status without reconstructing every earlier version; it does not
erase effects incorporated into another Act.

**Source closure is an external editorial judgment.** Raw-file integrity and
node hashes prove reproducibility, not the truth of a legal interpretation,
the completeness of an amendment search, or transcription accuracy by
themselves. For historical sources, the package records the amendment chain
and its scope. The work must continue to be labelled DERIVED rather than
an official Justice Laws consolidation.

**Coverage proves presence and exclusion at the declared scope.**
`section52_ab_closed_subset_coverage` checks M1 document roots, the 21
scheduled document roots marked M1/closed, included-document membership
of every joined node, and absence of pending-document nodes. It does not
prove that every possible statutory constituent was transcribed, nor prove
the correctness of source-closure classifications. Its comment expressly
rejects full s.52(2)(b) coverage while pending identities remain.
`full_schedule_document_coverage_not_claimed` checks that the pending list
is nonempty. This is faithful conditional coverage, not the original full
completeness target under another name.

The source-linked semantic theorems check literal source bridges and finite
arithmetic/age boundary cases. The age model preserves the post-commencement
appointment qualification and an input for other constitutional requirements;
it does not compute appointment dates or birthdays. The 1975 arithmetic
does not claim that 104/112 are today's Senate totals.

## Exact remaining document gaps

Full sources and provision-level missing links are retained in
`data/m2/complex.json`; none of these rows is silently counted as closed.

| Schedule row | Document | Remaining integration or chain check |
|---:|---|---|
| 2 | Manitoba Act, 1870 | Authentic bilingual base; 1886/1906 repeal history; 1930 resource agreement's relationship to ss.30–32. |
| 3 | Rupert's Land and North-Western Territory Order | Complete Order, conditions and Schedules A–C, including land/post table; distinguish later territorial legislation from textual amendments. |
| 4 | British Columbia Terms of Union | Complete Order/Terms/address; 1907 grants and 1930 agreement in relation to original terms. |
| 6 | Prince Edward Island Terms of Union | SI/94-50 fixed-crossing amendment in both authoritative languages; original Schedule and 1907 grants. |
| 10 | Canada (Ontario Boundary) Act, 1889 | Original fully pinned; determine textual effect, if any, of 1912 c.40, 1950 c.16 and 1953-54 c.9 independent boundary instruments. |
| 12 | Alberta Act | Authentic bilingual sections and electoral Schedule; separate 1930 agreement's override from alteration of original s.21 text. |
| 13 | Saskatchewan Act | Authentic bilingual sections and electoral Schedule; SI/2022-25 s.24 repeal retroactive to 1966-08-29; 1930 agreement. |
| 16 | Constitution Act, 1930 | Four complete resource agreements, sub-schedules, authentic Canadian French and subsequent agreement alterations. |
| 21 | Newfoundland Act | Complete Act/Terms/electoral Schedule; Term17 instruments SI/88-11, SI/97-55, SI/98-25; SI/2001-117 name changes; other Table N term changes. |

## Resolved serialization findings

The initial UK package still listed a subsequently removed diagnostic
`uk-simple-uk-18.xml`; regeneration removed that stale reference. The final
closed-package source-file existence check passed.

The initial assembled JSON omitted optional M1 `anchor` fields on 44
Canadian-small nodes and `anchor`/`citations`/`endnotes` on 18 other nodes.
Default normalization in the assembler resolves this: final read-back
found all 198 nodes carry every M1 schema field. This was a serialization
consistency issue, not missing enacted text.

The final reference data read-back records 659 resolved occurrences and
813 edges (485 M1, 142 promoted M1, 186 newly extracted edges). It retains
166 external occurrences, including 53 pending-document mentions. These
are extraction counts, not a claim of exhaustive natural-language coverage.

No additional source-closure blocker was found in the reviewed closed
packages beyond these declared limitations. This review does not certify
the nine pending documents or replace the clean Lean build and axiom audit.
