import sys, time
from ref_time import run0
for A in [0.05,0.1,0.15,0.2,0.25,0.3,0.35,0.4]:
    t0=time.time(); o,r=run0(A, dx=4e-4, Lg=0.05); print(A, 'status',o[0],'t',round(o[1],3),'peak',round(o[2],4),'wall',round(time.time()-t0,1), flush=True)
