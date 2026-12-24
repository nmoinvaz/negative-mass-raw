import sys, os, math, time
sys.dont_write_bytecode=True
sys.path.insert(0, os.path.expanduser('~/w279/notes/black_universe'))
a=sys.argv; sys.argv=a[:1]
import numpy as np
import horizon_sector as hs, linear as lin, full_slice as fs
sys.argv=a
h=float(a[1])
t0=time.time()
su=lin.Setup(-1.0,h,14.2,{})
print("setup",time.time()-t0,su.Np,su.Ns,su.jh, flush=True)
t0=time.time()
r=su.run(xs=(0.0,))
print("run",time.time()-t0, flush=True)
