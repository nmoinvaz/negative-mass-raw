import sys,time; sys.path.insert(0,'/home/sprite/w243/notes/black_universe')
import numpy as np, math
import polar_mads as M
p=M.RES["R1"]
c=1e-4; L=6.0; K=-2*c/math.pi
for W in (0.85,0.88,0.89,0.9,0.95):
    lam=W*W; r0=M.ads_r0(c,W,1.0)
    sers,_=M.kept_series("l2",c,lam,L); cols=np.column_stack([M.eval_series(s,1/r0).real for s in sers])
    QL=M.integrate_frame(M.rhs4m,(lam,L,c,K),M.left_nodes(r0,c,W),cols,1e-9)
    out=[]
    for seed in (3,5,11):
        QR=M.integrate_frame(M.rhs4m,(lam,L,c,K),M.right_nodes(M.rfar_of(p,W),W),np.random.RandomState(seed).randn(4,2),1e-9)
        out.append(np.linalg.det(np.hstack([QL,QR])))
    # QL alone: singular values of the overlap matrix QL^T QR (cos of principal angles)
    sv=np.linalg.svd(QL.T@QR)[1]
    print(W,"det by seed",["%.5e"%x for x in out],"principal cos",sv,flush=True)
