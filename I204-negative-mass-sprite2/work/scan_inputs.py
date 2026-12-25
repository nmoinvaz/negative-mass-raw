# selects #183's stored records that #204 walks (reads I183-rpi5/dump_run_04a, default-flag scans)
import json,glob,sys
D=sys.argv[1]
recs={}
for f in sorted(glob.glob(D+"/offgrid_*.jsonl")):
    L=open(f).read().splitlines()
    toks=L[0].split()
    if toks[0]!="scan": continue
    flags=[];i=1
    while i<len(toks):
        if toks[i] in("--fi","--c"): i+=2
        else: flags.append(toks[i]); i+=1
    if " ".join(flags)!="--prec dd --mode conserve": continue
    for l in L[1:]:
        r=json.loads(l); recs[(r["fi"],r["c"][0])]=r
print(len(recs),"records")
fl=[r for r in recs.values() if r["class"]=="FLOOR"]
def p(r,k): 
    s=r["floor"][k]; return 10.0**(-2*(k+1))*(s[1][0])
rise=[]
for r in fl:
    ratio=p(r,2)/p(r,1); r["ratio"]=ratio
    if ratio>1.10: rise.append(r)
print(len(fl),"floor",len(rise),"rising")
sm=[r for r in recs.values() if r["class"]=="SINGULAR" and r["kind"]=="F->0" and r["xstar"]<1e-4]
print(len(sm),"F->0 eta*<1e-4")
for r in rise: print("RISE",r["fi"],r["c"][0],round(r["ratio"],4),r["l"])
for r in sm: print("SMALL",r["fi"],r["c"][0],r["xstar"],r["bar"])
