import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes7 as M7
np.set_printoptions(linewidth=220, precision=3)
M=7; R=float(sys.argv[1]); rtol=float(sys.argv[2]); mus=[float(v) for v in sys.argv[3:]]
d = json.load(open(M7.ZERO_MP)); x0 = [float(v) for v in d["zero"]]
fac = lambda xx: M7.Comb(M, list(xx), "test", "odd", [], None)
t0=time.time()
x, r, off, K = M7.refine_bg(fac, x0, R, rtol)
print("refined", f"{time.time()-t0:.0f}s", "r_H", r, "offset in ulps", off/np.spacing(np.abs(x[2:])), flush=True)
np.save(f"xref_M7_r{R}_{rtol:g}.npy", x); np.save(f"Kref_M7_r{R}_{rtol:g}.npy", K); np.save(f"offref_M7_r{R}_{rtol:g}.npy", off)
st = fac(x)
rad = {1:R,3:R,5:R,7:R}
S = M7.Schur(st, rad, True, rtol)
for mu in mus:
    t0=time.time(); f, info = S.evaluate(mu)
    print(f"mu {mu:+.5f} f {f:+.4e} imag {np.linalg.det(info['Sigma']).imag:+.1e} hist {['%.0e'%h for h in info['hist'][:3]]} [{time.time()-t0:.0f}s]", flush=True)
