import glob, json
for file in glob.glob('/input/*'):
    data = {}
    for line in open(file):
        if line.strip():
            line = json.loads(line)
            data.setdefault(line.get('k'), []).append(line.get('v'))
    for key, value in sorted(data.items()):
        print(key, len(value), sum(value), min(value), max(value), file=open(file.replace('in', 'out'), 'a'))