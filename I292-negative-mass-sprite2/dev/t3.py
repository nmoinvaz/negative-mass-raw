import sys,time; sys.path.insert(0,'/home/sprite/w292/notes/wormhole_evolution')
import ellis_qnm2 as E, mpmath as mp, sympy as sp
nu=sp.Rational(17,10); av=sp.Rational(3,40)
W0,kap=E.tail_params(nu,av)
ser=E.tail_series(nu,av,kap)
for N,dps in ((16000,30),(32000,30),(32000,60),(4000,15),(4000,20),(4000,30)):
    mp.mp.dps=dps
    f=lambda Wv: ser.residual(Wv,N)
    t0=time.time(); r,it=E.secant(f,W0+mp.mpc('0.05','0.03'),W0+mp.mpc('0.04','0.02'),tol=1e-14)
    print('TAIL',N,dps,mp.nstr(abs(r-W0),3),it,'%.2fs'%(time.time()-t0),flush=True)
