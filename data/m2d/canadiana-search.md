# Canadiana source search — M2d

Reviewed 2026-12-10 UTC. **No actual RSC 1927 c.124 ss.19–20 text acquired from these routes.** This is a bounded search result, not a claim that Canadiana or another archive can never supply it. No 1927 volume TOC was acquired, so the requested chapter identity check could not be completed here. The target is the ordinary statutory successor *Manitoba Supplementary Provisions Act*, distinct from the scheduled constitutional Manitoba Act, 1870.

## New angles and concrete results

The parent lane first tried ordinary `q=` GET URLs. Legacy Canadiana ignored that parameter: the page had an empty query form and 420,901 catalogue results. Those responses are invalid negative searches and are retained only as a diagnostic. Submitting the advertised POST form disclosed the correct `q0.0` GET parameter. The beta platform advertises `.json` alternate search results; this pass used that publicly linked output to inspect complete finite result sets.

| Attempt | Result and limit | Raw evidence |
|---|---|---|
| Legacy corrected English title phrase |57 results, all six pages inspected. Federal revised-statute volumes found are 1886, published 1887; also 1885 drafts. No 1927 federal volume. |`form-search.html`, `legacy-title-page2.html` through `legacy-title-page6.html`|
| Legacy corrected French title phrase |5 results, including 1886 French volumes 9_08082/9_08083; no 1927. The 1927 term appended to the fielded query was not relied upon as a date filter. |`corrected-fr1927.html`|
| Beta broad English title search `revised statutes` |67 of 67 records returned on one page; every title/date reviewed. No 1927 federal revision. |`beta-title-en.json`|
| Beta exact English title phrase |55 of 55 records; no 1927 federal revision. Exact phrase plus 1927 in title returns 0. These are different title-search semantics from legacy, not silently equal counts. |`beta-title-en-exact.json`, `beta-title-en1927.json`|
| Beta French spelling/normalization check |Plain/unaccented and precomposed accented queries returned 0 despite the known 1886 titles. A query with decomposed-accent NFD `statuts revisés` returns 5, matching the legacy French census. The initial zeros were not treated as absence evidence. |`beta-title-fr.json`, `beta-title-fr-accented.json`, `beta-title-fr-old.json`, `beta-fr-nfd.json`|
| Beta broader French title search `statuts Canada` |75 of 75 records inspected; includes the known 1886 French revision and no 1927 revision. |`beta-statuts-canada.json`|
| Beta all-fields phrase `Manitoba Supplementary` |25 of 25 records inspected. Specific records date before 1927; remaining records are serial parents. No target chapter volume. |`beta-supplementary.json`|
| Beta French all-fields `dispositions supplémentaires` Manitoba |12 of 12 records inspected, pre-1927 specific items and serial parents; no target chapter. |`beta-supplementaires.json`|
| Beta all-fields `revised statutes` 1927 |100 of 100 records inspected; legal compilations, other statutes, debates, newspapers and serial parents, no 1927 revision volume. Catalogue records are not statutory witnesses. |`beta-full1927.json`|
| Beta broad `Manitoba 124 1927` |1,937 results; first 100 titles inspected, predominantly newspapers/maps and unrelated debates. This broad query was not exhausted and is not an exclusion claim. Exact successor-title searches were used to narrow it. |`beta-manitoba124.json`|
| Beta `statuts` title exploration |200 results; first 100 inspected in descending publication order. Superseded for the bounded federal-title census by the complete 75-record `statuts Canada` query. |`beta-statuts.json`|
| Héritage broad `revised statutes` |708 records, first 100 inspected; manuscript reels and fonds, not a 1927 published volume. This broad result set was not exhausted. |`heritage-title.json`|
| Héritage exact `Manitoba Supplementary` |8 of 8 records: 4 reels and 4 parent archival records. All five linked matching page images were downloaded and visually inspected, as below. No 1927 clause witness. |`heritage-manitoba-supplementary.json`, `heritage-supplementary-results.html`|

## All Héritage exact-phrase page hits

The result links supply image sequence numbers. The pinned IIIF manifests map those sequence numbers to raw image URLs. These are archival manuscript records and search false positives, not a new statutory source.

