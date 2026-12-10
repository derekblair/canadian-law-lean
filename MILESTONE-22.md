# Milestone 22 — M3 tranche 1: Criminal Code snapshot and pin

*Pushed as MILESTONE-19.md (`9e4eafc`); renumbered 22 when main was merged in, because the concurrent M2e lane had taken milestones 19–21.*

**Source gate: PASS for the primary sources. Build: not applicable to this source-only milestone.**

The Justice Laws consolidation of the *Criminal Code*, R.S.C. 1985, c. C-46, is
pinned in both authoritative languages: English and French XML (primary
structured sources) and the English full-text HTML (independent inventory
witness), each with URL, retrieval timestamp, byte count and SHA-256 in a
sidecar and in `sources/m3/criminal-code/MANIFEST.json`. The French full-text
HTML and both index pages were still being retried through connection resets
when this milestone was cut; every attempt is logged in
`data/m3/acquisition.json`, and they are added by a later commit if retrieval
succeeds. Nothing in the census depends on them.

`PIN-MANIFEST-M3.md` (generated) records the snapshot date (retrieved
2026-12-10 UTC; consolidation point in time 2026-07-18), exact section and unit
counts by Part and status in both languages (1,696 sections: 1,568 in force,
127 repealed, 1 editorial placeholder; English and French section inventories
agree exactly), the bilingual position, the schedules and forms, the
not-in-force amendment apparatus (29 items, parsed identically in both
languages) and the whole-Code tranche map (43 divisions in 11 tranches, in
order). Pin-level catalogue findings are generated into FAULTS.md (M3-F001–F005).

Regenerate: `python3 tools/m3_extract.py && python3 tools/m3_manifest.py &&
python3 tools/m3_faults.py`; verify bytes: `python3 tools/m3_snapshot.py --verify`
and `python3 tools/source_manifest.py`.
