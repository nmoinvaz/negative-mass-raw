import sys,time; sys.path.insert(0,'/home/sprite/w292/notes/wormhole_evolution')
import ellis_qnm2 as E, mpmath as mp, sympy as sp
mp.mp.dps=20
cases=[(3,0,mp.mpc('-4.2347','0.3743')),(2,0,mp.mpc('-2.6187','0.1527')),(2,0,mp.mpc('-5.6668','0.2475')),(2,1.5,mp.mpc('-4.1310','0.2149')),(3,0,mp.mpc('1.7277','0')),(2,0,mp.mpc('1.1820','0'))]
for n,s,z in cases:
    ser=E.ellis_series(n,'x')
    for off in (mp.mpc('0.1','0.1'),mp.mpc('0.2','-0.05'),mp.mpc('-0.15','0.08')):
        w=z
        t0=time.time()
        N=800
        r,it=E.secant(lambda W:ser.residual(W,N,s),z+off,z+off*mp.mpf('0.9'),tol=1e-12)
        print(n,s,mp.nstr(z,6),'off',mp.nstr(off,3),'-> N=800',mp.nstr(r,10),it,'%.1fs'%(time.time()-t0),flush=True)
