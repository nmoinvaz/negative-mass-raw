import sys, os, math, time
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i281/notes/wormhole_evolution"))
import numpy as np
import dn, throat_locus as tl, throat_scaling as ts, expansion as ex
W=0.5
def data(n,h,X,bR,bL,A=0.05):
    N=int(round(X/h))
    p=[dict(field=0,ray="+",A=A,xc=3.0,w=0.5), dict(field=0,ray="-",A=-A,xc=3.0,w=0.5)]
    if bR: p.append(dict(field=0,ray="+",A=bR/(W*math.sqrt(math.pi)),xc=3.0,w=W,kind="dphi"))
    if bL: p.append(dict(field=0,ray="-",A=-bL/(W*math.sqrt(math.pi)),xc=3.0,w=W,kind="dphi"))
    return dn.ellis_rays(n,N,h,pulses=p,symmetric=False)
def read(L):
    o=tl.locus_observer(L)
    ok=np.isfinite(L["r"])&np.isfinite(o["H"])&np.isfinite(o["rho"])&np.isfinite(L["tau"])&(o["H"]!=0)
    ix=np.where(ok)[0]
    ix=ix[:-2]
    return L["tau"][ix],L["r"][ix],o["H"][ix],o["rho"][ix],L["v"][ix],L["phi"][ix,0],ix
if __name__=="__main__":
    n=int(sys.argv[1]);h=float(sys.argv[2]);X=float(sys.argv[3]);bR=float(sys.argv[4]);bL=float(sys.argv[5])
    t0=time.time()
    d=data(n,h,X,bR,bL)
    if len(sys.argv)>6 and sys.argv[6]=="cmp":
        ds=ts.jump_data(n,h,X,bR)
        print("data equal:",np.array_equal(d.Sp,ds.Sp),np.array_equal(d.Sm,ds.Sm), "max diff",np.abs(d.Sp-ds.Sp).max(),np.abs(d.Sm-ds.Sm).max())
    L=tl.sweep(d,rect=True,stop=False); tl.locus_series(L)
    tau,r,H,rho,v,phi,ix=read(L)
    kl=ts.local_exponent(tau,H)
    kf,tsv=ts.fit_k(tau,r,H); ki,g,rms=ts.k_inf(r,kl)
    A=(2/math.pi)*(math.pi/2*math.sqrt(n/(n-1)))+(bR+bL)/math.pi
    Aalt=(2/math.pi)*(math.pi/2*math.sqrt(n/(n-1))+bR)
    kp=lambda A:2/(n*A*A-n-1)
    print(f"n={n} bR={bR} bL={bL} secs {time.time()-t0:.0f} r_end {r[-1]:.1f}")
    print(f"A_tot {A:.5f} k {kp(A):.4f} | A_alt {Aalt:.5f} k {kp(Aalt):.4f} | kfit {kf:.5f} kinf {ki:.5f} g {g:.2f} rms {rms:.1e} kloc_end {kl[-3]:.5f}")
    for rc in (20,50,0.8*r[-1]):
        j=min(int(np.searchsorted(r,rc)),len(r)-1)
        c=-rho[j]/H[j]**2; vj=v[j]
        print(f" r={r[j]:.1f} v={vj:.5f} c={c:.5f} c/(1-v2)={c/(1-vj*vj):.5f} pred {n*n*A*A/2:.5f} (alt {n*n*Aalt**2/2:.5f}) rel {c/(1-vj*vj)/(n*n*A*A/2)-1:+.2e} phi={phi[j]:.5f} pred_phi {(bR-bL)/2+A*math.asin(vj):.5f}")
