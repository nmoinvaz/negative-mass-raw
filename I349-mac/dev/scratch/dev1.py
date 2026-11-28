import sys, time
sys.path.insert(0, "/Users/nathan/Source/negative-mass-i349/notes/warp")
_a = sys.argv; sys.argv = _a[:1]
import conical_closure_eta0 as ce
sys.argv = _a
kind, nmax = sys.argv[1], int(sys.argv[2])
t0 = time.time()
a, K, info = ce.taylor_jets(kind, nmax)
print("taylor", round(time.time() - t0, 1), "s, linear:", info["lin"], flush=True)
for k, c in enumerate(a):
    print(k, ce.sp.factor(c.as_expr()), flush=True)
t0 = time.time()
ob = ce.obstruction(a, K)
print("obstruction", round(time.time() - t0, 1), "s")
for nm in ("h", "S11", "w2", "w", "E", "B", "Op", "Om"):
    ce.show(nm, ob[nm])
