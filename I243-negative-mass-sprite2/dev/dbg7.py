import sys,time; sys.path.insert(0,'/home/sprite/w243/notes/black_universe')
import numpy as np, math
import polar_mads as M
from scipy.integrate import ode
c=1e-3; W=24.0; lam=W*W; K=-2*c/math.pi; L=6.0
p=M.RES["R2"]
r0=M.ads_r0(c,W,p["ads"]); print('r0',r0)
sers,_=M.kept_series("l2",c,lam,L); cols=np.column_stack([M.eval_series(s,1/r0).real for s in sers])
nodes=M.left_nodes(r0,c,W); print(len(nodes),nodes[:5],nodes[-3:])
Q,R=np.linalg.qr(cols); Q=Q*np.sign(np.diag(R))[None,:]
for rt in (1e-9,1e-12):
  Qc=Q.copy(); t=time.time(); tot=0
  solver=ode(M.rhs4m).set_integrator("dop853",rtol=rt,atol=0.1*rt,nsteps=20000000)
  for s,s2 in zip(nodes[:-1],nodes[1:]):
    t1=time.time()
    solver.set_initial_value(Qc.reshape(-1),s).set_f_params(lam,L,c,K); y=solver.integrate(s2)
    Qc,Rm=np.linalg.qr(y.reshape(4,2)); Qc=Qc*np.sign(np.diag(Rm))[None,:]
    if time.time()-t1>1: print('  chunk',s,s2,'%.1fs'%(time.time()-t1),flush=True)
  print('rtol',rt,'total %.1fs'%(time.time()-t),flush=True)
