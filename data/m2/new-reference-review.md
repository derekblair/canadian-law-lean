# M2 new-reference audit

`python tools/extract_m2_new_references.py` scans 1744 nodes from 29
closed scheduled documents in the shared package registry. M1 extraction remains unchanged.
It records 616 internal occurrences, 1038
occurrence-target pairs, 270 typed external occurrences, zero missing
internal targets and zero unclassified subdivision-keyword candidates.

Each reference retains its exact normalized-text quotation and character span.
All internal targets are checked against the joined M1 and closed-M2 key/language
inventory, with actual status and territorial qualification attached. Hashes in
the review register identify the exact source nodes reviewed. The script is
offline and deterministic.

The M1 parser handles shared numeric, named-Act and local-reference syntax.
Reviewed rules handle words such as “section eighteen”, descriptive pointers,
historic external chapters, and the limited scope of inserted quotations.
The candidate audit additionally requires explicit dispositions for capitalized
Term/Terms and English/French clause tokens, including word-number lists and
reviewed anaphora. Own headings and generic clause descriptions are distinguished
from cross-references; zero candidates is still not an exhaustive-language proof.
CA1960's “subsection (2)” points to CA1867/99/2, and CA1965's corresponding
English/French quotation points to CA1867/29/2. Those references do not point
to similarly numbered provisions of their amending instruments. Act headings
are own labels; explicit cross-references in their descriptive long titles are
separately captured. Historical text stored only as provenance is not scanned.

The three formerly pending references in CA1871/5, CA1871/6 and CA1907/1/3
resolve only if all their target Acts are closed; otherwise they remain
explicit pending-document faults. `M2B-MENTION-REVIEW.md` accounts for these
and the fifty retained M1 schedule mentions. Other external types identify statutes
outside the frozen schedule, foreign constitutions, or open sets of legislation.
Historic references to RSC1970 chapters Y-2 and N-22 are not rewritten to the
modern chapters used elsewhere in M1.

Westminster10's “that section” and “any section” are recorded as conditional
possible-referent sets of sections2–6. The model does not assert that a particular
Dominion adopted every member. Geographic “part”, and generic rules/regulations,
were reviewed individually; exclusion spans and reasons remain in the register.

There are 49 status-fault candidate pairs in the current extraction.
Every pair is retained in the machine-readable status-fault register.
Westminster4's repeal
is expressly Canada-only; its Australian/other-Dominion references are not
mistaken for proof of repeal in those jurisdictions. These are structural review
candidates, not conclusions that the drafting is legally inconsistent.

The kernel can check the recorded graph. Extraction, reference scope and source
chain closure remain human-audited decisions. Zero residual keyword candidates
does not prove that natural-language interpretation has no additional implicit
dependencies.
