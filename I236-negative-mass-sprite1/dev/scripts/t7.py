import sys, time, os
sys.path.insert(0, os.path.expanduser("~/w236/notes/black_universe")); sys.argv=[sys.argv[0]]
import bounce_complex as C, numpy as np
C.install_normc()
D,bg=C.member_D("S_m0.2","R1")
n=[0]; t0=time.time()
def F(z):
    n[0]+=1
    if n[0]%25==0: print(n[0], round(time.time()-t0), z, flush=True)
    return D(z)
r=C.ap_count(F, C.rect(*C.REGIONS["C1"]))
print({k:v for k,v in r.items() if k!="ts1"})
