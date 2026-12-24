import numpy as np
from load22 import *
import throat_locus as tl
rows = members()
print("member rms_dM(window max)  sumres(same row) ; ratio_dM/(c rd g1)")
for nm,e,mem,sp in rows:
    td=mem["t_dep"]; out=[]
    for x in e["m"]["rows"]:
        if abs(x["t"]-td)<=0.5:
            rr=np.array(x["rr_m"]); Mp=np.array(x["Mp_m"]); Mm=np.array(x["Mm_m"])
            a,bm=tl.member_M(2,x["r_th"],x["s_m"],rr)
            sres=(Mp+Mm)-(a+bm)
            rs=np.sqrt(np.mean(sres**2))
            rs2=np.sqrt(np.mean((sres-sres.mean())**2))
            out.append((x["t"],x["rms_m"],rs,rs2,abs(m.speed_at(e["loc"],x["t"]))*abs(x["g1_m"])))
    print(f"{nm:6s} "+" | ".join(f"t{t:.1f} dM {a:.1e} sum {b:.1e} sum-demeaned {c:.1e} rd*g1 {d:.1e}" for t,a,b,c,d in out))
