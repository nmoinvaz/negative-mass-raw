import sys, math, time
import numpy as np
from d2 import *
n=int(sys.argv[1]);h=float(sys.argv[2]);X=float(sys.argv[3]);bR=float(sys.argv[4]);bL=float(sys.argv[5]); tag=sys.argv[6]
d=data(n,h,X,bR,bL); t0=time.time()
L=tl.sweep(d,rect=True,stop=False); tl.locus_series(L)
print("sweep",time.time()-t0)
tau,r,H,rho,v,phi,ix=read(L)
np.savez(f"{tag}.npz",tau=tau,r=r,H=H,rho=rho,v=v,phi=phi,t=L["t"][ix],l=L["l"][ix],f=L["f"][ix],ix=ix)
kl=ts.local_exponent(tau,H)
print("n slices",len(r), "dt", np.median(np.diff(L["t"][ix])))
for lo,hi in ((5,10),(10,20),(20,35),(35,50),(50,70),(70,100),(100,150)):
    m=(r>=lo)&(r<hi)
    if m.sum()>5: print(f"r {lo}-{hi}: kloc mean {kl[m].mean():.5f} std {kl[m].std():.2e}  v mean {v[m].mean():.5f} std {v[m].std():.1e}")
