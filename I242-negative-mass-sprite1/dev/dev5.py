import sys,time
sys.path.insert(0,'/home/sprite/w242/notes/black_universe')
import numpy as np, polar as P, polar_complex as C, stability as st
def Nmat(ell,fam,rho,W,L,sgn):
    lam=W*W; As=float(C.Aval(rho,fam.c,fam.K)); A1=float(C.Apval(rho,fam.c,fam.K))
    if ell==2: M=np.array(C.m4c(rho,lam,L,As,A1)).reshape(4,4)
    else: M=np.array(C.m3c(rho,lam,As,A1)).reshape(3,3)
    return M+sgn*W/As*np.eye(M.shape[0])
def Pdec(N,k,right=True):
    w,R=np.linalg.eig(N); idx=np.argsort(w.real)
    idx=idx[:k] if right else idx[::-1][:k]
    Ri=np.linalg.inv(R)
    return R[:,idx]@Ri[idx,:], w[idx]
fam=st.Fam(-0.3,'R2')
for ell,k in ((2,2),(1,1)):
    rf=150.
    for W in (0.05,1.0,5.0,0.5+3j):
        N=Nmat(ell,fam,rf,W,6.0,+1)
        w=np.linalg.eigvals(N); print(ell,W,'eig',np.round(w,4),'cond',np.linalg.cond(np.linalg.eig(N)[1]))

print('--- s(W) over region')
p=C.RES['R1']
for c in (-0.3,0.0,-10.0,-1.0):
  fam=st.Fam(c,'R2')
  for ell,k in ((2,2),(1,1)):
    for sgn_right in (True,):
        # E: dec basis at W=1, rho=150
        P1,_=Pdec(Nmat(ell,fam,150.,1.0,6.0,+1),k)
        E0=np.random.RandomState(1).randn(P1.shape[0],k)
        E,_=np.linalg.qr((P1@E0).real)
        smin=1e9; arg=None
        for re in np.exp(np.linspace(np.log(0.01),np.log(8),40)):
            for im in np.linspace(0,8,41):
                W=complex(re,im); rf=max(p['rmax0'],p['rmaxW']/re)
                Pm,_=Pdec(Nmat(ell,fam,rf,W,6.0,+1),k)
                sv=np.linalg.svd(Pm@E,compute_uv=False)
                s=np.prod(sv)/np.prod(np.linalg.svd(Pm,compute_uv=False)[:k]) if False else np.prod(sv)
                if s<smin: smin=s; arg=W
        print('c',c,'ell',ell,'min prod sv(P E)',smin,'at',arg)
