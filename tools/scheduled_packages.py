"""One registry for scheduled-document source packages and reviewed replacements.

M2b replaces only the nine source-pending M2 records. It does not create a
parallel corpus or change the frozen schedule identities.
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
BASE_PACKAGES = ['repealed', 'uk-simple', 'canadian-small', 'other', 'complex']
FOLLOWUP_PACKAGES = ['prairies', 'union-orders', 'boundary-resources-newfoundland']
FOLLOWUP_ITEMS = {2, 3, 4, 6, 10, 12, 13, 16, 21}


def load_packages():
    documents = {}
    for name in BASE_PACKAGES:
        path = ROOT / f'data/m2/{name}.json'
        for doc in json.loads(path.read_text())['documents']:
            item = doc['schedule_item']
            assert item not in documents, ('Duplicate base owner', item)
            documents[item] = doc
    replaced = set()
    for name in FOLLOWUP_PACKAGES:
        path = ROOT / f'data/m2b/{name}.json'
        if not path.exists():
            continue
        for doc in json.loads(path.read_text())['documents']:
            item = doc['schedule_item']
            assert item in FOLLOWUP_ITEMS and item not in replaced, ('Invalid replacement owner', item)
            assert documents[item]['closure_state'] == 'pending', ('M2b cannot replace a closed M2 document', item)
            assert documents[item]['act'] == doc['act'], ('Identity drift', item)
            replaced.add(item)
            documents[item] = doc
    return documents
