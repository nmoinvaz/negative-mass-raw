import sys, os, math, time
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i281/notes/wormhole_evolution"))
import numpy as np
import dn, throat_locus as tl, throat_scaling as ts, expansion as ex
n=int(sys.argv[1]); h=float(sys.argv[2]); X=float(sys.argv[3]); bR=float(sys.argv[4]); bL=float(sys.argv[5])
w=0.5
def data(n,h,X,bR,bL):
    N=int(round(X/h))
    p=[dict(field=0,ray="+",A=0.05,xc=3.0,w=0.5), dict(field=0,ray="-",A=-0.05,xc=3.0,w=0.5)]
    if bR: p.append(dict(field=0,ray="+",A=bR/(w*math.sqrt(math.pi)),xc=3.0,w=w,kind="dphi"))
    if bL: p.append(dict(field=0,ray="-",A=-bL/(w*math.sqrt(math.pi)),xc=3.0,w=w,kind="dphi"))
    return dn.ellis_rays(n,N,h,pulses=p,symmetric=False)
t0=time.time()
d=data(n,h,X,bR,bL)
L=tl.sweep(d,rect=True,stop=False)
tl.locus_series(L)
print("sweep",time.time()-t0,"s; slices",len(L["s"]))
o=tl.locus_observer(L)
r=L["r"];tau=L["tau"];v=L["v"];l=L["l"]
for rr in (5,10,20,50,100):
    j=min(int(np.searchsorted(r,rr)),len(r)-1)
    print(f"r={r[j]:.1f} t={L['t'][j]:.1f} l={l[j]:.2f} v={v[j]:.4f} f={L['f'][j]:.3f} H={o['H'][j]:.5g} Hf={o['Hf'][j]:.5g} rho/H2={-o['rho'][j]/o['H'][j]**2:.4f} phi={L['phi'][j,0]:.4f}")
print("r_end",r[-1],"t_end",L["t"][-1],"l_end",l[-1])
np.savez(sys.argv[6],**{k:L[k] for k in ("t","l","r","f","v","tau","rp","rm","phi","php","phm")})