| Reel / image | Observed content | Why it does not satisfy the target |
|---|---|---|
|H-1515/668|Printed Commons p.4262, correspondence about 1935 relief and road agreements. The phrase occurs across words describing Manitoba supplementary agreements.|Not the Supplementary Provisions Act or either missing clause.|
|C-12037/231|Copy of 1913-09-20 order concerning St. Peters highway. It explicitly cites Manitoba Supplementary Provisions Act, RSC 1906 c.99 s.9.|Different year and section; no 1927 ss.19–20 text.|
|C-10203/1064|1902-03-19 Department of Interior letter about a scrip claim and a “Manitoba Supplementary” list.|Individual administrative correspondence before 1927, not the target statute.|
|C-14859/492|1891-02-03 copy concerning a Manitoba supplementary grant claim, with 1886 deadline.|Before 1927; no statutory clause text.|
|C-14859/493|1891-01-17 correspondence about the same grant application.|Before 1927; no statutory clause text.|

## Reproducibility

`data/m2d/canadiana-catalogue-census.json` is a derived compact census of every record from the complete finite searches above; raw JSON remains unchanged. All raw responses below have adjacent metadata containing exact requested/final URL, request method/body where relevant, retrieval UTC, HTTP status, byte count and SHA256. All hashes and lengths were checked after writing. Successful HTTP 200 only establishes retrieval, not relevance or legal authority.

The five source images were visually inspected. No text was reconstructed from the 1906 predecessor, a search snippet, a table mapping, or memory. No formal corpus, reference, theorem or status was changed by this search.

## Exact requests

All paths below are relative to `sources/m2d/canadiana/`.

