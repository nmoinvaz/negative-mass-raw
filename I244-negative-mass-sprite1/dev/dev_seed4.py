import sys, numpy as np, math, time
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
c=float(sys.argv[1]); rb=float(sys.argv[2]); m=int(sys.argv[3]); Tend=float(sys.argv[4])
g=em.Geom(c,rb,m); h=g.h; par=ev.params(g.mem)
J=int(Tend*math.sqrt(2)/(2*h))+3
Sp,Sm=g.rays(J+2)
t0=time.time()
r=em.evolve_dep(g,par,Sp,Sm,J+2,Y0=1e9,stop=False,record=True,Ylimit=0.05)
rec=np.array(r['rec']); print('h',h,'lb',g.lb,'t_bc',2*abs(g.lb),'secs',time.time()-t0)
nxt=0.5
for t,Y in rec:
    if t>=nxt: print(f't={t:.2f} Y={Y:+.3e}'); nxt+=0.5
