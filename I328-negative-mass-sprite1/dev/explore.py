import sys, time
sys.path.insert(0, "/home/sprite/w328/notes/black_universe")
import log_at_S as L
L.MUT = None; L.ONLY = None
t=time.time()
N=int(sys.argv[1])
P = L.Problem(1, N, 1, L.get_ops())
print("problem", time.time()-t, flush=True)
res = L.log_solve(P, L.F3, "VR")
print("solve", time.time()-t, res["consistent"], res["nullity"], len(res["cols"]), flush=True)
import sympy as sp
kap = 2/sp.pi
for n,c in enumerate(res["cols"]):
    if c[3]==1 and res["xp"][n]!=L.DOM.zero:
        sp_=L.DOM.to_sympy(res["xp"][n])
        spread = any(row.get(n, L.DOM.zero)!=L.DOM.zero for row in res["Nb"].values())
        print(c, sp.nsimplify(sp_), "spread" if spread else "fixed")
# lowest-degree log columns in nullspace
low = {}
for n,c in enumerate(res["cols"]):
    if c[3]==1:
        inN = any(row.get(n, L.DOM.zero)!=L.DOM.zero for row in res["Nb"].values())
        if inN:
            low.setdefault(c[0], []).append((c[1]+c[2], c[1], c[2]))
for f,v in low.items(): print("nullspace log cols", f, sorted(v)[:6])
