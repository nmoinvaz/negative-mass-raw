import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
c=0.5; rb=-6; m=int(sys.argv[1]); targets=[int(x) for x in sys.argv[2:]]
g=em.Geom(c,rb,m); h=g.h; par=ev.params(g.mem)
N=max(targets)+m+20
ray=g.ray(N); U=g.member_nodes(g.lnode(np.arange(N+1)))
def Cmm(u0,u1,u2):
    rm=(u2[0]-u0[0])/(2*h); rmm=(u2[0]-2*u1[0]+u0[0])/h**2; fm=(u2[1]-u0[1])/(2*h); pm=(u2[2]-u0[2])/(2*h)
    return rmm+fm*rm-0.5*u1[0]*pm**2
rows={}
for j,old,new,ib in em.sweep(g,par,ray,N):
    rows[j+1]=new.copy()
    for T in targets:
        if j+1==T+1 and T in rows and T-1 in rows:
            for ii,lab in ((T-m+5,'near-bnd'),(T+1, 'i=j+1'),(T+m,'observer')):
                pass
            # nodes at fixed i across rows T-1,T,T+1 ; boundary node at i=T ; probe i=T+2 (2 cells off boundary), i=T+m (observer), i=T+m+500
            for i,lab in ((T+2,'bnd+2'),(T+60,'bnd+60'),(T+m,'obs'),(T+m+400,'far')):
                u=[rows[T-1][:,i],rows[T][:,i],rows[T+1][:,i]]
                ex=[U[:,i-(T-1)],U[:,i-T],U[:,i-(T+1)]]
                print('T',T,lab,'C-- num %.3e exact-grid %.3e diff %.3e'%(Cmm(*u),Cmm(*ex),Cmm(*u)-Cmm(*ex)))
    if (j+1)-3 in rows: del rows[(j+1)-3]
