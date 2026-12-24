import sys,time; sys.path.insert(0,'/home/sprite/w243/notes/black_universe')
import numpy as np, math
import polar_mads as M
for ell in (2,1):
  for c in (0.5,1e-3,10.0):
    for W in (0.05,1.0,6.0,24.0):
        out=[]
        for res in ("R1","R2"):
            t=time.time(); d=M.D_real(W,c,ell,M.RES[res]); out.append((d,time.time()-t))
        print(ell,c,W,"R1 %.10e (%.1fs) R2 %.10e (%.1fs) rel %.1e"%(out[0][0],out[0][1],out[1][0],out[1][1],abs(out[0][0]-out[1][0])/max(abs(out[0][0]),abs(out[1][0]))),flush=True)
