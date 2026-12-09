# Source manifest

Pinned source-acquisition evidence for M1; see `../PIN-MANIFEST.md` for counts and scope.
CanLII was inaccessible; the owner waived that gate on 2026-12-09 (see `../BLOCKED.md`).
The official PDF text-layer inventory cross-check is recorded in `../PDF-INVENTORY.md`.
Justice files are office-consolidation materials. The French CA1867 translation
contained in full-document source files remains excluded from the formal corpus.
Retrieved bytes are retained unchanged; hashes below were verified offline.

`secondary/audit-result.json` is generated audit output, not a downloaded source.

| File | Retrieved (UTC) | Bytes | SHA-256 | URL |
|---|---|---:|---|---|
| `sources/justice/fra-fulltext.html` | 2026-12-09 | 403981 | `b5b0385061717fa04b616bfd52995d9f6aa69565e3d6b53044d66cc76f275e04` | https://laws.justice.gc.ca/fra/const/TexteComplet.html |
| `sources/secondary/canlii-blog.html` | 2026-12-09T19:00:13.390124+00:00 | 51410 | `5defe94584bef64a5761c6534ad02a34fdbdcb6c96cd0768c75e486e5d5629fe` | https://blog.canlii.org/2022/05/05/a-primer-to-legislation-on-canlii/amp/ |
| `sources/secondary/doj-foreword-en.html` | 2026-12-09T19:00:13.418425+00:00 | 25255 | `a09acee7aec18bfcc71999560aded8917fe017b5505e56047d9ad8a2b2f4e8bc` | https://laws.justice.gc.ca/eng/ConstRpt/Const_index.html |
| `sources/secondary/github-commit.json` | 2026-12-09T19:00:58.141329+00:00 | 1214159 | `abf7f2b0132c0dd9e9465ca8d6b56ded243fa0a9721f5f0d9288a5ebfa527725` | https://api.github.com/repos/justicecanada/laws-lois-xml/commits/main |
| `sources/secondary/github-lookup.xml` | 2026-12-09T19:00:12.980132+00:00 | 4495224 | `36a6254f4f6a42fe518f3bd1159cbea1a93a39ddfe5b3a2ed37149df1b4cd2d9` | https://raw.githubusercontent.com/justicecanada/laws-lois-xml/855cdfc65207a6906c414e09a77d7f93267c5356/lookup/lookup.xml |
| `sources/secondary/github-tree-object.json` | 2026-12-09T19:01:26.021951+00:00 | 3973054 | `c7cc9547c71bbb0a153f30d47d1d472ab0e6afc97122beb9d0b72e8073b814d2` | https://api.github.com/repos/justicecanada/laws-lois-xml/git/trees/02ae1b9b3132fc635560c4275b395c8508724068?recursive=1 |
| `sources/secondary/github-tree.json` | 2026-12-09T18:59:47.845492+00:00 | 3973054 | `61457022be7bbde5992fee7f2d86dc7071b7794d053371cd16436efa12078b5a` | https://api.github.com/repos/justicecanada/laws-lois-xml/git/trees/main?recursive=1 |
| `sources/semantics/43d5537d.html` | 2026-12-09T19:00:27.531316+00:00 | 383607 | `52cf9a271409e543099616c95fe0916e6a137dac6941939573af2b13046ad632` | http://laws-lois.justice.gc.ca/eng/Const/FullText.html |
| `sources/semantics/4936b0bb.html` | 2026-12-09T19:00:18.990215+00:00 | 60361 | `a9c6a2dc72691729d70c9205451acd35d7fdd76db23688cb81646c2b92866ab4` | https://laws-lois.justice.gc.ca/eng/const/page-3.html |
| `sources/semantics/4c1508ec.html` | 2026-12-09T19:00:27.462990+00:00 | 383607 | `52cf9a271409e543099616c95fe0916e6a137dac6941939573af2b13046ad632` | https://www.laws-lois.justice.gc.ca/eng/Const/FullText.html?wbdisable=true |
| `sources/semantics/61997ed1.html` | 2026-12-09T19:00:19.606707+00:00 | 383606 | `e667b7e5ad4a86385bc5523a26bf43d6b725fb63e4ae2a8dda89d44d8f29713b` | https://laws-lois.justice.gc.ca/eng/Const/FullText.html |
| `sources/semantics/ba647721.pdf` | 2026-12-09T19:00:20.103054+00:00 | 717135 | `9a1589a94f14b74e3d5708f84fec3c89bdb23778f609b23d58a34fcc905657ba` | https://laws-lois.justice.gc.ca/PDF/CONST_TRD.pdf |
| `sources/semantics/ffe5159d.pdf` | 2026-12-09T19:00:27.646749+00:00 | 717135 | `9a1589a94f14b74e3d5708f84fec3c89bdb23778f609b23d58a34fcc905657ba` | https://www.laws-lois.justice.gc.ca/PDF/Const_TRD.pdf |

Regenerate and verify with `python3 tools/source_manifest.py`.
