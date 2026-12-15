import json, glob
for rows in glob.glob('/input/*'):
    data = {}
    for row in (json.loads(row) for row in open(rows) if row.strip()):
        data.setdefault(row.get('k'), []).append(row.get('v'))
    for key, value in sorted(data.items()):
        print(key, len(value), sum(value), min(value), max(value), file=open(rows.replace('in', 'out'), 'a'))