# Manitoba base witness visual transcription review

The ten source PDF physical pages 203–212 were visually compared, in both
languages, with every `text_layer_finding_aid` entry in
`data/m2c/manitoba-base-census.json`: preamble and all 36 numbered sections per
language. Images reviewed were `.work/m2c/base-pages/page-203.png` through
`page-212.png`. The source is `sources/m2/rsc-appendices-1985.pdf`, SHA256
`989ce6d8079f5f2b588bd91d76065e00e0c01c253cc01d2f4e9d40ecfbf5f22f`.
Page references here are physical PDF pages, not the printed appendix page label.

The adjacent JSON supplies ten exact substring corrections, each checked to
occur once in the specified section and language. It does not mutate the base
census or assign any current legal status. Normalized whitespace, paragraph
joining, and removal of purely typographic end-of-line hyphens were accepted;
lexical hyphens must survive. The two additional missing lexical hyphens are
FR18 `officiers-rapporteurs` and FR32(5) `gouverneur-général`.

The source really prints FR19 **“plut tôt”**; retain it. Other apparent oddities
also match the print: FR preamble “transfert, de ces territoires”, FR1 “Le,
depuis”, FR2 “qui, sont,”, FR16 “des divisions locales actuelles de la
population”, FR25 “de sa législation”, and EN32(4) “Governor in Council”. No
translation, modernization or presumed legal equivalence was introduced.

## Structural census

There are 36 numbered sections, a preamble, a title and the original long title.
There are no Parts or Schedules within this Act. Explicit lower-level divisions
are s.17 clauses 1–4 and the trailing proviso; s.22 subsections (1)–(3); s.26
clauses 1–9; and s.32 subsections (1)–(5). Section 17's proviso qualifies only
clause 4 and expressly limits it to the first election. It must survive any
node splitting. Section 13's equality-of-votes sentence, s.10's appointments
language, and s.31's land-grant language have additional marginal notes but no
printed numbered subclause identifiers. A marginal label does not create a
printed statutory subsection number.

The base census includes all enacting text of those divisions. It does **not**
include the marginal notes inventoried below. These should remain distinguishable
from enacting text if brought into nodes. The editorial notes on the title
change (p.203), boundary extensions (p.204), and repeal of s.20 (p.207) are
publisher notes, not added statutory words. Section 20 is italicized historical
text with an explicit repeal note; merely transcribing it does not justify
current operative status. The printed short title reflects the 1982 renaming;
the old long title is retained as historical title provenance.

## Complete marginal-note census

Typographic wraps are joined in this table; wording is not modernized. Where
one section has multiple labels, the target prose or numbered child identifies
the location. These notes are a review inventory rather than an amendment or
current-law disposition.

