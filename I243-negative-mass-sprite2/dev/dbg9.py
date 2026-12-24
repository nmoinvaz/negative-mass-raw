import sys,time; sys.path.insert(0,'/home/sprite/w243/notes/black_universe')
import numpy as np, math
import polar_mads as M
from scipy.integrate import ode
def run(c,W,rt,at,ads=2.0):
    lam=W*W;K=-2*c/math.pi;L=6.0
    r0=M.ads_r0(c,W,ads)
    sers,_=M.kept_series("l2",c,lam,L); cols=np.column_stack([M.eval_series(s,1/r0).real for s in sers])
    nodes=M.left_nodes(r0,c,W)
    Q,R=np.linalg.qr(cols); Q=Q*np.sign(np.diag(R))[None,:]
    solver=ode(M.rhs4m).set_integrator("dop853",rtol=rt,atol=at,nsteps=20000000)
    for s,s2 in zip(nodes[:-1],nodes[1:]):
        solver.set_initial_value(Q.reshape(-1),s).set_f_params(lam,L,c,K); y=solver.integrate(s2)
        Q,Rm=np.linalg.qr(y.reshape(4,2)); Q=Q*np.sign(np.diag(Rm))[None,:]
    return Q
c,W=1e-3,24.0
ref=None
for rt,at in ((1e-9,1e-10),(1e-12,1e-10),(1e-12,1e-11),(1e-10,1e-11),(1e-11,1e-11)):
    t=time.time(); Q=run(c,W,rt,at); dt=time.time()-t
    if ref is None: ref=Q
    P=Q@Q.T; Pr=ref@ref.T
    print(rt,at,'%.1fs'%dt,'proj diff vs first %.2e'%np.abs(P-Pr).max(),flush=True)
