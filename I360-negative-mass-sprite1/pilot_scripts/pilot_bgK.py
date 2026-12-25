import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes7 as M7
import hier as H
np.set_printoptions(linewidth=220, precision=3)
M=7; R=float(sys.argv[1])
d = json.load(open(M7.ZERO_MP)); x = np.array([float(v) for v in d["zero"]])
def rH(xx):
    r = H.demixed_multi(xx, M, [R])[R]
    return r[2:]          # r_3, r_5, r_7 (Re, Im)
t0=time.time(); r0 = rH(x); print("r_H raw at x:", r0, f"[{time.time()-t0:.1f}s]", flush=True)
K = np.zeros((6,6))
for j in range(6):
    k = 2+j; h = 1e-12*max(abs(x[k]), 1e-3*abs(x[0]))
    xp = x.copy(); xp[k] += h
    K[:,j] = (rH(xp)-r0)/h
print("K diag", np.diag(K)); 
delta = np.linalg.solve(K, r0)
ulp = np.spacing(np.abs(x[2:]))
print("delta (x - x*) :", delta, "\n in ulps:", delta/ulp)
np.save("bgK_M7_r%g.npy"%R, K); np.save("bgd_M7_r%g.npy"%R, delta)
