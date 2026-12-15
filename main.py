

import json, glob
for row in glob.glob('/input/*'):
    data = {}
    for value in (json.loads(row) for row in open(row) if row.split()):
        data.setdefault(value.get('k'), []).append(value.get('v'))
    for key, value in sorted(data.items()):
        print(key, len(value), sum(value), min(value), max(value), file = open('out'.join(row.split('in')), 'a'))