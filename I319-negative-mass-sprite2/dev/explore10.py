import numpy as np
from scipy.optimize import least_squares
from load22 import *
import throat_locus as tl
rows = members()
M={}
for nm,e,mem,sp in rows:
    td=mem["t_dep"]; R=[]
    for x in e["m"]["rows"]:
        if abs(x["t"]-td)<=0.5:
            rr=np.array(x["rr_m"]); Mp=np.array(x["Mp_m"]); Mm=np.array(x["Mm_m"])
            a,bm=tl.member_M(2,x["r_th"],x["s_m"],rr)
            sres=(Mp+Mm)-(a+bm)
            R.append(dict(rms=x["rms_m"],kin=abs(m.speed_at(e["loc"],x["t"]))*abs(x["g1_m"]),S=np.sqrt(np.mean(sres**2)),Sd=np.sqrt(np.mean((sres-sres.mean())**2)),g1=abs(x["g1_m"]),
                          Sg=np.sqrt(np.mean(sres**2))/max(abs(x["g1_m"]),1e-9)))
    M[nm]=R
names=[n for n in M if n!="B0"]
target={n:max(r["rms"] for r in M[n]) for n in names}
def pred(c,n,S):
    return max(np.sqrt((c[0]*r["kin"])**2+(c[1]*r[S])**2) for r in M[n])
for S in ("S","Sd"):
    def fit(excl=()):
        use=[n for n in names if n not in excl]
        f=lambda c:[np.log(pred(c,n,S))-np.log(target[n]) for n in use]
        best=None
        for c0 in ([1,0.01],[1,0.03],[1,0.003],[0.5,0.1]):
            o=least_squares(f,c0)
            if best is None or o.cost<best.cost: best=o
        return best.x
    c=fit(); rat={n:target[n]/pred(c,n,S) for n in names}
    print(S,"coef",c,"in-sample range",min(rat.values()),max(rat.values()))
    w=0;
    for n in names:
        c2=fit((n,)); r_=target[n]/pred(c2,n,S); 
        if abs(np.log(r_))>w: w=abs(np.log(r_)); wn=n
    print("  LOO worst",np.exp(w),wn," X1 ratio",rat["X1"], {n:round(v,2) for n,v in rat.items()})
