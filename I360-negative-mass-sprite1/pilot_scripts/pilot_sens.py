import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes7 as M7
np.set_printoptions(linewidth=220, precision=3)
M=7; bgf=sys.argv[1]; R=float(sys.argv[2]); rtol=float(sys.argv[3]); k=int(sys.argv[4]); nul=float(sys.argv[5])
x = np.array(json.load(open(bgf))["x"])
def f0(xx):
    st = M7.Comb(M, list(xx), "test", "odd", [], None)
    S = M7.Schur(st, {1:R,3:R,5:R,7:R}, True, rtol)
    f, info = S.evaluate(0.0); return f
b = f0(x)
xp = x.copy(); xp[k] += nul*np.spacing(abs(x[k]))
h = xp[k]-x[k]
fp = f0(xp)
print(f"k {k} step {nul} ulps ({h:.2e}): f0 {b:+.4e} -> {fp:+.4e}; per ulp {(fp-b)/nul:+.3e}", flush=True)
