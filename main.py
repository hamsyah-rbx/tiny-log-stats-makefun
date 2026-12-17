
import json, glob
for row in glob.glob('/input/*'):
    items = {}
    set(items.setdefault(json.loads(row).get('k'), []).append(json.loads(row).get('v')) for row in open(row) if row.split())
    for key, value in sorted(items.items()):
        print(key, len(value), sum(value), min(value), max(value), file = open('out'.join(row.split('in')), 'a'))