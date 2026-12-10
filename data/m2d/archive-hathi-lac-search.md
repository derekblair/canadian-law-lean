# M2d Internet Archive, HathiTrust, LAC and public-reader checks

Reviewed2026-12-10UTC. Actual RSC1927c124ss19–20 wording was not acquired.
Exact request/final URLs and response hashes are in adjacent metadata and
`attempts.json`; this report explains what was actually learned.

## Internet Archive — new filters, complete finite results

All four requests used the public advanced-search endpoint, requested500rows,
and returned fewer than500. They do not search every book's full text or prove
absence under every conceivable miscataloguing.

| Raw JSON | Query/new angle | Outcome |
|---|---|---|
|`archive/year1927.json`|`(title:(statutes OR statuts) AND (year:1927 OR year:1928))`; no Canada creator restriction|20records, all inspected. Ontario1927volumes are provincial; no federal1927revision volume.|
|`archive/federalrevisions.json`|`title:("revised statutes of Canada") OR title:("statuts revises du Canada")`; no creator restriction|54records, all inspected, including1952uploads without creator/year metadata. No1927federal main volume.|
|`archive/manitoba.json`|`title:(Manitoba) AND (title:(supplementary) OR title:(dispositions))`|111records, all inspected; departmental estimates/accounts and other unrelated titles, no successor chapter text.|
|`archive/all-metadata1927.json`|`1927 AND ("revised statutes" OR "statuts revises") AND Canada`; metadata beyond title|5records:1927criminal-code-only item, two1942indexes, government-publications collection, Montreal map. No c124volume.|

The1927Criminal Code identifier is`1927-criminal-code`; its title is not a
claim that the entire revised-statute set is embedded. No text from it was
promoted to c124. The broader metadata and bilingual/no-creator queries are
new angles beyond M2c's39-record creator-filtered query.

## HathiTrust

`hathi/title-search.html` and`hathi/title-fr.html` pin title searches for
`revised statutes of canada 1927` and`statuts revises canada 1927` respectively.
Both returned403 challenge pages. `hathi/oclc1295507321.json` is also an HTML403
response despite its requested JSON suffix. The new OCLC came from Google's
advertised library link, unlike the three identifiers tested in M2c. No
catalogue record or statutory text was obtained. M2c's empty API results under
other identifiers were not treated as proof of no holdings.

## LAC and supplementary Government Publications catalogue

`lac/collection-search.html` returned403 for the title request. The separate
Aurora catalogue request in`lac/aurora1927.html` returned200 with a JavaScript
application shell, no results. A2026-12-10UTC attempt through the configured
CUA browser tool returned exactly`The browser access host is unavailable`.
No browser results are claimed, and no challenge was solved or bypassed.

Government Publications is a separate official catalogue, not a claim of
exhaustive LAC holdings. Its initial broad`"revised statutes" 1927` search
returned447results dominated by1927publications; that broad result set was not
exhausted. The narrower`"revised statutes"` query returned50results. All five
10-result pages were pinned and inspected:1985revision volumes and related
modern/index publications, no1927main volume. The requested100-page-size
parameter was ignored; following all five actual pages avoided a false census.
The form's control-number field (labelled with catalogue number and ISBN as
examples), queried with`YX43`, returned0. This does not establish absence of
all catalogue-number variants. Exact phrase`"Manitoba supplementary"`
returned one unrelated seniors'-housing publication. These are finite query
outcomes, not a claim that the government's collections lack the volume.

The actual1929Turgeon commission report was subsequently recovered from LAC's
archive using its advertised Continue link, as detailed in`court-search.md`.
It did not contain a candidate for the missing clauses.

## HeinOnline — direct public catalogue and reader outcomes

The public catalogue in`other/hein-public-catalogue.html` links a1927set record,
pinned as`hein1927-volumes.html`, enumerating volumes1–5. Its volume3link leads
to`hein-vol3-landing.html`, a subscription notice with a public title-page
preview and OCR identifying VolumeIII, Ottawa, Acland,1927. This is additional
volume identification, not chapter identity or the actual clauses.

Normal `HOL/Index` and `HOL/Page` requests for handle
`hein.castatutes/rsdadac0003`, the latter with printed-page locator2731,
returned403 at both the reader's`heinonline.org`host and public
`access.heinonline.com`host. The four raw403responses are retained. The
subscription notice and rejected reader requests were not worked around by
changing preview-image internals or credentials. No paid/institutional access
or outgoing request was initiated.

## Tool availability

Lean4.35.0 was already installed and used without installation. FirecrawlCLI
was present but reported`Not authenticated`; ordinary web discovery and direct
public downloads were used. The pinned pages and structured attempt ledger
distinguish errors, search diagnostics, catalogue records and actual images.
