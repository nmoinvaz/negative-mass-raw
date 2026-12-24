import sys, numpy as np, math, time
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
c=float(sys.argv[1]); rb=float(sys.argv[2]); m=int(sys.argv[3]); Tend=float(sys.argv[4])
g=em.Geom(c,rb,m); h=g.h; par=ev.params(g.mem)
J=int(Tend/(math.sqrt(2)*h))+2; N=J+m+3
t0=time.time()
r=em.evolve_dep(g,par,g.ray(N),N,Y0=1e9,stop=False,record=True,Ylimit=0.02)
rec=np.array(r['rec']); print('h',h,'lb',g.lb,'rows',len(rec),'secs',time.time()-t0)
t=rec[:,0]; Y=rec[:,1]
nxt=0.5
for tt,yy in rec:
    if tt>=nxt: print(f' t={tt:.2f} Y={yy:+.3e}'); nxt+=0.5
# local rates
for a,b in [(2,3),(3,4),(4,5),(5,6),(6,7),(7,8)]:
    ka=np.argmin(abs(t-a)); kb=np.argmin(abs(t-b))
    if kb<len(t)-1 and Y[ka]*Y[kb]>0: print('rate',a,b,(math.log(abs(Y[kb])/abs(Y[ka])))/(t[kb]-t[ka]))
