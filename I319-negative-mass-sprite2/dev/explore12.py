import numpy as np
from scipy.optimize import least_squares
from load22 import *
rows = members()
# member -> list of window rows with features
M={}
for nm,e,mem,sp in rows:
    td=mem["t_dep"]; allr=e["m"]["rows"]; ts=np.array([x["t"] for x in allr]); g=np.array([x["g1_m"] for x in allr]); rth=np.array([x["r_th"] for x in allr])
    R=[]
    for k,x in enumerate(allr):
        if abs(x["t"]-td)<=0.5 and 0<k<len(allr)-1:
            gd=(g[k+1]-g[k-1])/(ts[k+1]-ts[k-1]); 
            rd=m.speed_at(e["loc"],x["t"]); dt=0.25
            rd2=(m.speed_at(e["loc"],x["t"]+dt)-m.speed_at(e["loc"],x["t"]-dt))/(2*dt)
            R.append(dict(rms=x["rms_m"],rd=rd,gd=gd,rd2=rd2,g1=x["g1_m"],dr=x["r_th"]-1,t=x["t"],
                          rthd=(rth[k+1]-rth[k-1])/(ts[k+1]-ts[k-1])))
    M[nm]=R
names=[n for n in M if n!="B0"]
target={n:max(r["rms"] for r in M[n]) for n in names}
print({n:(len(M[n])) for n in names})
for n in ("B0.1","C2","W3","X1","W2"):
    print(n,[(round(r["t"],1),f"rd{r['rd']:+.1e}",f"gd{r['gd']:+.1e}",f"rthd{r['rthd']:+.1e}",f"rms{r['rms']:.1e}") for r in M[n]])
def run(label,fn,k):
    def pred(c,n): return max(abs(fn(c,r)) for r in M[n])
    def fit(excl=()):
        use=[n for n in names if n not in excl]
        f=lambda c:[np.log(pred(c,n)+1e-30)-np.log(target[n]) for n in use]
        best=None
        for s in range(30):
            c0=np.random.RandomState(s).randn(k); c0[0]=1.0
            try: o=least_squares(f,c0)
            except Exception: continue
            if best is None or o.cost<best.cost: best=o
        return best.x
    c=fit(); rat={n:target[n]/pred(c,n) for n in names}
    w=0
    for n in names:
        c2=fit((n,)); r_=target[n]/pred(c2,n)
        if abs(np.log(r_))>w: w=abs(np.log(r_)); wn=n
    print(f"{label:22s} coef {np.array2string(c,precision=4)} in-sample [{min(rat.values()):.2f},{max(rat.values()):.2f}] spread {max(rat.values())/min(rat.values()):.2f} LOO worst {np.exp(w):.2f} ({wn}) X1 {rat['X1']:.2f}")
run("g rd",lambda c,r:c[0]*r["g1"]*r["rd"],1)
run("g rd + c gd",lambda c,r:c[0]*r["g1"]*r["rd"]+c[1]*r["gd"],2)
run("g rd + c rd2",lambda c,r:c[0]*r["g1"]*r["rd"]+c[1]*r["g1"]*r["rd2"],2)
run("g rd + c0 g",lambda c,r:c[0]*r["g1"]*r["rd"]+c[1]*r["g1"],2)
run("g rd + c g^2",lambda c,r:c[0]*r["g1"]*r["rd"]+c[1]*r["g1"]**2,2)
run("g rd + c g dr",lambda c,r:c[0]*r["g1"]*r["rd"]+c[1]*r["g1"]*r["dr"],2)
run("g (rd - c0) ",lambda c,r:c[0]*r["g1"]*(r["rd"]-c[1]*1e-4),2)
run("g rd + gd + rd2",lambda c,r:c[0]*r["g1"]*r["rd"]+c[1]*r["gd"]+c[2]*r["g1"]*r["rd2"],3)
