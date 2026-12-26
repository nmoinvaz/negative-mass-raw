import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes7 as M7
np.set_printoptions(linewidth=220, precision=3)
M=7; bgf=sys.argv[1]; R=float(sys.argv[2]); rtol=float(sys.argv[3]); out=sys.argv[4]; mus=[float(v) for v in sys.argv[5:]]
x0 = json.load(open(bgf))["x"]
fac = lambda xx: M7.Comb(M, list(xx), "test", "odd", [], None)
t0=time.time()
x, r, rc, K = M7.refine_bg(fac, x0, R, rtol)
print("refined", f"{time.time()-t0:.0f}s", "x - x_nb (ulps)", np.round((x-np.array(x0))/np.spacing(np.abs(x)),0).tolist(), flush=True)
json.dump({"x": [float(v) for v in x], "r": r.tolist(), "rc": rc.tolist(), "R": R, "rtol": rtol}, open(out,"w"))
st = fac(x)
S = M7.Schur(st, {1:R,3:R,5:R,7:R}, True, rtol)
for mu in mus:
    t0=time.time(); f, info = S.evaluate(mu)
    print(f"r {R} rtol {rtol:g} mu {mu:+.5f} f {f:+.4e} imag {np.linalg.det(info['Sigma']).imag:+.1e} [{time.time()-t0:.0f}s]", flush=True)
