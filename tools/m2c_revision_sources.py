#!/usr/bin/env python3
"""Pin raw historical revision evidence; no consolidation status inferred."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from urllib.request import Request, urlopen
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'sources/m2c/revisions'

def fetch(pair):
    name, url = pair
    p = DEST / name
    if p.exists():
        m = json.loads(p.with_name(p.name+'.metadata.json').read_text())
        assert m['url'] == url and sha256(p.read_bytes()).hexdigest() == m['sha256']
        return {'file':name,'cached':True}
    try:
        with urlopen(url,timeout=45) as r:
            b=r.read(); m={'file':name,'url':url,'retrieved_utc':datetime.now(timezone.utc).isoformat(),'final_url':r.geturl(),'status':r.status,'content_type':r.headers.get_content_type(),'bytes':len(b),'sha256':sha256(b).hexdigest()}
        p.write_bytes(b);p.with_name(name+'.metadata.json').write_text(json.dumps(m,indent=2)+'\n')
        return {'file':name,'bytes':len(b),'type':m['content_type']}
    except Exception as e:
        return {'file':name,'url':url,'error':str(e)}

if __name__ == '__main__':
    DEST.mkdir(parents=True,exist_ok=True)
    args=sys.argv[1:]
    assert args and len(args)%2 == 0
    with ThreadPoolExecutor(max_workers=4) as pool:
        for result in pool.map(fetch,zip(args[::2],args[1::2])): print(json.dumps(result))
