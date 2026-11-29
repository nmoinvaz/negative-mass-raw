import sys, time, importlib.util, os
sys.setrecursionlimit(10000)
REPO = os.path.expanduser("~/Source/negative-mass-i376")
def load347():
    keep = sys.argv
    sys.argv = [keep[0]]
    try:
        spec = importlib.util.spec_from_file_location("cci", os.path.join(REPO, "notes/warp/conical_closure_ind.py"))
        m = importlib.util.module_from_spec(spec)
        sys.modules["cci"] = m
        spec.loader.exec_module(m)
    finally:
        sys.argv = keep
    return m
t0 = time.time()
cci = load347()
print("import", time.time() - t0)
t0 = time.time()
bp = cci.block_polys()
print("block_polys", time.time() - t0, {k: len(v.terms()) for k, v in bp.items()})
import sympy as sp
G, F1, F2, es = sp.symbols("G F1 F2 es")
jets = dict(zip(cci.JETS, cci.jets_rho1(G, F1, F2, es)))
Rb = cci.block3().subs(cci.rho, 1).subs(jets, simultaneous=True)
Rb = Rb.applyfunc(sp.expand)
det = sp.factor(Rb.det())
print(det)
