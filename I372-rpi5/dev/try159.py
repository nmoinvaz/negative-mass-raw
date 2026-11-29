import sys, time, os
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i372/notes/warp"))
sys.argv = [sys.argv[0]]
t0 = time.time()
import sympy as sp
import conical_limit as cl
print("import", time.time() - t0, flush=True)
Nt = cl.N_theta()
print("N_theta", time.time() - t0, flush=True)
for K in (9, 13):
    t1 = time.time()
    g, log = cl.formal_series(Nt, sp.Rational(1), 2, -2, K, cl.jlog)
    print(K, "done", time.time() - t1, [r["status"] for r in log], flush=True)
    print(sorted(g.d.items())[-4:], flush=True)
