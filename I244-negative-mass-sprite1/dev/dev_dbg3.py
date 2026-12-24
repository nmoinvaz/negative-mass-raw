import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
g=em.Geom(0.5,-6,128); h=g.h; par=ev.params(g.mem); N=400
ray=g.ray(N); U=g.member_nodes(g.lnode(np.arange(N+1)))
print('h',h,'lb',g.lb,'ray0',ray[:,0],'U0',U[:,0])
print('GS corner',em.corner_G(g,ray,h))
try:
  for j,old,new,ib in em.sweep(g,par,ray,N):
    if j<6 or j%20==0:
        print(j+1,'bnd err',new[:,ib]-U[:,0],' next node err',new[:,ib+1]-U[:,1])
except Exception as e: print('EXC',e,'row',j)
