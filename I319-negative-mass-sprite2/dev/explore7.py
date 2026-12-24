import numpy as np, pickle
from load22 import *
rows = members()
def tsr(e,L,kind):
    pass
res={}
Ls=[0,0.25,0.5,1,1.5,2,3,4]
tab={}
for nm,e,mem,sp in rows:
    td=mem["t_dep"]
    w=[x for x in e["m"]["rows"] if abs(x["t"]-td)<=0.5]
    ra=max(x["rms_m"] for x in w)
    out={}
    for L in Ls:
        if L==0: ts=np.array([td])
        else: ts=np.linspace(td-L,td,max(3,int(L*8)+1))
        rd=np.array([m.speed_at(e["loc"],t) for t in ts])
        out[("signed",L)]=abs(np.mean(rd))*abs(mem["g1"]); out[("abs",L)]=np.mean(np.abs(rd))*abs(mem["g1"]); out[("max",L)]=np.max(np.abs(rd))*abs(mem["g1"])
    tab[nm]=(ra,out)
pickle.dump(tab,open("tab7.pkl","wb"))
names=[n for n in tab if n!="B0"]
for kind in ("signed","abs","max"):
    for L in Ls:
        ratio=np.array([tab[n][0]/tab[n][1][(kind,L)] for n in names])
        lr=np.log(ratio); c=np.exp(0.5*(lr.max()+lr.min()))
        print(f"{kind:6s} L={L:<5} ratio range [{ratio.min():.2f},{ratio.max():.2f}] spread {ratio.max()/ratio.min():.2f}; worst factor with best c ({c:.3f}) {np.exp(0.5*(lr.max()-lr.min())):.2f}; X1 ratio {tab['X1'][0]/tab['X1'][1][(kind,L)]:.2f}; without X1 spread {np.max(np.delete(ratio,names.index('X1')))/np.min(np.delete(ratio,names.index('X1'))):.2f}")
