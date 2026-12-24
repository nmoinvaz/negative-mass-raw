import sys,time; sys.path.insert(0,'/home/sprite/w243/notes/black_universe')
import numpy as np, math
import polar_mads as M
for ell,c,W,res in ((2,1e-3,24.0,"R1"),(2,1e-3,24.0,"R2"),(2,1e-4,24.0,"R1"),(2,1e-4,10.0,"R2"),(2,1e-4,24.0,"R2"),(1,1e-4,24.0,"R2")):
    t=time.time(); d=M.D_real(W,c,ell,M.RES[res]); print(ell,c,W,res,d,"%.1fs"%(time.time()-t),flush=True)
