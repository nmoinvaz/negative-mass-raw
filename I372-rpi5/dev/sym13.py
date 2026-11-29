import sys, time, os, pickle
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i372/notes/warp"))
sys.argv = [sys.argv[0]]
import sympy as sp
import conical_limit as cl
import conical_closure_ind as ci
ci.MUT = None; ci.ONLY = None
t0 = time.time()
Nt = cl.N_theta()
g, log = cl.formal_series(Nt, cl.Fi, 2, -2 * cl.Fi, 13, cl.jlog)
print("symbolic K=13", time.time() - t0, [r["status"] for r in log], flush=True)
tab = {}
for (n, j), v in sorted(g.d.items()):
    s = sp.sympify(v).subs({cl.Fi: ci.SF, sp.Symbol("a4_0", real=True): ci.SC})
    tab[(n, j)] = str(sp.factor(s))
    print(n, j, tab[(n, j)][:100], flush=True)
pickle.dump(tab, open("ser13.pkl", "wb"))
# compare with typed
for k, s in ci.SERIES159.items():
    d = sp.simplify(sp.sympify(tab[k], locals={"F": ci.SF, "C": ci.SC}) - sp.sympify(s, locals={"F": ci.SF, "C": ci.SC}))
    print("typed", k, d)
for k, s in tab.items():
    if k[0] > 8: ci.SERIES159[k] = s
t1 = time.time()
r = ci.obstruction_ser(13)
print("obstruction_ser(13)", time.time() - t1, r["Op"].prec, r["Om"].prec, flush=True)
