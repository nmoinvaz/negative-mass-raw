import numpy as np, itertools, pickle
from scipy.optimize import least_squares
from load22 import *
rows = members()
D=[]
for nm,e,mem,sp in rows:
    td=mem["t_dep"]; w=[x for x in e["m"]["rows"] if abs(x["t"]-td)<=0.5]
    ra=max(x["rms_m"] for x in w)
    dt=0.25
    r2=(m.speed_at(e["loc"],td+dt)-m.speed_at(e["loc"],td-dt))/(2*dt)
    # nearest row
    xr=min(e["m"]["rows"],key=lambda x:abs(x["t"]-td))
    D.append(dict(nm=nm,rms=ra,rd=sp,rd2=r2,g1=mem["g1"],dr=mem["r_th"]-1,td=td,v=xr["v"],f=xr["f"],l=xr["l"],
                  rdw=[m.speed_at(e["loc"],x["t"]) for x in w], g1w=[x["g1_m"] for x in w]))
pickle.dump(D,open("D22.pkl","wb"))
idx=[i for i,d in enumerate(D) if d["nm"]!="B0"]
F=lambda k: np.array([D[i][k] for i in idx])
rd,rd2,g1,dr,rms,td,v,f,l=[F(k) for k in ("rd","rd2","g1","dr","rms","td","v","f","l")]
names=np.array([D[i]["nm"] for i in idx])
terms={"rd":rd*g1,"one":g1,"dr":dr*g1,"rd2":rd2*g1,"g1sq":g1**2,"rdabs":np.abs(rd)*g1,"g1":g1*0+g1}
def fitm(keys,mask,p0=None):
    X=np.array([terms[k] for k in keys]).T
    best=None
    for s in range(12):
        c0=np.random.RandomState(s).randn(len(keys))*0.5; c0[0]=1.0
        fun=lambda c: np.log(np.abs(X[mask]@c)+1e-30)-np.log(rms[mask])
        o=least_squares(fun,c0)
        if best is None or o.cost<best.cost: best=o
    return best.x,X
for keys in (["rd"],["rd","one"],["rd","dr"],["rd","rd2"],["rd","g1sq"],["rd","one","dr"],["rd","rd2","dr"],["rd","rd2","one"]):
    allm=np.ones(len(rms),bool)
    for excl in (None,"X1"):
        mask=allm.copy()
        if excl: mask&=names!=excl
        c,X=fitm(keys,mask)
        pr=np.abs(X@c); ratio=rms/pr
        worst=0;wn=None
        for nm in names:
            if excl and nm==excl: continue
            mk=mask&(names!=nm); c2,_=fitm(keys,mk)
            rr=(rms/np.abs(X@c2))[names==nm][0]
            if abs(np.log(rr))>worst: worst,wn=abs(np.log(rr)),nm
        print(f"{str(keys):26s} fit w/o {str(excl):4s} coef {np.array2string(c,precision=4)} in-sample ratio [{ratio[mask].min():.2f},{ratio[mask].max():.2f}] X1 ratio {ratio[names=='X1'][0]:.2f}  LOO worst {np.exp(worst):.2f} ({wn})")
