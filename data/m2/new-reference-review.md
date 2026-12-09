# M2 new-reference audit

`python tools/extract_m2_new_references.py` scans 198 nodes from the 20
closed M2 documents in the four owned packages. M1 extraction remains unchanged.
It records 159 internal occurrences, 186
occurrence-target pairs, 31 typed external occurrences, zero missing
internal targets and zero unclassified subdivision-keyword candidates.

Each reference retains its exact normalized-text quotation and character span.
All internal targets are checked against the joined M1 and closed-M2 key/language
inventory, with actual status and territorial qualification attached. Hashes in
the review register identify the exact source nodes reviewed. The script is
offline and deterministic.

The M1 parser handles shared numeric, named-Act and local-reference syntax.
Reviewed rules handle words such as “section eighteen”, descriptive pointers,
historic external chapters, and the limited scope of inserted quotations.
CA1960's “subsection (2)” points to CA1867/99/2, and CA1965's corresponding
English/French quotation points to CA1867/29/2. Those references do not point
to similarly numbered provisions of their amending instruments. Act headings
are own labels; explicit cross-references in their descriptive long titles are
separately captured. Historical text stored only as provenance is not scanned.

Three occurrences are explicitly pending scheduled-document references: the
Manitoba title in CA1871/5, its “last-mentioned Act” pointer in CA1871/6, and
the founding Acts for Manitoba, Saskatchewan and Alberta in CA1907/1/3.
They have no invented resolution nodes. Other external types identify statutes
outside the frozen schedule, foreign constitutions, or open sets of legislation.
Historic references to RSC1970 chapters Y-2 and N-22 are not rewritten to the
modern chapters used elsewhere in M1.

Westminster10's “that section” and “any section” are recorded as conditional
possible-referent sets of sections2–6. The model does not assert that a particular
Dominion adopted every member. Geographic “part”, and generic rules/regulations,
were reviewed individually; exclusion spans and reasons remain in the register.

There are 14 status-fault candidate pairs: three citations of repealed
CA1867/118, one of spent CA1867/147, two language versions citing the repealed
BNA1952 Act, and eight pointers involving Westminster4. Westminster4's repeal
is expressly Canada-only; its Australian/other-Dominion references are not
mistaken for proof of repeal in those jurisdictions. These are structural review
candidates, not conclusions that the drafting is legally inconsistent.

The kernel can check the recorded graph. Extraction, reference scope and source
chain closure remain human-audited decisions. Zero residual keyword candidates
does not prove that natural-language interpretation has no additional implicit
dependencies.
