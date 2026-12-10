#!/usr/bin/env python3
"""Targeted public Manitoba sources; retrieved bytes have adjacent metadata."""
from pathlib import Path
import datetime, hashlib, html, json, re, urllib.request
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'sources/m2c/provincial'
OUT.mkdir(parents=True,exist_ok=True)
def pin(name,url,note=''):
    r=urllib.request.urlopen(url,timeout=45); b=r.read()
    (OUT/name).write_bytes(b)
    metadata={'file':name,'url':url,'final_url':r.url,'retrieved_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'content_type':r.headers.get('content-type'),'source_note':note}
    (OUT/(name+'.metadata.json')).write_text(json.dumps(metadata,indent=2,ensure_ascii=False)+'\n')
    print(name,len(b),flush=True)
    return b
def google_page(page):
    base='https://books.google.com/books?id=BqJgrZ8g7SoC&pg='+page
    b=pin('manitoba1876-fr-'+page+'.html',base,'Public Google Books page wrapper for Harvard original printed statute scan, not an official government hosting service.')
    s=b.decode('latin1')
    m=re.search(r'<img class=html-div src="([^"]+)"',s)
    if m:
        pin('manitoba1876-fr-'+page+'.png',html.unescape(m.group(1)),'Primary printed statute scan via Google Books; stable page URL '+base)
if __name__=='__main__':
    for page in ['PP1','PA1','PA130','PA131','PA132','PA133']:
        google_page(page)
    pin('manitoba-elections-current.pdf','https://web2.gov.mb.ca/laws/statutes/ccsm/_pdf.php?cap=e030','Official bilingual current provincial Elections Act; independent later electoral law, not a textual replacement of ManitobaAct1870.')
    pin('manitoba-electoral-divisions-current.pdf','https://web2.gov.mb.ca/laws/statutes/ccsm/_pdf.php?cap=e040','Official bilingual current Electoral Divisions Act; successor electoral division rules, not a literal amendment to ManitobaAct1870 s16.')
    pin('manitoba-library-access.html','https://www.gov.mb.ca/leg-lib/','Official library notice: digital collection temporarily unavailable; finding-aid/access record only.')
