import sys; sys.path.insert(0,'/home/sprite/w243/notes/black_universe')
import numpy as np, math
import polar_mads as M
for xr,rm in ((60.,10.),(90.,10.),(40.,10.)):
    M.SPEC_XR=xr; M.SPEC_RHO_M=rm
    for N in (70,100):
        ev=M.spectral_eigs(1,0.1,N)
        g=[e for e in M.classify(ev,8.0) if abs(e)>=0.01 and abs(e.imag)<1e-6*abs(e) and e.real>0]
        print('X_R',xr,'N',N,'real W',["%.4f"%math.sqrt(e.real) for e in sorted(g,key=lambda z:z.real)][:6],flush=True)
