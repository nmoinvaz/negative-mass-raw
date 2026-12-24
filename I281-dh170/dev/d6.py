import sys, math, time
import numpy as np
from d2 import *
def sep_dev(L, n, A, phi0, xmin=20.0, pairs=None, hh=None):
    h=L["h"]; N=L["N"]; out=[]
    S=sorted(L["prof"])
    pairs=pairs or [(S[a],S[b]) for a in range(len(S)) for b in range(a+1,len(S))]
    def PP(s):
        p=L["prof"][s]; r=p["r"]; ph=p["phi"][0]
        i=np.arange(s+1); xp=i*h; xm=(s-i)*h
        ok=np.isfinite(r)&np.isfinite(ph)&(~p["dead"])&(xp>=xmin)&(xm>=xmin)&(xp<=N*h)&(xm<=N*h)
        u=np.sin(np.clip((ph-phi0)/A,-1.5707963,1.5707963))
        rn=r**n
        return i,ok,rn,(rn/2)*(1+u),(rn/2)*(1-u)
    for s1,s2 in pairs:
        i1,ok1,rn1,Pp1,Pm1=PP(s1); i2,ok2,rn2,Pp2,Pm2=PP(s2)
        # P+ : same column i
        m=min(len(i1),len(i2)); c=np.arange(m); sel=ok1[:m]&ok2[:m]
        dp=np.abs(Pp2[:m]-Pp1[:m])/(0.5*(rn1[:m]+rn2[:m]))
        dpmax=np.nanmax(dp[sel]) if sel.any() else np.nan
        # P- : same x- ie j = s-i
        j=np.arange(s1+1)  # j index along x-: node with i2 = s2-j, i1 = s1-j
        i1j=s1-j; i2j=s2-j
        sel2=(i2j>=0)&(i2j<=s2)
        sel2&=ok1[i1j]&ok2[np.clip(i2j,0,s2)]
        dm=np.abs(Pm2[np.clip(i2j,0,s2)]-Pm1[i1j])/(0.5*(rn1[i1j]+rn2[np.clip(i2j,0,s2)]))
        dmmax=np.nanmax(dm[sel2]) if sel2.any() else np.nan
        out.append((s1,s2,dpmax,dmmax))
    return out
if __name__=="__main__":
    n=int(sys.argv[1]);h=float(sys.argv[2]);X=float(sys.argv[3]);bR=float(sys.argv[4]);bL=float(sys.argv[5])
    N=int(round(X/h)); slices=[int(float(a)*N) for a in sys.argv[6].split(",")]
    d=data(n,h,X,bR,bL); t0=time.time()
    L=tl.sweep(d,rect=True,stop=False,prof_s=slices); tl.locus_series(L)
    print("sweep",time.time()-t0)
    tau,r,H,rho,v,phi,ix=read(L)
    kl=ts.local_exponent(tau,H); kf,_=ts.fit_k(tau,r,H); ki,g,rms=ts.k_inf(r,kl)
    Aa=(2/math.pi)*(math.pi/2*math.sqrt(n/(n-1)))+(bR+bL)/math.pi
    kpp=2/(n*Aa*Aa-n-1)
    j=min(int(np.searchsorted(r,50.0)),len(r)-1)
    print(f"r_end {r[-1]:.1f} v_end {v[-1]:.4f} kpred {kpp:.5f} kfit {kf:.5f} kinf {ki:.5f} g {g:.2f} rms {rms:.1e} kloc_end {kl[-3]:.5f} rel_kinf {ki/kpp-1:+.1e} rel_kfit {kf/kpp-1:+.1e} c50 {-rho[j]/H[j]**2:.5f} pred {n*n*Aa*Aa/2*(1-v[j]**2):.5f} rel {(-rho[j]/H[j]**2)/(n*n*Aa*Aa/2*(1-v[j]**2))-1:+.1e}")
    A=(2/math.pi)*(math.pi/2*math.sqrt(n/(n-1)))+(bR+bL)/math.pi; Aalt=(2/math.pi)*(math.pi/2*math.sqrt(n/(n-1))+bR)
    phi0=(bR-bL)/2
    for tag,AA,pp in (("pred",A,phi0),("no offset",A,0.0),("A one end",Aalt,phi0),("A_Ellis",(2/math.pi)*(math.pi/2*math.sqrt(n/(n-1))),phi0)):
        r=sep_dev(L,n,AA,pp)
        print(tag,f"A={AA:.5f} phi0={pp}", " ".join(f"({a},{b}):{x:.2e}/{y:.2e}" for a,b,x,y in r))
