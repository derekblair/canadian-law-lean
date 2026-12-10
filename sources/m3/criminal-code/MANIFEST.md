# M3 Criminal Code source manifest

Original bytes of the Justice Laws consolidation of the *Criminal Code*,
R.S.C. 1985, c. C-46, in both authoritative languages. XML is the primary
structured source; the full-text HTML pages are an independent inventory
witness; the index pages record the published currency dates. Attempts,
including transient connection resets, are in `data/m3/acquisition.json`.

| File | Role | URL | Retrieved UTC | Bytes | SHA-256 |
|---|---|---|---|---:|---|
| `C-46-eng.xml` | Primary structured English consolidation (Justice Laws XML) | https://laws-lois.justice.gc.ca/eng/XML/C-46.xml | 2026-12-10T07:13:06.845523+00:00 | 5786751 | `b66ca89ff640b400f77d38fae60b43b380d32abc7b03992efa94c1296b6e6fc2` |
| `C-46-fra.xml` | Primary structured French consolidation (Justice Laws XML) | https://laws-lois.justice.gc.ca/fra/XML/C-46.xml | 2026-12-10T07:16:03.136663+00:00 | 5999016 | `f797cf28a86b0e214ec95115f029933cd5e8e2e7b293a0a51304d100cf67c7f2` |
| `C-46-eng-fulltext.html` | English full-text HTML rendering; independent inventory witness | https://laws-lois.justice.gc.ca/eng/acts/C-46/FullText.html | 2026-12-10T07:18:45.783786+00:00 | 4985488 | `801d5f4d472155088d3d1c557ee954f71591faf5378dd130fbaaea6b88897b22` |
| `C-46-fra-textecomplet.html` | French full-text HTML rendering; independent inventory witness | https://laws-lois.justice.gc.ca/fra/lois/C-46/TexteComplet.html | 2026-12-10T07:37:16.747640+00:00 | 5234537 | `ef66dd02810d6e1c1001eb8a2e4807a838ff36db7464513d45b6fa4af35b7144` |
| `C-46-eng-index.html` | English Act index page: currency and last-amended dates | https://laws-lois.justice.gc.ca/eng/acts/C-46/index.html | 2026-12-10T07:51:39.874555+00:00 | 116063 | `acf4816739518240ab0aaca92f365673f649f5a101ca18b499f2f521388870cc` |
| `C-46-fra-index.html` | French Act index page: currency and last-amended dates | https://laws-lois.justice.gc.ca/fra/lois/C-46/index.html | 2026-12-10T07:51:55.769164+00:00 | 122044 | `008d0361473c0cef118e4317d6703eac61df59b9abc40495c1073d564b64c399` |

Verify offline: `python3 tools/m3_snapshot.py --verify`.
