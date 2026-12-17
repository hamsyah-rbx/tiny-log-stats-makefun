
import json, glob
for line in glob.glob('/input/*'):
    data = {}
    [data.setdefault(json.loads(line).get('k'), []).append(json.loads(line).get('v')) for line in open(line) if line.split()]
    for key, value in sorted(data.items()):
        print(key, len(value), sum(value), min(value), max(value), file = open('out'.join(line.split('in')), 'a'))