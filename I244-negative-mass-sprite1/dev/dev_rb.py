import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
em.BC_F='conformal'; em.THETA=0.1
g=em.Geom(0.5,-6,1024); h=g.h; par=ev.params(g.mem); J=int(7.0/(math.sqrt(2)*h)); N=J+1024+6
mx=0; mxf=0
for j,old,new,ib in em.sweep(g,par,g.ray(N),N):
    mx=max(mx,abs(new[0,ib]/g.Rb-1)); mxf=max(mxf,abs(new[1,ib]-g.fb))
    if j+1>=J: break
print('relaxed conformal (theta=0.1), c=0.5, rho_b=-6, m=1024, t<=7: max |r_N/R_b - 1| = %.2e, max |f_N - f_b| = %.2e'%(mx,mxf))