| PDF page | Coordinate/location | English marginal text | French marginal text |
|---|---|---|---|
| 203 | preamble | Preamble | Préambule |
| 203 | 1, start | Province to be formed out of N.W. territory when united to Canada | Province fondée dans les territoires du N.-O., après qu'ils auront été annexés au Canada |
| 204 | 1, continuation | Its name and boundaries | Son nom et ses délimitations |
| 204 | 2 | Certain provisions of Constitution Act, 1867, to apply to Manitoba | Certaines dispositions de la Loi constitutionnelle de 1867 applicables à Manitoba |
| 204 | 3 | Representation in the Senate | Représentation au Sénat |
| 205 | 4 | Representation in the House of Commons | Représentation à la Chambre des Communes |
| 205 | 5 | Qualification of voters and members | Qualités exigées des votants et des membres |
| 205 | 6 | Lieutenant-Governor | Lieutenant-gouverneur |
| 205 | 7 | Executive Council | Conseil exécutif |
| 205 | 8 | Seat of Government | Siège du gouvernement |
| 205 | 9 | Legislature | Législature |
| 205 | 10, start | Legislative Council | Conseil législatif |
| 205 | 10, appointments | Members and their appointment, etc. | Membres et leur nomination |
| 206 | 11 | Speaker | Orateur |
| 206 | 12 | Quorum | Quorum |
| 206 | 13, start | Voting | Votation |
| 206 | 13, equality sentence | Equality of votes | Egalité de voix |
| 206 | 14 | Legislative Assembly | Assemblée législative |
| 206 | 15 | Quorum | Quorum |
| 206 | 16 | Electoral Divisions | Divisions électorales |
| 206 | 17, start | Qualification of voters | Qualités exigées des votants |
| 207 | 17(4) | Special,—for first election only | Disposition spéciale pour la première élection seulement |
| 207 | 17, proviso | Proviso | Proviso |
| 207 | 18 | Proceedings at first election, etc.,—how regulated | Mode de procéder à la première élection, etc., comment régler |
| 207 | 19 | Duration of Legislative Assembly | Durée de l'Assemblée Législative |
| 207 | 20 | Sessions at least once a year | Il y aura une session au moins par année |
| 207 | 21 | Certain provisions of Constitution Act, 1867, to apply | Certaines dispositions de la Loi constitutionnelle de 1867 rendues applicables |
| 208 | 22, start | Legislation touching schools subject to certain provisions | Législation relative aux écoles, assujétie à certaines dispositions |
| 208 | 22(3) | Power reserved to Parliament | Pouvoir réservé au Parlement |
| 208 | 23 | English and French languages to be used | Usage des langues française et anglaise |
| 209 | 24 | Interest allowed to the Province on a certain amount of the debt of Canada | Intérêt accordé à la province sur un certain montant de la dette du Canada |
| 209 | 25 | Subsidy to the Province for support of Government, and in proportion to its population | Subvention accordée à la province pour le maintien de son gouvernement, en proportion de sa population |
| 209 | 26, start | Canada assumes certain expenses | Le Canada assume certaines dépenses |
| 209 | 26(9) | General provision | Dispositions générales |
| 209 | 27 | Customs duties | Droits de douane |
| 210 | 28 | Customs laws | Lois douanières |
| 210 | 29 | Inland Revenue laws and duties | Revenu de l'intérieur, lois et droits y relatifs |
| 210 | 30 | Ungranted lands vested in the Crown for Dominion purposes | Terres non concédées, réunies à la couronne pour le bénéfice de la Puissance: exception |
| 210 | 31, start | Provisions as to Indian title | Quant aux titres des Indiens |
| 210 | 31, grant | Grant for half-breeds | Concessions en faveur des Métis |
| 210 | 32, start | Quieting titles | Confirmation des titres |
| 210 | 32(1) | Grants by H.B. Company | Concessions faites par la compagnie de la Baie d'Hudson |
| 211 | 32(2) | The same | Même |
| 211 | 32(3) | Titles by occupancy with permission | Titres reposant sur le fait de l'occupation autorisée |
| 211 | 32(4) | By peaceable possession | Sur le fait de la paisible possession |
| 211 | 32(5) | Lieut.-Governor to make provisions under Order in Council | Le lieutenant-gouverneur adoptera certaines mesures à la suite d'arrêtés en conseil |
| 211 | 33 | Governor in Council to appoint form, etc., of grants | Le gouverneur en conseil réglera le mode, etc., d'après lequel se feront les concessions |
| 211 | 34 | Rights of H.B. Company not affected | Droits de la compagnie de la Baie d'Hudson sauvegardés |
| 212 | 35 | Lieut.-Governor to govern N.W. Territory for Canada | Le lieutenant-gouverneur administrera les territoires du N.-O. |
| 212 | 36 | Act 32 and 33 V., c. 3, extended and continued | L'Acte 32-33 Vict. c. 3, étendu et continué |

The printing of these marginal notes, original historical qualifications, and
publisher annotations does not close the independent amendment/revision source
chain. Current-law closure remains a separate editorial determination using the
named amending and overriding authorities.
