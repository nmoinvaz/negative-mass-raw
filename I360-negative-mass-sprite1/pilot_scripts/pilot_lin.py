import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes7 as M7
np.set_printoptions(linewidth=220, precision=3)
M=7; R=0.15; rtol=1e-12
d = json.load(open(M7.ZERO_MP)); x = np.array([float(v) for v in d["zero"]])
fac = lambda xx: M7.Comb(M, list(xx), "test", "odd", [], None)
res = lambda xx: fac(xx).bg_residual([R], rtol)[R][2:]
K = np.load("Kref_M7_r0.15_1e-12.npy")
r0 = res(x)
step = np.linalg.solve(K, r0)
print("K cond", np.linalg.cond(K))
for a in (0.0, 0.1, 0.25, 0.5, 1.0):
    xa = x.copy(); xa[2:] = x[2:] - a*step
    ra = res(xa)
    print("alpha", a, "r", ra, "pred", (1-a)*r0)
