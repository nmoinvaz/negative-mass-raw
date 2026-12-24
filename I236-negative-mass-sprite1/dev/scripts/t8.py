import sys, time, os
sys.path.insert(0, os.path.expanduser("~/w236/notes/black_universe")); sys.argv=[sys.argv[0]]
import bounce_complex as C, numpy as np
C.install_normc()
for mid,roots in [("B1_q0.74",[0.0502899,0.224485]),("B1_q0.76",[0.102543,0.152211]),("B1_q0.77",[0.0395523,0.1212596+0.0915307j])]:
    D,bg=C.member_D(mid,"R1")
    t=time.time()
    print(mid,"xh",bg.xh,[ (r, abs(D(r)), abs(D(r*1.05)), abs(D(r*0.95))) for r in roots], round(time.time()-t,1),flush=True)
