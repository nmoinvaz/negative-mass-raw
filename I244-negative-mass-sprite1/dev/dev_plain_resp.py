import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe'); sys.path.insert(0,'/home/sprite/w244/notes/wormhole_evolution')
import evolve as ev, evolve_potential as ep
c=float(sys.argv[1]); h=float(sys.argv[2]); X=float(sys.argv[3]); Ap=float(sys.argv[4]); xc=float(sys.argv[5]); w=float(sys.argv[6]); ray=sys.argv[7]
mem=ep.Member(c); N=int(round(X/h)); par=ev.params(mem); st=ev.Static(mem,1.0,N,h)
Ys={}
for sgn in (1,-1,0):
    d=ev.member_rays(mem,1.0,N,h,pulse=dict(A=sgn*Ap,xc=xc,w=w,ray=ray) if sgn!=0 else None)
    r=ev.evolve_dep(d,par,st,Y0=1e300,stop=False,record=True)
    rec=r['rec']; Ys[sgn]=np.array(rec['Y']); t=np.array(rec['t'])
ok=np.isfinite(Ys[1])&np.isfinite(Ys[-1]); print("finite rows",ok.sum(),"of",len(ok),"t max",t[ok].max() if ok.any() else None)
odd=0.5*(Ys[1]-Ys[-1])
print('plain kernel c',c,'h',h,'X',X)
for tt in np.arange(0.3,2.0,0.15):
    k=np.argmin(abs(t-tt))
    if ok[k]: print(' t=%.2f odd Y=%+.3e'%(t[k],odd[k]))
for a,b in [(0.4,0.6),(0.6,0.8),(0.8,1.0),(1.0,1.2),(1.2,1.4)]:
    ka=np.argmin(abs(t-a)); kb=np.argmin(abs(t-b))
    if ok[ka] and ok[kb] and odd[ka]*odd[kb]>0: print('rate',a,b,'%.2f'%(math.log(abs(odd[kb]/odd[ka]))/(t[kb]-t[ka])))
