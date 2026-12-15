import json, glob
for row in glob.glob('/input/*'):
    data = {}
    for rows in open(row):
        if rows.strip():
            rows = json.loads(rows)
            data.setdefault(rows.get('k'), []).append(rows.get('v'))
    for key, value in sorted(data.items()):
        print(key, len(value), sum(value), min(value), max(value), file=open(row.replace('in', 'out'), 'a'))