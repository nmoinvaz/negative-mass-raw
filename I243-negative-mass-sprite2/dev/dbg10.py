import sys,time; sys.path.insert(0,'/home/sprite/w243/notes/black_universe')
import numpy as np, math
import polar_mads as M
for ell,c in ((2,1e-4),(1,1e-4),(2,10.0),(1,10.0),(2,0.03)):
    for W in (0.02,0.7,5.0,24.0):
        o=[]
        for res in ("R1","R2"):
            t=time.time(); d=M.D_real(W,c,ell,M.RES[res]); o.append((d,time.time()-t))
        print(ell,c,W,"R1 %.9e %.1fs | R2 %.9e %.1fs | rel %.1e"%(o[0][0],o[0][1],o[1][0],o[1][1],abs(o[0][0]-o[1][0])/max(abs(o[0][0]),abs(o[1][0]))),flush=True)
