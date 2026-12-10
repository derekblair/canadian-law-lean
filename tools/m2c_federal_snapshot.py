#!/usr/bin/env python3
"""Pin selected historical federal statutory page images; never infer status."""
import datetime
import hashlib
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'sources/m2c/federal'


def pin(url, name, **notes):
    """Retain original bytes and their retrieval identity; verify cached pins."""
    p = OUT / name
    metadata_path = p.with_name(p.name + '.metadata.json')
    if p.exists() and metadata_path.exists():
        metadata = json.loads(metadata_path.read_text())
        data = p.read_bytes()
        if (len(data) != metadata['bytes'] or
                hashlib.sha256(data).hexdigest() != metadata['sha256']):
            raise ValueError(f'Cached snapshot fails integrity check: {p}')
        return p
    request = Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urlopen(request, timeout=45) as response:
        data = response.read()
        final = response.url
    p.write_bytes(data)
    metadata = dict(
        file=p.name, url=url, final_url=final,
        retrieved_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        sha256=hashlib.sha256(data).hexdigest(), bytes=len(data), **notes,
    )
    metadata_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + '\n')
    print(name, len(data), flush=True)
    return p


def page(volume, label, name):
    """Resolve an exact printed-page label through the pinned viewer inventory."""
    catalogue_url = 'https://www.canadiana.ca/view/oocihm.' + volume
    catalogue = pin(
        catalogue_url, volume + '-catalogue.html',
        source_role='Canadiana catalogue and original printed-volume image inventory',
    )
    rows = re.findall(
        r'<option[^>]*data-uri="([^"]+)"[^>]*value="(\d+)"[^>]*>(.*?)</option>',
        catalogue.read_text(),
    )
    matches = [(url, number) for url, number, printed in rows if printed == label]
    if len(matches) != 1:
        raise ValueError(f'Ambiguous printed page: {volume}, {label}, {matches}')
    uri, sequence = matches[0]
    if not uri.endswith('/info.json'):
        raise ValueError(f'Unexpected image-information endpoint: {uri}')
    return pin(
        uri.removesuffix('/info.json') + '/full/max/0/default.jpg', name,
        source_role='Page scan of original Queen printer statutory volume held by Canadiana',
        catalogue_url=catalogue_url + '/' + sequence, printed_page=label,
    )


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for volume, language, pages in [
        ('9_08051_6_1', 'en', [31, 32, 33]),
        ('9_01840_6_1', 'fr', [32, 33, 34, 35]),
    ]:
        page(volume, 'title page', f'1877-{language}-title.jpg')
        for number in pages:
            page(volume, f'p. {number}', f'1877-c6-{language}-p{number}.jpg')
    for volume, language, pages in [
        ('9_08051_4_1', 'en', [261, 281, 282]),
        ('9_01840_4_1', 'fr', [273, 294, 295]),
    ]:
        page(volume, 'title page', f'1875-{language}-title.jpg')
        for number in pages:
            page(volume, f'p. {number}', f'1875-c49-{language}-p{number}.jpg')
    page('9_08051_6_1', 'p. liv', '1877-proclamation-candidate-liv.jpg')
    page('9_01840_6_1', 'p. lvi', '1877-proclamation-fr-plvi.jpg')
    for number in [96, 97, 98]:
        page('9_08051_10_1', f'p. {number}', f'1881-c14-en-p{number}.jpg')


if __name__ == '__main__':
    main()
