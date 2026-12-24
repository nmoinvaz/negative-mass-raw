import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
for m in (256,512,1024):
    g=em.Geom(0.5,-6,m); h=g.h; par=ev.params(g.mem); N=int(1.0/h)+20
    ray=g.ray(N); U=g.member_nodes(g.lnode(np.arange(N+1)))
    for j,old,new,ib in em.sweep(g,par,ray,N):
        if j+1==1:
            i=np.arange(ib,N+1); e=new[:,ib:]-U[:,i-(j+1)]
            k=np.argmax(np.abs(e[0]));l=g.lnode(i[k]-1)
            print(m,'h=%.4f'%h,'row1 max r err %.2e at i=%d l=%.3f'%(e[0,k],i[k],l),'rho=',ev.tortoise_rho(g.mem,1.0,np.array([l]))[0], ' f err max %.2e'%np.abs(e[1]).max())
            break
