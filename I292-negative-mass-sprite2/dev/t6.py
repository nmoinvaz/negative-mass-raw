import sys,time; sys.path.insert(0,'/home/sprite/w292/notes/wormhole_evolution')
import ellis_qnm2 as E, mpmath as mp, sympy as sp
cases=[(3,0,mp.mpc('-4.2347','0.3743')),(2,0,mp.mpc('-2.6187','0.1527'))]
for n,s,z in cases:
    ser=E.ellis_series(n,'x')
    mp.mp.dps=20
    r1,it=E.secant(lambda W:ser.residual(W,1000,s),z,z+mp.mpc('1e-3','1e-3'),tol=1e-14)
    print(n,'N=1000 dps20',mp.nstr(r1,12),it,flush=True)
    for N,dps in ((4000,20),(4000,40),(16000,20),(16000,40)):
        mp.mp.dps=dps; t0=time.time()
        r,it=E.secant(lambda W:ser.residual(W,N,s),r1,r1+mp.mpc('1e-5','1e-5'),tol=1e-16)
        print(n,N,dps,mp.nstr(r,14),it,'%.1fs'%(time.time()-t0),flush=True)
