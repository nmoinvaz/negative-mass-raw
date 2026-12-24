import sys, time, os
sys.path.insert(0, os.path.expanduser("~/w236/notes/black_universe"))
sys.argv=[sys.argv[0]]
import numpy as np, bounce as b
spec=b.member_spec("S_m0.2")
for res in ("R1","R2"):
    bg=b.Bg(spec["fam"],spec["m"],spec["q"],res,spec["at_throat"])
    for W in [0.02+2j,0.02+0.0j,0.004+0.3j,0.004+2j,2+2j,2-2j,1+0.5j,1-0.5j]:
        t=time.time(); D=b.mismatch_c(bg,complex(W)); print(res,W,D,round(time.time()-t,2),"s",flush=True)
for mid in ("B3_q0.06","B2_q0.1","S_m0.6","B1_q0.5"):
    s=b.member_spec(mid); bg=b.Bg(s["fam"],s["m"],s["q"],"R2",s["at_throat"]); 
    print(mid,"xh",bg.xh,"A1",bg.A1,"A(1e3),A(1e4)",bg.A(np.array([1e3,1e4,-1e3])), "A(-1e4)",bg.A(np.array([-1e4])))
