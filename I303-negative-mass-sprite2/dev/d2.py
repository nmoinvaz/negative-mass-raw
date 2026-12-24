import sys, math, time, numpy as np
sys.path.insert(0,'/home/sprite/w303/notes/black_universe')
argv=sys.argv; sys.argv=sys.argv[:1]
import horizon_sector as hs, linear as lin
sys.argv=argv
C=-1.0; SQ2=math.sqrt(2)
h=float(argv[1]); name=argv[2]
SPEC={"A0":dict(a0=1e-3),"A1R":dict(a1R=1e-3),"A1L":dict(a1L=1e-3),"L":dict(L=(1e-3,3.5,0.5)),"G":dict(L=(1e-3,3.5,0.5),R=(1e-3,3.5,0.5)),"R":dict(R=(1e-3,3.5,0.5))}
t0=time.time()
su=lin.mksetup(C,h,7.0,SPEC[name])
U=lin.march_full(su.UL,su.UR,su.chart.par,su.chart.tab,su.hp,su.hs)
print('march',time.time()-t0,U.shape,flush=True)
par,tab=su.chart.par,su.chart.tab
b=par[lin.P_B]; sst=par[lin.P_SS]
def phi_at(p,sg):
    j=int(round(p/h)); i=int(round(sg/h))
    rho,d,rho_p,rho_s,E,fp,fs=lin.bg(j*h,i*h,par,tab,0.0)
    R=math.sqrt(rho*rho+1); Rp=rho/R
    r=R; rp=Rp*rho_p; Phip=SQ2/(1+rho*rho); php=Phip*rho_p
    dr=U[0,j,i]; df=U[1,j,i]; dph=U[2,j,i]
    drp=hs.fd4(U[0],j,i,1,0,h); drs=hs.fd4(U[0],j,i,0,1,h)
    u=b*(sst-i*h); th=math.tanh(u)
    terms=[r/b*drp, r/b*fp*dr, r/b*rp*df, -r*r/b*php*dph, -r*th/b*drs]
    return sum(terms),terms
ih=su.jh
ps=h*np.arange(su.Np+1)
c1,c2,res=hs.horizon_fit(U[0,:,ih],np.exp(b*ps))
print('fit c1',c1,'c2',c2)
for (p,sg) in [(1,3.5),(3.5,1),(3.5,3.5),(2,4),(5,3),(2,15),(3,16),(3,16.2)]:
    ph,t=phi_at(p,sg)
    V=math.exp(b*p); Q=math.sinh(b*(sst-sg))/math.sinh(b*sst)
    print(p,sg,'w=%.4f'%((V-Q)/2),'c1pt=%.4e'%(-ph),['%.2e'%x for x in t])
