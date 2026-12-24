import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
c=float(sys.argv[1]); rb=float(sys.argv[2]); m=int(sys.argv[3]); Tend=float(sys.argv[4]); Ap=float(sys.argv[5]); xc=float(sys.argv[6]); w=float(sys.argv[7])
em.BC_F=sys.argv[8] if len(sys.argv)>8 else em.BC_F
g=em.Geom(c,rb,m); h=g.h; par=ev.params(g.mem)
J=int(Tend/(math.sqrt(2)*h)); N=J+m+4
Ys={}
for sgn in (+1,-1,0):
    ray=em.pulse_ray(g,N,sgn*Ap,xc,w)
    r=em.evolve_dep(g,par,ray,N,Y0=1e300,stop=False,record=True,jmax=J)
    Ys[sgn]=np.array([y for _,y in r['rec']]); t=np.array([tt for tt,_ in r['rec']])
odd=0.5*(Ys[1]-Ys[-1])
print('h',h,'Ap',Ap)
for tt in (2,3,4,5,6,7,8): 
    k=np.argmin(abs(t-tt)); 
    if k<len(odd): print(' t=%.1f odd Y=%+.3e  even Y=%+.3e'%(t[k],odd[k],0.5*(Ys[1][k]+Ys[-1][k])-Ys[0][k]))
for a,b in [(3,4),(4,5),(5,6),(6,7),(7,8)]:
    ka=np.argmin(abs(t-a)); kb=np.argmin(abs(t-b))
    if kb<len(odd) and odd[ka]*odd[kb]>0: print('odd rate',a,b,'%.3f'%(math.log(abs(odd[kb]/odd[ka]))/(t[kb]-t[ka])))
