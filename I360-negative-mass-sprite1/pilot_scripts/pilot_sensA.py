import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes7 as M7
M=7; bgf=sys.argv[1]; R=0.15; rtol=1e-12; k=int(sys.argv[2]); d=float(sys.argv[3])
x = np.array(json.load(open(bgf))["x"])
def f0(xx):
    st = M7.Comb(M, list(xx), "test", "odd", [], None)
    S = M7.Schur(st, {1:R,3:R,5:R,7:R}, True, rtol)
    return S.evaluate(0.0)[0]
b=f0(x); xp=x.copy(); xp[k]+=d; fp=f0(xp)
print(f"k {k} d {d:.1e}: f0 {b:+.4e} -> {fp:+.4e}; per unit {(fp-b)/d:+.3e}", flush=True)
