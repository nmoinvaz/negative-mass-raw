import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
m=int(sys.argv[1]); g=em.Geom(0.5,float(sys.argv[2]),m); h=g.h; par=ev.params(g.mem); N=int(sys.argv[3])
ray=g.ray(N); U=g.member_nodes(g.lnode(np.arange(N+1)))
print('h',h)
try:
  for j,old,new,ib in em.sweep(g,par,ray,N):
    if j<12 or j%10==0:
        e=new[:,ib:]-U[:,np.arange(ib,N+1)-(j+1)]
        print(j+1,'bnd f err %+.3e phi err %+.3e'%(e[1,0],e[2,0]),' next f err %+.3e'%e[1,1],' max r err %.2e f %.2e'%(np.abs(e[0]).max(),np.abs(e[1]).max()))
except Exception as ex: print('EXC',ex,'row',j+1)
