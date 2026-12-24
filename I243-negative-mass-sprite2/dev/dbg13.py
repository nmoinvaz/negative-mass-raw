import sys,time; sys.path.insert(0,'/home/sprite/w243/notes/black_universe')
import numpy as np, math
import polar_mads as M
from scipy.integrate import ode
c,W=1e-4,24.0; p=M.RES["R1"]
lam=W*W;K=-2*c/math.pi;L=6.0
r0=M.ads_r0(c,W,p["ads"]); print('r0',r0,flush=True)
nodes=M.left_nodes(r0,c,W); print('nodes',len(nodes),flush=True)
sers,_=M.kept_series("l2",c,lam,L); cols=np.column_stack([M.eval_series(s,1/r0).real for s in sers])
print('cols',cols,flush=True)
Q,R=np.linalg.qr(cols); Q=Q*np.sign(np.diag(R))[None,:]
solver=ode(M.rhs4m).set_integrator("dop853",rtol=p["rtol"],atol=0.1*p["rtol"],nsteps=20000000)
t0=time.time()
for s,s2 in zip(nodes[:-1],nodes[1:]):
    t1=time.time()
    solver.set_initial_value(Q.reshape(-1),s).set_f_params(lam,L,c,K); y=solver.integrate(s2)
    Q,Rm=np.linalg.qr(y.reshape(4,2)); Q=Q*np.sign(np.diag(Rm))[None,:]
    if time.time()-t1>0.5: print('chunk',s,s2,'%.1fs'%(time.time()-t1),'|y|',np.abs(y).max(),flush=True)
print('done',time.time()-t0)
