import numpy as np
from load22 import *
import throat_locus as tl
rows = members()
for nm,e,mem,sp in rows:
    if nm not in ("X1","X2","W1","N1","C1","B0.05","X3","e12"): continue
    td=mem["t_dep"]
    for x in e["m"]["rows"]:
        if abs(x["t"]-td)<=0.5:
            rr=np.array(x["rr_m"]); Mp=np.array(x["Mp_m"]); Mm=np.array(x["Mm_m"])
            a,bm=tl.member_M(2,x["r_th"],x["s_m"],rr)
            res=(Mp-Mm)-(a-bm)
            print(nm,f"t{x['t']:.2f} rms{x['rms_m']:.2e}","r/rth",np.round(rr/x["r_th"],2),"dM",np.array2string(Mp-Mm,precision=2),"res",np.array2string(res,precision=2), "Mp",np.array2string(Mp,precision=4),"Mm",np.array2string(Mm,precision=4))
