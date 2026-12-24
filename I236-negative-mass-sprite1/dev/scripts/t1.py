import sys, time, os
sys.path.insert(0, os.path.expanduser("~/w236/notes/black_universe"))
sys.argv=[sys.argv[0]]
import numpy as np, bounce as b
for mid, W in [("S_m0.2", 0.5069929+0.3680959j), ("S_m0.2", 0.3+0.2j), ("S_m0.2", 0.05+0.02j),("S_m0.2", 0.01+0.0j),("B1_q0.77",0.1212596+0.0915307j),("B3_q0.06",0.0063+0.0j),("B3_q0.06",0.3+0.3j)]:
    spec=b.member_spec(mid)
    for res in ("R1",):
        bg=b.Bg(spec["fam"],spec["m"],spec["q"],res,spec["at_throat"])
        t=time.time(); D=b.mismatch_c(bg,complex(W)); print(mid,res,W,D,round(time.time()-t,2),"s",flush=True)
