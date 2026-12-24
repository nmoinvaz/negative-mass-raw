import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
em.BC_F='dirichlet'
Rb=float(sys.argv[1]); m=int(sys.argv[2])
g=em.Geom(0.5,Rb,m,kind='ads'); h=g.h
print('h',h,'lb',g.lb,'lstar',g.lstar,'fb',g.fb)
J=int(1.9*math.sqrt(2)/(2*h)); N=J+int(0.5*math.sqrt(2)/h)+4
ray=g.ray(N)
print('ray r min',ray[0].min(),'f range',ray[1].min(),ray[1].max(), 'l max',g.lnode(N))
par=ev.params(g.mem)
for j,old,new,ib in em.sweep(g,par,ray,N):
    if not np.all(np.isfinite(new[:,ib:])): print('nan at row',j+1,'t=',(j+1)*h*math.sqrt(2)); break
    if j>J: break