|File|Status|Exact requested URL|
|---|---:|---|
|`beta-fr-nfd.json`|200|https://www2-beta.canadiana.ca/catalogue.json?q=%22statuts+revise%CC%81s%22&search_field=full_title_tsim&per_page=100&lang=en|
|`beta-full1927.json`|200|https://www2-beta.canadiana.ca/catalogue.json?q=%22revised+statutes%22+1927&search_field=all_fields&per_page=100&lang=en|
|`beta-manitoba124.json`|200|https://www2-beta.canadiana.ca/catalogue.json?q=Manitoba+124+1927&search_field=all_fields&lang=en&per_page=100|
|`beta-statuts-canada.json`|200|https://www2-beta.canadiana.ca/catalogue.json?q=statuts+Canada&search_field=full_title_tsim&lang=en&per_page=100&sort=year-desc|
|`beta-statuts.json`|200|https://www2-beta.canadiana.ca/catalogue.json?q=statuts&search_field=full_title_tsim&lang=en&per_page=100&sort=year-desc|
|`beta-supplementaires.json`|200|https://www2-beta.canadiana.ca/catalogue.json?q=%22dispositions+suppl%C3%A9mentaires%22+Manitoba&search_field=all_fields&lang=en&per_page=100|
|`beta-supplementary.json`|200|https://www2-beta.canadiana.ca/catalogue.json?q=%22Manitoba+Supplementary%22&search_field=all_fields&lang=en&per_page=100|
|`beta-title-en-exact.json`|200|https://www2-beta.canadiana.ca/catalogue.json?q=%22revised+statutes%22&search_field=full_title_tsim&lang=en&per_page=100|
|`beta-title-en.json`|200|https://www2-beta.canadiana.ca/catalogue.json?q=revised+statutes&search_field=full_title_tsim&lang=en&per_page=100|
|`beta-title-en1927.json`|200|https://www2-beta.canadiana.ca/catalogue.json?q=%22revised+statutes%22+1927&search_field=full_title_tsim&lang=en&per_page=100|
|`beta-title-fr-accented.json`|200|https://www2-beta.canadiana.ca/catalogue.json?q=%22statuts+r%C3%A9vis%C3%A9s%22&search_field=full_title_tsim&lang=en&per_page=100|
|`beta-title-fr-old.json`|200|https://www2-beta.canadiana.ca/catalogue.json?q=%22statuts+revis%C3%A9s%22&search_field=full_title_tsim&lang=en&per_page=100|
|`beta-title-fr.json`|200|https://www2-beta.canadiana.ca/catalogue.json?q=statuts+revises&search_field=full_title_tsim&lang=en&per_page=100|
|`beta.html`|200|https://bit.ly/3UFbGh4|
|`beta1927.html`|200|https://www2-beta.canadiana.ca/catalogue?q=%22revised+statutes%22+1927&search_field=all_fields&lang=en|
|`corrected-en1927.html`|200|https://www.canadiana.ca/search?q0.0=ti%3A%22revised+statutes%22+1927|
|`corrected-fr1927.html`|200|https://www.canadiana.ca/search?q0.0=ti%3A%22statuts+revises%22+1927|
|`form-search.html`|200|https://www.canadiana.ca/search/post|
|`heritage-c10203-manifest.json`|200|https://heritage-iiif-pres.canadiana.ca/manifest/69429/m0348gf0n65f|
|`heritage-c10203-p1064.jpg`|200|https://heritage-iiif-image.canadiana.ca/iiif/2/69429%2fc0kw57d3vw3m/full/max/0/default.jpg|
|`heritage-c10203.html`|200|https://heritage-beta.canadiana.ca/catalogue/oocihm.lac_reel_c10203?q=%22Manitoba+Supplementary%22&search_field=all_fields&lang=en|
|`heritage-c12037-manifest.json`|200|https://heritage-iiif-pres.canadiana.ca/manifest/69429/m0sj19k46g4w|
|`heritage-c12037-p231.jpg`|200|https://heritage-iiif-image.canadiana.ca/iiif/2/69429%2fc01c1tf1jw6k/full/max/0/default.jpg|
|`heritage-c12037.html`|200|https://heritage-beta.canadiana.ca/catalogue/oocihm.lac_reel_c12037?q=%22Manitoba+Supplementary%22&search_field=all_fields&lang=en|
|`heritage-c14859-manifest.json`|200|https://heritage-iiif-pres.canadiana.ca/manifest/69429/m0kh0dv1d763|
|`heritage-c14859-p492.jpg`|200|https://heritage-iiif-image.canadiana.ca/iiif/2/69429%2fc0hd7np5523v/full/max/0/default.jpg|
|`heritage-c14859-p493.jpg`|200|https://heritage-iiif-image.canadiana.ca/iiif/2/69429%2fc0cr5n90bf5s/full/max/0/default.jpg|
|`heritage-c14859.html`|200|https://heritage-beta.canadiana.ca/catalogue/oocihm.lac_reel_c14859?q=%22Manitoba+Supplementary%22&search_field=all_fields&lang=en|
|`heritage-h1515-manifest.json`|200|https://heritage-iiif-pres.canadiana.ca/manifest/69429/m0n58cf9jw7h|
|`heritage-h1515-p668.jpg`|200|https://heritage-iiif-image.canadiana.ca/iiif/2/69429%2fc00k26b5hs2b/full/max/0/default.jpg|
|`heritage-h1515.html`|200|https://heritage-beta.canadiana.ca/catalogue/oocihm.lac_reel_h1515?q=%22Manitoba+Supplementary%22&search_field=all_fields&lang=en|
|`heritage-manitoba-supplementary.json`|200|https://heritage-beta.canadiana.ca/catalogue.json?q=%22Manitoba+Supplementary%22&search_field=all_fields&per_page=100&lang=en|
|`heritage-supplementary-results.html`|200|https://heritage-beta.canadiana.ca/catalogue?q=%22Manitoba+Supplementary%22&search_field=all_fields&per_page=100&lang=en|
|`heritage-title.json`|200|https://heritage-beta.canadiana.ca/catalogue.json?q=%22revised+statutes%22&search_field=all_fields&per_page=100&lang=en|
|`legacy-title-page2.html`|200|https://www.canadiana.ca/search/general/2?q0.0=ti%3A%22revised+statutes%22|
|`legacy-title-page3.html`|200|https://www.canadiana.ca/search/general/3?q0.0=ti%3A%22revised+statutes%22|
|`legacy-title-page4.html`|200|https://www.canadiana.ca/search/general/4?q0.0=ti%3A%22revised+statutes%22|
|`legacy-title-page5.html`|200|https://www.canadiana.ca/search/general/5?q0.0=ti%3A%22revised+statutes%22|
|`legacy-title-page6.html`|200|https://www.canadiana.ca/search/general/6?q0.0=ti%3A%22revised+statutes%22|
|`search-en.html`|200|https://www.canadiana.ca/search/?q=%22revised%20statutes%22%201927|
|`search-tips.html`|200|https://www.canadiana.ca/search-tips|
|`title-en.html`|200|https://www.canadiana.ca/search?q=%22revised+statutes%22&field=ti|
|`title-fr.html`|200|https://www.canadiana.ca/search?q=%22statuts+revis%C3%A9s%22&field=ti|

43 raw files verified.
