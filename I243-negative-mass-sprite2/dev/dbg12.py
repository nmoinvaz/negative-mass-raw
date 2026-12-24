import sys,time; sys.path.insert(0,'/home/sprite/w243/notes/black_universe')
import numpy as np, math
import polar_mads as M
for c,W in ((1e-4,24.0),(1e-4,0.01),(0.5,1.0),(10.0,24.0)):
    n=M.left_nodes(M.ads_r0(c,W,1.0),c,W); print(c,W,len(n),n[:3],n[-3:])
for ell,c,W,res in ((2,1e-4,24.0,"R1"),(2,1e-4,24.0,"R2"),(1,1e-4,24.0,"R2"),(2,0.5,1.0,"R1"),(2,10.0,24.0,"R2"),(1,10.0,24.0,"R2"),(2,1e-4,5.0,"R1")):
    t=time.time(); d=M.D_real(W,c,ell,M.RES[res]); print(ell,c,W,res,"%.9e %.1fs"%(d,time.time()-t),flush=True)
