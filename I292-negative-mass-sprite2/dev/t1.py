import sys,time; sys.path.insert(0,'/home/sprite/w292/notes/wormhole_evolution')
import ellis_qnm2 as E, mpmath as mp, sympy as sp
mp.mp.dps=40
# PT
for par,k in (('even',0),('odd',1),('even',2)):
    ser=E.pt_series(par,sp.Rational(5,2))
    ex=mp.mpc(-(k+0.5),1.5)
    for N,dps in ((60,30),(120,50)):
        mp.mp.dps=dps
        f=lambda Wv: ser.residual(Wv,N)
        t0=time.time(); r,it=E.secant(f,ex+mp.mpc('0.05','0.03'),ex+mp.mpc('0.04','0.02'))
        print('PT',k,par,N,dps,mp.nstr(abs(r-ex),3),it,'%.2fs'%(time.time()-t0))
