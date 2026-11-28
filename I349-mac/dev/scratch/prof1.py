import sys, time
sys.path.insert(0, "/Users/nathan/Source/negative-mass-i349/notes/warp")
_a = sys.argv; sys.argv = _a[:1]
import conical_closure_eta0 as ce
sys.argv = _a
from sympy import QQ
from sympy.polys.fields import field
K, g = field("g", QQ)
t0 = time.time()
ob = ce.core([ce.rat(c, K) for c in ce.PLANT_A[:5]], K)
print("core truncated", round(time.time() - t0, 1), flush=True)
t0 = time.time()
ob = ce.core([ce.rat(c, K) for c in ce.PLANT_A], K, exactF=True)
print("core exact", round(time.time() - t0, 1), flush=True)
t0 = time.time()
S, P = ce.exact_SP(ce.PLANT_A)
print("exact_SP", round(time.time() - t0, 1), flush=True)
t0 = time.time()
LS = ce.laurent_rational(S, ce.cc.x, 14); print(sorted(LS.items())[:4])
print("laurent S", round(time.time() - t0, 1), flush=True)
