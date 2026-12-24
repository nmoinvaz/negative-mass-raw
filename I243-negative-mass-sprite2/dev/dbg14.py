import sys,time; sys.path.insert(0,'/home/sprite/w243/notes/black_universe')
import numpy as np, math
import polar_mads as M
p=M.RES["R1"]
def Drand(W,c,ell,p,L=6.0):
    K=-2.0*c/math.pi; lam=W*W; r0=M.ads_r0(c,W,p["ads"]); nodes=M.left_nodes(r0,c,W)
    if ell==2:
        QL=M.integrate_frame(M.rhs4m,(lam,L,c,K),nodes,np.random.RandomState(7).randn(4,2),p["rtol"])
        QR=M.integrate_frame(M.rhs4m,(lam,L,c,K),M.right_nodes(M.rfar_of(p,W),W),np.random.RandomState(3).randn(4,2),p["rtol"])
        return float(np.linalg.det(np.hstack([QL,QR])))
for c in (1e-4,):
    for W in (0.1,0.3,0.7,1.0,1.5,2.0,3.0,5.0):
        d1=M.D_real(W,c,2,p); d2=Drand(W,c,2,p)
        M.MUT.add("ads_flip"); d3=M.D_real(W,c,2,p); M.MUT.discard("ads_flip")
        print(c,W,"Dirichlet %.6e  random-start %.6e  ads_flip %.6e"%(d1,d2,d3),flush=True)
