import json, glob
for line in glob.glob('/input/*'):
    data = {}
    for row in (json.loads(row) for row in open(line) if row.split()):
        data.setdefault(row.get('k'), []).append(row.get('v'))
    for key, value in sorted(data.items()):
        print(key, len(value), sum(value), min(value), max(value), file=open('out'.join(line.split('in')), 'a'))