import numpy as np
from load22 import *
rows = members()
R=[]
for nm,e,mem,sp in rows:
    td=mem["t_dep"]
    for x in e["m"]["rows"]:
        if abs(x["t"]-td)<=1.01 and nm!="B0":
            t=x["t"]
            rd=m.speed_at(e["loc"],t); dt=0.25
            rd2=(m.speed_at(e["loc"],t+dt)-m.speed_at(e["loc"],t-dt))/(2*dt)
            R.append((nm,t,td,rd,rd2,x["g1_m"],x["r_th"]-1,x["rms_m"],x["v"],x["f"],x["l"], x["g1_a"]-x["g1_m"]))
A=np.array([r[1:] for r in R]); names=[r[0] for r in R]
t,td,rd,rd2,g1,dr,rms,v,f,l,dg=A.T
print(len(A))
# model rms^2 = (a rd g1)^2 + (b rd2 g1)^2 + (c g1^2)^2  etc.
def fit(cols,y):
    X=np.array(cols).T; 
    sol,res,rk,sv=np.linalg.lstsq(X,y,rcond=None); return sol
y=rms**2
for label,cols in [("rd g1",[(rd*g1)**2]),("rd g1, c g1^2",[(rd*g1)**2,g1**4]),("rd g1, rd2 g1",[(rd*g1)**2,(rd2*g1)**2]),("rd g1, g1^2 *1",[(rd*g1)**2,g1**2]),
                   ("rd g1, rd2 g1, g1^4",[(rd*g1)**2,(rd2*g1)**2,g1**4]),("rd g1, rd^2",[(rd*g1)**2,rd**4]),("rd g1, rd2",[(rd*g1)**2,rd2**2]),("(rd g1)^2, dr^2 g1^2",[(rd*g1)**2,(dr*g1)**2])]:
    w=1/y   # relative weighting
    X=np.array(cols).T*w[:,None]; sol=np.linalg.lstsq(X,y*w,rcond=None)[0]
    pred=np.sqrt(np.maximum(np.array(cols).T@sol,1e-30))
    ratio=rms/pred
    print(f"{label:28s} coef {np.array2string(sol,precision=3)} ratio min {ratio.min():.2f} max {ratio.max():.2f} rms-log {np.sqrt(np.mean(np.log(ratio)**2)):.3f}")
