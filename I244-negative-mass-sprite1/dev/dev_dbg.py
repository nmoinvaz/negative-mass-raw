import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
g=em.Geom(0.5,-6,255); h=g.h; par=ev.params(g.mem)
J=330
Sp,Sm=g.rays(J+2)
U=g.member_nodes(np.arange(-g.m,J+3)*h/math.sqrt(2))
print('U[:,0]',U[:,0],'Rb',g.Rb,'Sm end',Sm[:,-1])
for j,old,new,ib in em.sweep(g,par,Sp,Sm,J+2):
    if j in (253,254,255,256,257,260,300):
        print(j,ib,new[:,ib]-U[:,0], new[:,ib+1]-U[:,1], new[:,ib+5]-U[:,5])
