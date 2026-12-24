import numpy as np, itertools
from scipy.optimize import least_squares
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
            R.append((nm,t,rd,rd2,x["g1_m"],x["r_th"]-1,x["rms_m"]))
names=np.array([r[0] for r in R]); A=np.array([r[1:] for r in R]); t,rd,rd2,g1,dr,rms=A.T
feat={"rd":rd*g1,"rd2":rd2*g1,"dr":dr*g1,"g2":g1**2,"g3":g1**3,"rdabs":np.abs(rd)*g1,"one":g1}
def model(keys,signed):
    X=np.array([feat[k] for k in keys]).T
    def pred(c): 
        return np.abs(X@c) if signed else np.sqrt((X**2)@(c**2))
    return pred,X.shape[1]
def run(keys,signed,mask=None):
    mask=np.ones(len(rms),bool) if mask is None else mask
    pred,k=model(keys,signed)
    best=None
    for s in range(8):
        c0=np.random.RandomState(s).randn(k)*0.5+ (0.5 if s==0 else 0)
        f=lambda c: np.log(pred(c)[mask]+1e-30)-np.log(rms[mask])
        o=least_squares(f,c0)
        if best is None or o.cost<best.cost: best=o
    return best.x,pred
for keys in (["rd"],["rd","dr"],["rd","rd2"],["rd","g2"],["rd","g3"],["rd","dr","rd2"],["rd","one"]):
  for signed in (True,False):
    c,pred=run(keys,signed)
    ratio=rms/pred(c)
    # LOO by member
    worst=0
    for nm in set(names):
        c2,_=run(keys,signed,names!=nm)
        rr=(rms/pred(c2))[names==nm]
        worst=max(worst,np.max(np.abs(np.log(rr))))
    print(f"{str(keys):22s} signed={signed!s:5s} coef {np.array2string(c,precision=3)}  in-sample ratio [{ratio.min():.2f},{ratio.max():.2f}] rmslog {np.sqrt(np.mean(np.log(ratio)**2)):.3f}  LOO worst factor {np.exp(worst):.2f}")
