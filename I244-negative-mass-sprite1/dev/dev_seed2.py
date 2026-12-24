import sys, time, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
c=float(sys.argv[1]); rb=float(sys.argv[2]); m=int(sys.argv[3]); Tend=float(sys.argv[4])
g=em.Geom(c,rb,m); h=g.h; par=ev.params(g.mem)
J=int(Tend*math.sqrt(2)/(2*h))+3
Sp,Sm=g.rays(J+2)
Rs,Ps,Qs=em.diag_state(g)
U=g.member_nodes(np.arange(-g.m,J+3)*h/math.sqrt(2))
try:
  for j,old,new,ib in em.sweep(g,par,Sp,Sm,J+2):
    cc=em.diag_cell(old,new,j); Y=(cc[0]-Rs)-Qs*(cc[2]-Ps); t=(2*j+1)*h/math.sqrt(2)
    if j%int(0.5/h*0.7)==0 or j>=J-2 or abs(Y)>1:
        # error at boundary node and a few interior
        eb=new[:,ib]-U[:,ib-(j+1)+g.m]
        print(f't={t:.3f} Y={Y:+.3e} bnd err={eb}',flush=True)
    if abs(Y)>1e3: break
except Exception as e: print('EXC',e,'at row',j,'t',t)
