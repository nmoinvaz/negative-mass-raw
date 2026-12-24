import sys, numpy as np, math, time
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
c=float(sys.argv[1]); rb=float(sys.argv[2]); m=int(sys.argv[3]); Tend=float(sys.argv[4]); mutn=sys.argv[5] if len(sys.argv)>5 else None
em.MUT=mutn if mutn!='none' else None
g=em.Geom(c,rb,m); h=g.h; par=ev.params(g.mem)
J=int(Tend/(math.sqrt(2)*h))+2; N=J+m+3
r=em.evolve_dep(g,par,g.ray(N),N,Y0=1e9,stop=False,record=True,Ylimit=0.02)
rec=np.array(r['rec']); t=rec[:,0]; Y=rec[:,1]
out=[]
for a,b in [(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(8,9),(9,10),(10,11),(11,12)]:
    ka=np.argmin(abs(t-a)); kb=np.argmin(abs(t-b))
    if kb<len(t)-1 and Y[ka]*Y[kb]>0: out.append('%.3f'%((math.log(abs(Y[kb])/abs(Y[ka])))/(t[kb]-t[ka])))
print(c,rb,m,'h=%.4f'%h,mutn,'Y(1)=%.2e'%Y[np.argmin(abs(t-1))],'rates',out,flush=True)
