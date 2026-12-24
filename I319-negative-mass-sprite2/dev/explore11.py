import numpy as np
from scipy.optimize import least_squares
exec(open("explore10.py").read().split("names=[n for")[0])
names=[n for n in M if n!="B0"]
target={n:max(r["rms"] for r in M[n]) for n in names}
variants={"kin only":lambda c,r:c[0]*r["kin"],
 "kin ⊕ S":lambda c,r:np.hypot(c[0]*r["kin"],c[1]*r["S"]),
 "kin ⊕ S g1":lambda c,r:np.hypot(c[0]*r["kin"],c[1]*r["S"]*r["g1"]),
 "kin ⊕ S g1^2":lambda c,r:np.hypot(c[0]*r["kin"],c[1]*r["S"]*r["g1"]**2),
 "kin ⊕ S/g1":lambda c,r:np.hypot(c[0]*r["kin"],c[1]*r["S"]/np.maximum(r["g1"],1e-9)),
 "kin + S (linear)":lambda c,r:c[0]*r["kin"]+c[1]*r["S"],
 "S only":lambda c,r:c[0]*r["S"],
 "S g1":lambda c,r:c[0]*r["S"]*r["g1"]}
for lab,fn in variants.items():
    def pred(c,n): return max(fn(c,r) for r in M[n])
    def fit(excl=()):
        use=[n for n in names if n not in excl]
        f=lambda c:[np.log(pred(np.abs(c),n))-np.log(target[n]) for n in use]
        best=None
        for c0 in ([1,0.01],[1,0.1],[1,1],[1,10],[0.5,0.003]):
            o=least_squares(f,c0)
            if best is None or o.cost<best.cost: best=o
        return np.abs(best.x)
    c=fit(); rat={n:target[n]/pred(c,n) for n in names}
    w=0
    for n in names:
        c2=fit((n,)); r_=target[n]/pred(c2,n)
        if abs(np.log(r_))>w: w=abs(np.log(r_)); wn=n
    b0=max(fn(c,r) for r in M["B0"]) if True else 0
    print(f"{lab:18s} coef {np.array2string(c,precision=4)} in-sample [{min(rat.values()):.2f},{max(rat.values()):.2f}] spread {max(rat.values())/min(rat.values()):.2f} X1 {rat['X1']:.2f} LOO worst {np.exp(w):.2f} ({wn}); B0 pred {pred(c,'B0'):.1e} vs 3.6e-9")
