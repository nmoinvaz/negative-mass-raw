import sys, time, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
c=float(sys.argv[1]); rb=float(sys.argv[2]); m=int(sys.argv[3]); Tend=float(sys.argv[4])
g=em.Geom(c,rb,m); h=g.h; par=ev.params(g.mem)
J=int(Tend*math.sqrt(2)/(2*h))+3
t0=time.time()
Sp,Sm=g.rays(J+2)
r=em.evolve_dep(g,par,Sp,Sm,J+2,Y0=1e9,stop=False,record=True)
rec=np.array(r['rec']); print('h',h,'time',time.time()-t0)
for t in np.arange(1,Tend,1.0):
    k=np.argmin(abs(rec[:,0]-t)); print(f't={rec[k,0]:.3f} Y={rec[k,1]:+.4e}')
# slope
for a,b in [(2,3),(3,4),(4,5),(5,6)]:
    ka=np.argmin(abs(rec[:,0]-a)); kb=np.argmin(abs(rec[:,0]-b))
    print(a,b,'rate',(math.log(abs(rec[kb,1]))-math.log(abs(rec[ka,1])))/(rec[kb,0]-rec[ka,0]))
