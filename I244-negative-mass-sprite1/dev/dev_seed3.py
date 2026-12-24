import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
c=float(sys.argv[1]); rb=float(sys.argv[2]); m=int(sys.argv[3]); Tend=float(sys.argv[4])
g=em.Geom(c,rb,m); h=g.h; par=ev.params(g.mem)
J=int(Tend*math.sqrt(2)/(2*h))+3
Sp,Sm=g.rays(J+2)
Rs,Ps,Qs=em.diag_state(g)
U=g.member_nodes(np.arange(-g.m,J+3)*h/math.sqrt(2))
nxt=0.25
for j,old,new,ib in em.sweep(g,par,Sp,Sm,J+2):
    cc=em.diag_cell(old,new,j); Y=(cc[0]-Rs)-Qs*(cc[2]-Ps); t=(2*j+1)*h/math.sqrt(2)
    if t>=nxt:
        nxt+=0.25
        i=np.arange(ib,J+3); e=np.abs(new[:,ib:]-U[:,i-(j+1)+g.m]); k=np.argmax(e[1]) 
        print(f't={t:.3f} Y={Y:+.3e} maxerr(r,f,phi)={e.max(axis=1)} argmax_f at l={(ib+k-(j+1))*h/math.sqrt(2):.3f} bnd f err={new[1,ib]-U[1,ib-(j+1)+g.m]:+.2e}',flush=True)
    if abs(Y)>1e-1: break
