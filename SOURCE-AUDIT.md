# Independent source audit

**Updated status:** the owner subsequently waived CanLII as a blocking gate
and authorized an official-PDF text-layer inventory cross-check. That check
is recorded in `PDF-INVENTORY.md`. The access failures below remain valid;
they no longer require stopping the authorized work.

Retrieval date: 2026-12-09 UTC. Saved evidence and unsuccessful retrieval
attempts are recorded in `sources/secondary/metadata.json`; each saved file
has its URL, retrieval timestamp, size and SHA-256. Run
`python3 tools/source_audit.py` to verify the saved evidence offline.

## CanLII cross-check: blocked

The official [CanLII legislation guide](https://blog.canlii.org/2022/05/05/a-primer-to-legislation-on-canlii/amp/)
was successfully retrieved as `canlii-blog.html`. Its Constitutional Acts
database link points to `https://www.canlii.org/en/ca/laws/const/`.

The index and the following routes returned HTTP 403 to direct retrieval:

| Family | Routes attempted |
| --- | --- |
| Constitutional index | `/en/ca/laws/const/` on `www.canlii.org` and `canlii.org` |
| Constitutional pages | `/en/ca/laws/const/const1867.html`, `/en/ca/laws/const/const1982.html`, `/en/ca/laws/const/canada1982.html` |
| Alternate constitutional routes | `/en/ca/const/const1867.html`, `/en/ca/const/const1982.html` |
| Historical constitutional routes | `/ca/const_en/const1867.html`, `/ca/const_en/const1982.html` |
| Statute routes | `/en/ca/laws/stat/30---31-vict-c-3/latest/30---31-vict-c-3.html`; `/en/ca/laws/stat/schedule-b-to-the-canada-act-1982-uk-1982-c-11/latest/schedule-b-to-the-canada-act-1982-uk-1982-c-11.html`; `/en/ca/laws/stat/1982-c-11-uk/latest/1982-c-11-uk.html` |

The statute routes and separate Canada Act route are candidate routes, not
verified canonical pages: 403 prevents determining whether they exist.
Repeated retrieval of the constitutional index and 1867 page also failed.
Both Python urllib and curl returned 403. A curl header check identified
`x-datadome: protected`; session cookies and challenge URLs were not retained.
The web retrieval tool independently reported inaccessible URLs for the
constitutional index, both with-`laws` pages, both without-`laws` pages, and
the 1867/1982 statute routes. No access-control circumvention was attempted.

**No CanLII section inventory was obtained. No agreement or disagreement
between CanLII and Justice can be claimed.** This was initially a blocked
mandatory source check, not a substantive legislative inconsistency. The
owner's later waiver permits the documented official-PDF substitute.

## Justice Canada XML repository

The repository's recursive tree and bilingual lookup index were retrieved
from [justicecanada/laws-lois-xml](https://github.com/justicecanada/laws-lois-xml).
The lookup contains 1,792 statute records and 7,816 regulation records.
Neither the English nor French title of any of the three target Acts occurs
as a `ShortTitle` or `ReversedShortTitle`. The complete recursive tree has
15,806 entries, reports `truncated: false`, and contains no path matching
`const`, `1867`, or `1982`.

Related constitutional amending legislation is present in the lookup;
that is not the requested consolidated constitutional corpus. In this
pinned repository state the three consolidated target Acts are absent.
The audit script records the commit/tree identities and exact related-title
matches, distinguishing those from the absent target titles.

## French 1867 exclusion and authority

The Justice [1990-version foreword](https://laws.justice.gc.ca/eng/ConstRpt/Const_index.html)
was retrieved as `doj-foreword-en.html`. It explains that the committee's
report was tabled in December 1990; the French 1867 consolidation remains
unauthoritative, except for certain amendments enacted bilingually. The
proclamation required by the constitutional amendment procedures has not
enacted that consolidated French version. Constitution Act, 1982 s. 55
provides for preparation and enactment; s. 57 makes the 1982 Act's English
and French versions equally authoritative. Canada Act 1982 s. 3 gives its
French version equal authority in Canada. This supports the brief's
asymmetric corpus boundary without asserting that every individual French
1867 amendment is unauthoritative.

The foreword also distinguishes textual amendments, non-textual changes,
and provincial amendments under s. 45. Italics identify the latter (for
example s. 90Q.1); provincial marginal notes are administrative additions.
An HTML inventory therefore measures the office consolidation, not all
operative constitutional law independently of its editorial presentation.

## Scope of this audit

No source comparison, proof milestone, or clean build is certified here.
The primary Justice snapshot and provision parser belong to the author lane.
Further anomaly/amendment analysis was initially stopped after the CanLII
source barrier was established. Work resumed under the subsequent waiver.
