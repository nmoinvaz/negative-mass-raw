import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes7 as M7
np.set_printoptions(linewidth=220, precision=3)
M=7; R=0.15; rtol=1e-12
x = np.array(json.load(open(sys.argv[1]))["x"])
fac = lambda xx: M7.Comb(M, list(xx), "test", "odd", [], None)
res = lambda xx: fac(xx).bg_residual([R], rtol)[R][2:]
r0 = res(x)
K = np.zeros((6,6))
for j in range(6):
    k=2+j; h=1e-12*max(abs(x[k]),1e-3*abs(x[0])); xp=x.copy(); xp[k]+=h; h=xp[k]-x[k]
    K[:,j]=(res(xp)-r0)/h
def corrected(xx):
    r = res(xx)
    d57 = np.linalg.solve(K[2:,2:], r[2:])
    r3c = r[:2] - K[:2,2:] @ d57
    return r, r3c, d57
r, r3c, d57 = corrected(x)
print("r raw", r, "\n r3c", r3c, "\n d57 (ulps)", d57/np.spacing(np.abs(x[4:])))
for k,n in ((6,1),(6,3),(7,-2),(4,5),(5,-7)):
    xp=x.copy(); xp[k]+=n*np.spacing(abs(x[k])); r,r3c,d=corrected(xp)
    print(f"x[{k}] += {n} ulp: r_3 raw {r[:2]}  r3c {r3c}  d57 ulps {d/np.spacing(np.abs(x[4:]))}")
