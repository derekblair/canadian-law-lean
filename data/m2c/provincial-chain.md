# M2c provincial Manitoba source chain

Research and visual comparison, 2026-12-10 UTC. This is source editorial work,
not a Lean theorem or a judicial declaration of constitutional validity.

## Result

The missing authentic French witness for **Manitoba 39 Vict. c.28 (1876)**
is now obtained. The original provincial printer's French annual volume is
available in a Harvard Law Library scan served by Google Books. Printed
pp.132–133 contain all of c.28, including ss.I–IV. Its title page and cover
identify the thirty-ninth regnal year, second session of the second Parliament,
session dates 18 January–4 February 1876, and John A. Kenny, Imprimeur de la Reine,
Winnipeg, 1876. This is a primary printed enactment on a secondary digital host;
it is neither an assistant translation nor an official current consolidation.

- `sources/m2c/provincial/manitoba1876-fr-PA1.png`: printer's title page.
- `sources/m2c/provincial/manitoba1876-fr-PP1.png`: cover and Harvard stamp.
- `sources/m2c/provincial/manitoba1876-fr-PA132.png`: title, preamble, enacting
  formula, ss.I–II and start of III. Some lower-page print is faint but legible;
  image was visually inspected, not accepted from OCR.
- `sources/m2c/provincial/manitoba1876-fr-PA133.png`: end of III and all of IV.
- Adjacent `.html` files preserve the public viewer page and exact image URL.
  PA130–131 are the end of preceding c.27 and establish the chapter boundary.
- Existing `sources/m2b/manitoba-followup/manitoba1876-secondary.pdf`, printed
  pp.128–129, supplies the English original scan. Its secondary host remains
  labelled; French provenance does not convert that host into a government site.

Stable French source: <https://books.google.com/books?id=BqJgrZ8g7SoC>.
The exact per-page URLs, actual retrieved bytes, UTC retrieval times and SHA256
are in adjacent metadata files. No full-volume PDF is claimed: the normal PDF
download returned HTTP429. The viewer's ordinary, explicitly linked signed image
URLs succeeded. Its plain-text view returned HTTP403, and is not used.

## What the 1876 Act actually does

| Clause | Named legal operation | Host consequence supported by this source |
|---|---|---|
| I | Notwithstanding the Canadian 33 Vict. c.3, the Legislature is to consist of the Lieutenant Governor and one House, the Legislative Assembly, after prorogation of the present session. | Supersedes the bicameral arrangement in original s.9; not a directive to substitute new words at a numbered section. The 24-member arrangement is historical and is separately displaced by current L110 s.3. |
| II | On passage of the Act the Legislative Council ceases to exist and the offices of its members cease. | Original ss.10–13 concern the abolished institution, appointments, Speaker, quorum and voting. Their operations must not be represented as present institutions. Original s.10 itself had allowed the Legislature otherwise to provide. |
| III | Continues laws applying to the Assembly into the newly constituted Assembly. | Does **not** repeal all of original ss.14–21. These require their own treatment; abolition of the Council is no ground to delete Assembly rules en bloc. |
| IV | Authorizes commissions to Queen's Bench judges respecting estate bills. | Independent provincial procedure, not a textual amendment to the scheduled 1870 Act. |

The two commencement expressions differ: I refers to prorogation; II refers to
passage. The title page records prorogation on the same calendar date as assent,
4 February 1876, but the operative events must remain distinct in the metadata.

**Textual language finding:** English I expressly says the Assembly is now
composed of 24 members and shall hereafter be composed of 24 members. French I
says it is now composed of 24 members without a distinct repetition of that
future-membership phrase. Both witnesses are preserved as printed. No legal
inequivalence is asserted merely from that asymmetry; no harmonized French
wording is invented. The titles also differ in wording: the English contains
“in certain respects”; the printed French title does not.

Constitution Act,1871 s.6 restricts Parliament's alteration of the Manitoba
Act and expressly preserves the Manitoba Legislature's power over the
qualification of electors and Assembly members and elections. The exact clause
is pinned in `sources/derived/m2/CA1871.md` (CA1871/6) and the RSC1985 source
physical p.248. It does **not** itself state a general provincial-constitution
amendment power or a Lieutenant-Governor exception. The historical general
provincial-constitution power/Lieutenant-Governor exception belonged to former
CA1867 s.92(1), subject to the application framework of Manitoba Act s.2;
current CA1982 s.45 is a separate present constitutional provision. A claim about
which power authorized a particular historical amendment must trace that actual
provision and its time, not attribute invented words to CA1871 s.6. Federal
revision repeal cannot be presumed to perform the provincial constitutional work.

Review correction: the first draft of this research note incorrectly attributed
the former CA1867 s.92(1) formula to CA1871 s.6. Parent review identified the
error before integration; the paragraph above follows the pinned CA1871 text.

## Current provincial successor rules, section by section

The following are authoritative current **bilingual PDFs**, not inferences from
historical narrative. They substantiate the present operating rules. They do not
supply a literal consolidated replacement string for the original numbered
Manitoba Act provisions, or a complete chronological list of every intervening
provincial amendment. The source treatment should distinguish superseded
operations from an express textual repeal, and retain the source clause as
provenance where the structural schema requires it.

