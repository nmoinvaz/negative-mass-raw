import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
m=512; g=em.Geom(0.5,-6,m); h=g.h; par=ev.params(g.mem); N=300
ray=g.ray(N); U=g.member_nodes(g.lnode(np.arange(N+1)))
for j,old,new,ib in em.sweep(g,par,ray,N):
    if j+1 in (1,5,20,60):
        i=np.arange(ib,N+1); e=new[:,ib:]-U[:,i-(j+1)]
        k=np.argmax(np.abs(e[0])); k2=np.argmax(np.abs(e[1]))
        print('row',j+1,'max r err %.2e at i=%d (ib=%d, N=%d)'%(e[0,k],i[k],ib,N),' max f err %.2e at i=%d'%(e[1,k2],i[k2]), ' err r at ib+1..ib+4:',e[0,1:5])
