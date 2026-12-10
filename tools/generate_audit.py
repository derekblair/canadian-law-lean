#!/usr/bin/env python3
"""Put every public named theorem in the explicit Lean axiom audit."""
from pathlib import Path
import json
import re

ROOT=Path(__file__).resolve().parents[1]
theorems=[]
modules=[]
for path in sorted((ROOT/'CanadianLaw').rglob('*.lean')):
    if path.name=='Audit.lean':continue
    namespace=[]
    module='.'.join(path.relative_to(ROOT).with_suffix('').parts)
    modules.append(module)
    for number,line in enumerate(path.read_text().splitlines(),1):
        m=re.match(r'namespace\s+(\S+)',line)
        if m:namespace.append(m.group(1))
        m=re.match(r'theorem\s+([\w.]+)',line)
        if m:
            name='.'.join(namespace+[m.group(1)])
            theorems.append(dict(name=name,module=module,line=number))
        if re.match(r'end(?:\s|$)',line) and namespace:namespace.pop()
lines=['-- Generated: every public named theorem in the library (M1, M2 and M3) is audited.']
lines += ['import '+module for module in modules]
lines+=['']+['#print axioms '+t['name'] for t in theorems]+['']
(ROOT/'CanadianLaw/Audit.lean').write_text('\n'.join(lines))
(ROOT/'verification').mkdir(exist_ok=True)
(ROOT/'verification/theorems.json').write_text(json.dumps(theorems,indent=2)+'\n')
print('Audit covers',len(theorems),'named theorems.')
