#!/usr/bin/env python3
"""Refresh only computed count tables in the frozen narrative pin manifest."""
from pathlib import Path
from collections import Counter
import json

ROOT=Path(__file__).resolve().parents[1]
rows=json.loads((ROOT/'data/corpus.json').read_text())
p=ROOT/'PIN-MANIFEST.md'
text=p.read_text()
prefix=text.split('## Exact inventory')[0]
suffix=text.split('## Frozen semantic scope')[1]
lines=['## Exact inventory','','| Act / language | Sections | All nodes | In force | Repealed | Spent |','|---|---:|---:|---:|---:|---:|']
for a,l in sorted({(r['act'],r['language']) for r in rows}):
    rs=[r for r in rows if (r['act'],r['language'])==(a,l)];c=Counter(r['status'] for r in rs)
    lines.append(f'| {a} / {l} | {sum(r["kind"]=="section" for r in rs)} | {len(rs)} | {c["inForce"]} | {c["repealed"]} | {c["spent"]} |')
sections=[r for r in rows if r['kind']=='section']
lines+=['',f'Total: **{len(rows)} language-specific nodes**, **{len(sections)} section instances**, **{len({r["key"] for r in sections})} distinct Act-qualified sections** (155 + 65 + 4).','', '| Node kind | Count |','|---|---:|']
for k,n in sorted(Counter(r['kind'] for r in rows).items()):lines.append(f'| {k} | {n} |')
lines+=['','## Counts by Act, language, part and status','','Counts below include every node kind; `data/counts.json` additionally separates every kind within each row.','','| Act | Lang | Part | In force | Repealed | Spent | Total |','|---|---|---|---:|---:|---:|---:|']
for a,l,part in sorted({(r['act'],r['language'],r['part']) for r in rows}):
    rs=[r for r in rows if (r['act'],r['language'],r['part'])==(a,l,part)];c=Counter(r['status'] for r in rs)
    lines.append(f'| {a} | {l} | {part or "Act / preamble"} | {c["inForce"]} | {c["repealed"]} | {c["spent"]} | {len(rs)} |')
p.write_text(prefix+'\n'.join(lines)+'\n\n## Frozen semantic scope'+suffix)
