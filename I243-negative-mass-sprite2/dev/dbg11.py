import sys,time; sys.path.insert(0,'/home/sprite/w243/notes/black_universe')
import numpy as np, math
import polar_mads as M
for ell,c,W in ((2,1e-4,8.0),(2,1e-4,12.0),(2,1e-3,12.0),(2,1e-3,24.0),(2,0.03,24.0),(2,0.1,24.0)):
    t=time.time(); d=M.D_real(W,c,ell,M.RES["R1"]); print(ell,c,W,"R1 %.9e %.1fs"%(d,time.time()-t),flush=True)
