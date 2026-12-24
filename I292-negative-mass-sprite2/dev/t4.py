import sys,time; sys.path.insert(0,'/home/sprite/w292/notes/wormhole_evolution')
import ellis_qnm2 as E, mpmath as mp, sympy as sp
t0=time.time()
for n in (2,3):
    x,A,B,C=E.x_operator(n); print(n,sp.factor(A),'|',sp.factor(B),'|',sp.factor(C),'%.1fs'%(time.time()-t0))
    E.check  # noqa
    ser=E.ellis_series(n,'even')
    print(' ds',ser.ds,'indicial s=0,1.5,1:',ser.indicial(0),ser.indicial(mp.mpf(1.5)),ser.indicial(1))
