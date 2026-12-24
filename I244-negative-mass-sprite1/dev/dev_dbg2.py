import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
g=em.Geom(0.5,-6,100,rho_c=-3); h=g.h; par=ev.params(g.mem)
J=int(2.0*math.sqrt(2)/(2*h))+2; N=J+2
Sp,Sm=g.rays(N)
U=g.member_nodes(np.arange(-g.m,N+1)*h/math.sqrt(2))
try:
  for j,old,new,ib in em.sweep(g,par,Sp,Sm,N):
    if j+1>g.m and ((j+1-g.m) in (1,2,3,5,10,20,50,100,200,400,600,800)):
        print(j+1-g.m, ib, new[:,ib]-U[:,0], flush=True)
except Exception as e:
    print('EXC',e,'j',j, 'last bnd err', new[:,ib]-U[:,0] if 'new' in dir() else None)
