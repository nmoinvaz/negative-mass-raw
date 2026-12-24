import sys,time; sys.path.insert(0,'/home/sprite/w292/notes/wormhole_evolution')
import ellis_qnm2 as E, mpmath as mp, sympy as sp
n,s,z=3,0,mp.mpc('-4.2347034190184','0.37426003455505')
ser=E.ellis_series(n,'x')
for dps in (6,10,12,15):
    mp.mp.dps=dps
    r,it=E.secant(lambda W:ser.residual(W,4000,s),z+mp.mpc('1e-5','1e-5'),z+mp.mpc('2e-5','1e-5'),tol=1e-10)
    print(dps,mp.nstr(r,14),it,mp.nstr(abs(r-z),3),flush=True)