`L110` means the existing official
`sources/m2b/manitoba-followup/manitoba-legislative-assembly-current.pdf`:
C.C.S.M. c.L110, current from2024-11-07 to2026-12-07 as printed in that witness.
`E30` means new `sources/m2c/provincial/manitoba-elections-current.pdf`.
`E40` means new `sources/m2c/provincial/manitoba-electoral-divisions-current.pdf`.
All three are paired English/French legislation; source dates are file-specific.
The dynamic E30 PDF prints a retrieval-time current interval on2026-12-09 and
also says it is the most current version as of that date. This is recorded
without silently adopting the different cached HTML validity interval.

| Original Manitoba Act section | Present source clause | Supported disposition/qualification |
|---|---|---|
| 9 | 1876 c.28 I; L110 s.2, printed p.3, PDF p.13 | Bicameral operation superseded by the express unicameral rule. |
| 10 | 1876 c.28 II | Council and councillor offices abolished; no present lifetime Council appointments. |
| 11 | 1876 c.28 II | Council Speaker rule concerns the abolished Council; not the Assembly Speaker. |
| 12 | 1876 c.28 II | Council quorum rule concerns the abolished Council. |
| 13 | 1876 c.28 II | Council voting rule concerns the abolished Council. |
| 14 | L110 ss.3(1)–(2), printed p.3, PDF p.13 | Current Assembly has57 members, one for each division; original24-member arrangement does not govern present composition. |
| 15 | L110 s.8, printed p.4, PDF p.14 | Current quorum is10 including Speaker; original majority-of-members rule does not govern present quorum. |
| 16 | E40 s.7(1)–(2), printed p.3, PDF p.7 | Current statutory division into57 electoral divisions replaces the original first-division task for present electoral geography. This does not itself prove when the original proclamation duty was performed. |
| 17 | E30 s.5, printed p.6, PDF p.22 | Present provincial voter eligibility is citizenship,18 years on election day, six-month provincial residence and electoral-division residence under the actual clauses and their further residency rules. Do not present original male21/householder tests as current eligibility. Original17(4) is expressly first-election-only. |
| 18 | E30 Parts4–5, especially ss.34–39 and49–50; ss.49.1–50 printed p.30, PDF p.46 | The Legislature has otherwise provided election machinery: appointments of election officials, order calling election, and CEO issue of writ. Retain original “first election…until…otherwise provides” qualification. |
| 19 | L110 s.4, printed p.3, PDF p.13; E30 s.49.1, printed p.30, PDF p.46; CA1982 s.4 | Current statutory duration is five years from its specified point, with dissolution power; fixed election dates are separately qualified by that power. Original four-year-from-return-of-writs formula is not current duration. Do not conflate fixed-date elections with maximum constitutional duration. |
| 20 | CA1982 s.53(1), schedule row2(2) (already pinned) | Express repeal; L110 s.5 and CA1982 s.5 independently continue annual-session requirements. The current provincial requirement does not undo the express repeal. |
| 21 | L110 ss.9,28–31, printed pp.4,13–14, PDF pp.14,23–24 | Present Assembly voting/Speaker rules; original incorporation of Commons provisions is not an incorporation of Council rules. The named successor text must accompany any claim about present procedure. No express repeal of s.21 located here. |

The full current candidate qualifications are in E30 s.53, printed p.33,
PDF p.49. They are relevant contextual successor provisions, **not** wording
inserted into original s.17 (which is a voter provision).

A provincial closed-source editorial model can retain original clauses with
named overriding/continuing rules, as M2b does for independent later grants and
resource arrangements. It cannot simply claim a numbered repeal of ss.9–21:
neither1876c.28 nor the inspected current legislation makes that direction.
Whether all such historical local constitutional operations use `spent` or a
qualified `inForce` is an explicit corpus editorial decision, not something the
source search or Lean kernel independently establishes.

## Access research and exclusions

The official provincial Legislative Library homepage was pinned as
`manitoba-library-access.html`; its September18,2026 notice says the Digital
Collection is being upgraded and directs readers to the library for documents.
This is an access finding, not a statement that the1876 volume does not exist.
No contact message was sent.

Internet Archive public records entitled *Statuts de la province de Manitoba*
were checked as finding aids. Their catalogue dates were unreliable:
`statutsdelaprov01manigoog` is actually the1875 printed volume, despite1871
metadata; `statutsdelaprov04manigoog` is1874 despite1878 metadata. These wrong-year
volumes were not introduced as1876 statutory evidence. The Google Books related
edition record exposed the correct1876 volume BqJgrZ8g7SoC, whose actual printed
title was then verified. No inaccessible paid archive was treated as inspected.

No provision nodes, global manifests, corpus files or global fault catalogue
were edited by this source subtask. Parent integration decides scope and formal
status, using the explicit evidence above.

## Independent provincial-subchain closure assessment

