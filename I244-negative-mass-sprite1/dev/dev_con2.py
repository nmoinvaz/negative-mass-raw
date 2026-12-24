import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
c=0.5; rb=-6; m=int(sys.argv[1]); jrows=[int(x) for x in sys.argv[2:]]
g=em.Geom(c,rb,m); h=g.h; par=ev.params(g.mem)
N=max(jrows)+m+20
ray=g.ray(N); U=g.member_nodes(g.lnode(np.arange(N+1)))
def Cmm(u0,u1,u2):   # rows j-1,j,j+1 at same i
    r=(u0[0],u1[0],u2[0]); f=(u0[1],u1[1],u2[1]); p=(u0[2],u1[2],u2[2])
    rm=(r[2]-r[0])/(2*h); rmm=(r[2]-2*r[1]+r[0])/h**2; fm=(f[2]-f[0])/(2*h); pm=(p[2]-p[0])/(2*h)
    return rmm+fm*rm-0.5*r[1]*pm**2
hist=[]
for j,old,new,ib in em.sweep(g,par,ray,N):
    hist=[old.copy(),new.copy()] if False else hist
    if j+1 in [x+1 for x in jrows]:
        pass
    # need rows j-1 (older not yielded) -> reconstruct by storing
    hist.append(new.copy()) if (j+1) in [x+1 for x in jrows] else None
    if j in [x-1 for x in jrows] and False: pass
