import json, subprocess, sys, os, collections
sys.path.insert(0, os.path.expanduser("~/out204/raw/I204-negative-mass-sprite2/work"))
import select27
BIN = sys.argv[2]
recs, main, floor, rising, small = select27.select(sys.argv[1])
by = {}
for (f, c) in main: by.setdefault(f, []).append(c)
cnt = collections.Counter(); worst = collections.defaultdict(float); n=0
for f, cs in sorted(by.items()):
    p = subprocess.run(["nice","-n","10",BIN,"scan","--prec","dd","--mode","conserve","--fi",repr(f),"--c",",".join(repr(c) for c in cs)],capture_output=True,text=True)
    for ln in p.stdout.splitlines():
        r=json.loads(ln); st=main[(r["fi"],r["c"][0])]; n+=1
        for k in ("class","kind","xstar","bar","est","steps","l","resid"):
            if r[k]!=st[k]:
                cnt[k]+=1
                if k=="xstar" and r[k] and st[k]: worst[k]=max(worst[k],abs(r[k]/st[k]-1))
print(n,dict(cnt),dict(worst))
