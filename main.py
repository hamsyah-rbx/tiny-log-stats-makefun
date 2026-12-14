import glob,json
f=glob.glob("/input/*")[0]
d={}
for l in open(f):
 if l.strip():r=json.loads(l);d.setdefault(r["k"],[]).append(r["v"])
open("/output/"+f[7:-2]+"out","w").writelines(f"{k} {len(v)} {sum(v)} {min(v)} {max(v)}\n"for k,v in sorted(d.items()))