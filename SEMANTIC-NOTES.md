# Semantic research notes and implementation scope

Update after the CanLII gate waiver: the semantic slice is implemented in
[`CanadianLaw/Semantics.lean`](CanadianLaw/Semantics.lean). The standalone command
`elan run leanprover/lean4:v4.35.0 lean CanadianLaw/Semantics.lean` exits 0.
Source-key strings follow the structural extractor's Act-qualified slash
notation. The associated `CanadianLaw/SemanticBridge.lean` compares semantic
enumerations to all matching generated source children, including class
statuses, and checks bilingual Charter/subject lists. The final project audit
reports the actual axiom dependencies; no proof padding is used.

These observations come from the downloaded Department of Justice office
consolidation, principally
[`sources/semantics/61997ed1.html`](sources/semantics/61997ed1.html)
([official URL](https://laws-lois.justice.gc.ca/eng/Const/FullText.html)).
Its accompanying `.metadata.json` records the retrieval time and SHA-256.
The five other successful retrievals in that directory have separate metadata;
the PDF and alternate full-text downloads corroborate source accessibility but
have not been independently compared provision by provision.

The observations below informed the implementation. Completeness proofs check
explicit finite enumerations and their source keys; subject descriptions and
legal scope classifications remain human transcriptions. The amendment model
proves the provincial threshold and the stated resolution conditions, not a
complete procedure for valid constitutional amendment. The time model accepts a
calendar-specific n-year anniversary function as an explicit parameter and
selects the literal year count five. It proves the limit relative to that
function; it does not implement calendar arithmetic.

| Source provision | Finding and constraint for the eventual formalization |
| --- | --- |
| CA1867 s. 91, introductory text and classes | Labels are `1, 1A, 2, 2A, 3, …, 29`: 31 enumerated classes, with class 1 repealed and 30 live. Model the introductory peace, order and good government residual head separately as an additional element; it is not a 32nd numbered class. Preserve the condition concerning matters not assigned exclusively to provincial legislatures. |
| CA1867 s. 92 | Labels 1–16 give 16 classes, with class 1 repealed and 15 live. Class 10 has three subordinate exceptions, paragraphs (a)–(c), which are not additional top-level classes. |
| CA1867 s. 92A(1)–(6) | Subsection (1) has three subject-matter paragraphs; subsection (2) permits specified interprovincial resource/energy exports subject to nondiscrimination in prices and supplies. Subsection (3) preserves federal authority and federal priority to the extent of conflict. Subsection (4) has two taxation paragraphs and forbids differential taxation between exported and non-exported production. Subsection (5) refers to the Sixth Schedule for primary production. Subsection (6) preserves pre-existing provincial powers and rights. A three-item list alone would omit most of this section. |
| Charter Part I headings | Separate Guarantee (s. 1), Fundamental Freedoms (s. 2), Democratic Rights (ss. 3–5), Mobility Rights (s. 6), Legal Rights (ss. 7–14), Equality Rights (s. 15), Official Languages (ss. 16–22, including 16.1), Minority Language Educational Rights (s. 23), Enforcement (s. 24), General (ss. 25–31), Application (ss. 32–33), and Citation (s. 34). These are headings within CA1982 Part I, not separate numbered Parts of that Act. |
| CA1982 s. 41(a)–(e) | Five subjects: Crown offices; the Commons floor tied to Senate entitlement when Part V came into force; English/French language use subject to s. 43; Supreme Court composition; amendment of Part V itself. Preserve the qualification and reference-time condition. |
| CA1982 s. 42(1)(a)–(f), (2) | Six subjects: provincial proportional representation in the Commons; Senate powers and selection; provincial Senate entitlement and residence qualifications; Supreme Court subject to s. 41(d); extension of provinces into territories; establishment of new provinces. Subsection (2) excludes the application of s. 38(2)–(4) to these amendments. |
| CA1982 s. 38(1)–(4) | The text says at least two-thirds of the provinces, not the literal number seven. Seven is the arithmetic specialization to ten provinces and must carry that explicit assumption. The population threshold is at least one-half of the aggregate population of all provinces according to the latest general census; supply population data as a parameter. Provincial assent/population thresholds alone are not the entire amendment procedure: retain federal resolutions and distinguish the additional majority and dissent rules in subsections (2)–(4). Section 47 separately allows a defined route without a Senate resolution. |
| Charter s. 33(1)–(5) | An express declaration in an Act applies only to s. 2 or ss. 7–15. It expires five years after coming into force or on an earlier specified date. Re-enactment is permitted and is subject to the same expiry rule. Do not assert that every declaration lasts exactly five years, or that re-enactment creates an unlimited extension. A date model should distinguish a five-year anniversary from an unqualified fixed number of days. |
| Charter s. 4(1)–(2) | The ordinary maximum is five years from the date fixed for return of the general-election writs. An unconditional universal five-year maximum is false: subsection (2) permits continuation in real or apprehended war, invasion or insurrection if opposition does not exceed one-third of members. The ordinary rule and this exception need separate statements. |
| CA1867 ss. 21–22 | Four divisions contribute 24 each; Newfoundland contributes six; Yukon, Northwest Territories and Nunavut contribute one each: `4 * 24 + 6 + 1 + 1 + 1 = 105`, agreeing with s. 21. The Maritimes split is `10 + 10 + 4 = 24`; the western split is `6 + 6 + 6 + 6 = 24`. This is the stated ordinary distribution, subject to the Act; do not claim all legally possible Senate configurations always contain exactly 105 seats. |
| CA1867 s. 37 | The pinned source states 308 Commons members, but its own listed allocations `[106,75,11,10,14,36,4,28,14,7,1,2,1]` sum to 309. `s37_consolidation_arithmetic_discrepancy` checks this disagreement without changing the source. See FAULTS F001. This is an internal consolidation discrepancy, not a representation of current electoral boundaries. |
| CA1867 s. 51A | A province is entitled to at least as many Commons members as the senators representing it. State this as an entitlement floor, not an empirical assertion that every seat is always filled. This wording differs from the fixed reference-time entitlement in CA1982 s. 41(b). |

## Proof-engineering observation

The installed `leanprover/lean4:v4.35.0` proves closed arithmetic with kernel
computation. These proofs often use no axioms. The updated standard-axiom policy
allows this, and no proof has been padded to alter its reported dependencies.
The actual dependencies range from none to a subset of `propext`,
`Classical.choice`, and `Quot.sound`.
