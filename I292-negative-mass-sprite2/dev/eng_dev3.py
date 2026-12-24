import sys, time, mpmath as mp, sympy as sp
from eng_dev import *
def secant(f,w0,w1,tol=1e-16,maxit=80):
    f0=f(w0); f1=f(w1)
    for it in range(maxit):
        w2=w1-f1*(w1-w0)/(f1-f0)
        w0,f0=w1,f1; w1=w2; f1=f(w1)
        if abs(w1-w0)<tol*max(1,abs(w1)): return w1,it
    return w1,-1
n=int(sys.argv[1]); s=float(sys.argv[2]); W0=mp.mpmathify(complex(sys.argv[3])); Ns=[int(v) for v in sys.argv[4:]]
Pu=build(n); Q,tab=coeffs(Pu)
for N in Ns:
    f=lambda W:F(tab,W,s,N,dps=60)[0]
    t0=time.time(); r,it=secant(f,W0,W0+mp.mpc('1e-3','1e-3')); print(n,s,N,mp.nstr(r,12),it,'%.1fs'%(time.time()-t0),flush=True)
