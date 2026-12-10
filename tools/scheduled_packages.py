"""One registry for scheduled-document source packages and reviewed replacements.

Each follow-up stage replaces only its declared pending records. No stage
creates a parallel corpus or changes the frozen schedule identities.
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
BASE_PACKAGES = ['repealed', 'uk-simple', 'canadian-small', 'other', 'complex']
FOLLOWUP_PACKAGES = ['prairies', 'union-orders', 'boundary-resources-newfoundland']
FOLLOWUP_ITEMS = {2, 3, 4, 6, 10, 12, 13, 16, 21}
REPLACEMENT_STAGES = [
    ('m2b', FOLLOWUP_PACKAGES, FOLLOWUP_ITEMS),
    ('m2c', ['manitoba'], {2}),
]


def load_packages():
    documents = {}
    for name in BASE_PACKAGES:
        path = ROOT / f'data/m2/{name}.json'
        for doc in json.loads(path.read_text())['documents']:
            item = doc['schedule_item']
            assert item not in documents, ('Duplicate base owner', item)
            documents[item] = doc
    for stage, names, permitted_items in REPLACEMENT_STAGES:
        replaced = set()
        for name in names:
            path = ROOT / f'data/{stage}/{name}.json'
            if not path.exists():
                continue
            for doc in json.loads(path.read_text())['documents']:
                item = doc['schedule_item']
                assert item in permitted_items and item not in replaced, ('Invalid replacement owner', stage, item)
                assert documents[item]['closure_state'] == 'pending', ('Cannot replace a closed document', stage, item)
                assert documents[item]['act'] == doc['act'], ('Identity drift', stage, item)
                replaced.add(item)
                documents[item] = doc
    return documents
