import sys, time, os
sys.path.insert(0, os.path.expanduser("~/w236/notes/black_universe")); sys.argv=[sys.argv[0]]
import bounce_complex as C, numpy as np
C.install_normc()
D,bg=C.member_D("S_m0.2","R1")
for W in [0.03+0.1j,0.03+0.5j,0.03+1.2j,0.2+1.2j,0.5+1.2j,1.0+1.2j,2.0+1.2j,2+0j,0.5+0j]:
    t=time.time(); d=D(W); print(W,round(time.time()-t,2),flush=True)