The provincial subchain is sufficient for **M2b-style qualified retention of the
instrument**, subject to the separate federal revision dispositions. It is not
sufficient to publish a free-standing modern provincial constitution composed
only of the 1870 numbered sections. The exact 1876 operation is now evidenced
in both enacted languages, and the named official current successor provisions
resolve the material present-operation questions for original ss.9–21. No
additional missing provincial source is identified for this limited result.
This does not dispense with the independently required federal 1886/1906/1927
revision inquiry or its possible express repeals.

The comparison standard is explicit in `tools/m2b_union_orders.py` (British
Columbia grants and railway lands retained with named independent overrides)
and `tools/m2b_prairies.py` (unrepealed instrument text retained as `inForce`,
initial/transitional arrangements marked `spent`, and express repeals marked
`repealed`). A complete chronological history of every intervening Assembly or
election statute was not that standard. Neither do those precedents authorize
silently inserting current L110/E30/E40 words at an original 1870 coordinate.

The following recommendations concern the **provincial evidence only**. An
express federal revision disposition, if established for a coordinate, takes
precedence. `inForce` below is M2b's qualified unrepealed-instrument-text label;
it must never be rendered as a claim that the historical numerical or eligibility
rule governs today. Keep the named qualification at each affected node, in
addition to any document-level qualification.

| Original coordinate | Recommended status if no separate express repeal applies | Required source-grounded status basis |
|---|---|---|
| 9 | `inForce`, qualified | Retain the establishing Legislature text as instrument text; 1876 c.28 I expressly overrides its bicameral arrangement and L110 s.2 supplies the current unicameral constitution. No repeal/substitution instruction naming original s.9 has been located. Its two-House wording has no present operational claim. |
| 10 | `spent` | 1876 c.28 II expressly extinguishes the Council and councillor offices. Every operative component concerns the now-abolished institution, including initial size and appointments. `spent` records that named institutional extinction, not an invented textual repeal. |
| 11 | `spent` | 1876 c.28 II abolishes the institution and councillor offices whose Speaker is addressed here. This is the former Council Speaker, not the continuing Assembly Speaker. |
| 12 | `spent` | 1876 c.28 II abolishes the Council to which this conditional quorum rule applies. No present Council meeting or quorum is asserted. |
| 13 | `spent` | 1876 c.28 II abolishes the Council whose voting rule and tied-vote outcome are addressed here. No numbered textual repeal is asserted. |
| 14 | `inForce`, qualified | Original continuing membership clause retained as instrument text; current L110 ss.3(1)–(2) provides 57 members, one per division. The 24-member rule is historical and superseded in operation. This clause is not expressly time-limited, unlike s.16; absent express repeal, retention follows M2b's treatment of original grant/resource rules under independent successor legislation. |
| 15 | `inForce`, qualified | Original quorum text retained as instrument text, expressly qualified by current L110 s.8's quorum of ten including the Speaker. No assertion that the original majority-of-members number is current. No explicit numbered repeal located. |
| 16 | `spent` | The original text itself limits the division task to six months after the Union Order. Current E40 ss.7(1)–(2) supplies 57 divisions. `spent` concerns the founding temporal direction, not a factual finding about the date on which the first proclamation was issued. |
| 17 opening and clauses 1–3 | `inForce`, qualified | Retained historical instrument text; CA1871 s.6 expressly preserves provincial qualification/election powers and E30 s.5 supplies the current voter qualifications. Original sex, age, subject-status and householder conditions do not govern current eligibility. No numbered textual repeal is asserted; no inference of present discrimination follows from retaining their historical text. |
| 17 clause 4 and its proviso | `spent` | The enacted proviso expressly restricts this alternative to the first election. Retain proviso with clause 4 so that its temporal limitation is not lost. Current E30 s.5 separately supplies present eligibility. |
| 18 | `spent` | The enactment expressly governs the first election and lasts only until the Legislature otherwise provides. E30 Parts 4–5, especially ss.34–39 and 49–50, are that named successor provision for officials and election writs; original first-election machinery is not a present parallel election regime. |
| 19 | `inForce`, qualified | Mixed continuing/inaugural text: retain instrument wording, with the four-year formula expressly superseded in operation by L110 s.4, E30 s.49.1 and CA1982 s.4. The same sentence also recognizes dissolution power; a blanket `spent` label would obscure the continuing subject matter. Do not present the original first-session direction as a present inaugural task. |
| 20 | `repealed` | CA1982 s.53(1), Schedule item 2(2), expressly repeals s.20. Use the authoritative repeal treatment, preserving old wording only as provenance. Current L110 s.5/CA1982 s.5 do not revive it. |
| 21 | `inForce`, qualified | No express repeal located. Retain its incorporation rule, with L110 ss.9 and 28–31 as named current Assembly voting/Speaker rules. This is not a Council provision and was not extinguished by abolition of that chamber. |

For s.17 the parent section can retain the qualification preface with
`inForce` and its child 4 separately `spent`, as the M2b Prairie implementation
already permits different parent/child statuses. Likewise, keeping s.9 or s.19
under the qualified text-status label does not entitle the corpus to quote only
the obsolete limb without its override metadata. The choice avoids collapsing
three legally distinct findings: express repeal, named exhaustion of a founding
or abolished-institution arrangement, and retained instrument text whose
operation is qualified by independent later law.
