import sys, time, os
sys.path.insert(0, os.path.expanduser("~/w236/notes/black_universe")); sys.argv=[sys.argv[0]]
import bounce_complex as C, numpy as np
C.install_normc()
D,bg=C.member_D("S_m0.2","R1")
n=[0]; t0=time.time(); pts=[]
def F(z):
    n[0]+=1; pts.append(z)
    return D(z)
import threading
def rep():
    while True:
        time.sleep(20); print("evals",n[0],round(time.time()-t0),"last",pts[-1],flush=True)
threading.Thread(target=rep,daemon=True).start()
r=C.ap_count(F, C.rect(*C.REGIONS["C1"]))
print({k:v for k,v in r.items() if k!="ts1"})
import collections
c=collections.Counter((round(p.real,3)) for p in pts if abs(p.imag)<1.19 and abs(p.imag)>0.0)
print("evals by edge: left",sum(1 for p in pts if p.real==0.03),"right",sum(1 for p in pts if p.real==2.0),"top",sum(1 for p in pts if p.imag==1.2),"bottom",sum(1 for p in pts if p.imag==-1.2))
