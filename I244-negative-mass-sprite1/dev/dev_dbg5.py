import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
m=int(sys.argv[1]); g=em.Geom(0.5,float(sys.argv[2]),m); h=g.h; par=ev.params(g.mem); N=int(sys.argv[3])
ray=g.ray(N); U=g.member_nodes(g.lnode(np.arange(N+1)))
print('h',h)
try:
  for j,old,new,ib in em.sweep(g,par,ray,N):
    if (j+1)%100==0:
        e=new[:,ib:]-U[:,np.arange(ib,N+1)-(j+1)]
        # exclude right edge
        ee=e[:,:-40]
        print(j+1,'t=%.2f'%((j+1)*h*math.sqrt(2)),'bnd err r,f,phi: %.2e %.2e %.2e'%(e[0,0],e[1,0],e[2,0]),' max over interior: %.2e %.2e %.2e'%tuple(np.abs(ee).max(axis=1)),flush=True)
except Exception as ex: print('EXC',ex)
