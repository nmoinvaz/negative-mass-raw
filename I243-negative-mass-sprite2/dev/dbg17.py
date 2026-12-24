import sys,time; sys.path.insert(0,'/home/sprite/w243/notes/black_universe')
import numpy as np, math
import polar_mads as M
from scipy.optimize import brentq
p=M.RES["R1"]
def D1(W,c,seed,flip=False,Lg=True):
    K=-2*c/math.pi; lam=W*W
    if flip: M.MUT.add("ads_flip")
    sers,_=M.kept_series("l1",c,lam,2.0)
    M.MUT.discard("ads_flip")
    r0=M.ads_r0(c,W,1.0); cols=np.column_stack([M.eval_series(s,1/r0).real for s in sers])
    QL=M.integrate_frame(M.rhs3m,(lam,c,K),M.left_nodes(r0,c,W),cols,p["rtol"])
    QR=M.integrate_frame(M.rhs3m,(lam,c,K),M.right_nodes(M.rfar_of(p,W),W),np.random.RandomState(seed).randn(3,1),p["rtol"])
    g=np.array(M.P.g3n(0.0,lam,float(M.Am(0.0,c,K)),float(M.Apm(0.0,c,K))))
    return float(np.linalg.det(np.column_stack([QL[:,0],QR[:,0],g/np.linalg.norm(g)])))
c=0.5
for seed in (3,5,11):
    print('seed',seed,[("%.3e"%D1(W,c,seed)) for W in (0.40,0.44,0.46,0.465,0.48,0.55)])
print('flip', [("%.3e"%D1(W,c,3,True)) for W in (0.40,0.44,0.46,0.465,0.48,0.55)])
for seed in (3,5):
    r=brentq(lambda W:D1(W,c,seed),0.44,0.48,xtol=1e-13); print('root seed',seed,r,D1(r,c,seed))
