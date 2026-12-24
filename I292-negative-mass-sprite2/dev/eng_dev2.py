import sys, time, mpmath as mp, sympy as sp
from eng_dev import *
def secant(f,w0,w1,tol=1e-16,maxit=60):
    f0=f(w0); f1=f(w1)
    for it in range(maxit):
        w2=w1-f1*(w1-w0)/(f1-f0)
        w0,f0=w1,f1; w1=w2; f1=f(w1)
        if abs(w1-w0)<tol*max(1,abs(w1)): return w1,it
    return w1,-1
if __name__!="__main__": raise SystemExit
# indicial: coefficient at k = m+1 with m=-1
mp.mp.dps=30
for s in (0,1.5,1,0.5):
    tot=0
    for (i,j),cl in tab.items():
        if j-i==-1:
            ff=1
            for q in range(i): ff*=(0+s-q)
            tot+=cl[0]*ff
    print('indicial s=',s,tot)
for s,W0 in ((0,{3:'1.727703',2:'1.181970'}[n]),):
    for N in (200,400,800):
        f=lambda W:F(tab,W,s,N,dps=40)[0]
        t0=time.time(); r,it=secant(f,mp.mpf(W0),mp.mpf(W0)+mp.mpf('1e-4')); print(n,s,N,mp.nstr(r,15),it,time.time()-t0)
