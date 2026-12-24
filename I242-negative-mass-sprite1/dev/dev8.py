import sys,time
sys.path.insert(0,'/home/sprite/w242/notes/black_universe')
import numpy as np, polar_complex as C
for c in (-0.3,-10.0,0.0,-1.0):
  for ell in (2,1):
    for res in ('R1','R2'):
        pr=C.Prob(ell,c,res)
        for W in (0.01+0j,0.01+8j,0.01+0.5j,8+8j,0.3+4j,8+0j):
            t=time.time(); d=pr(W); print(c,ell,res,W,'%.3e'%abs(d),round(time.time()-t,2),flush=True)
