import sys
sys.path.insert(0, "/home/nathan/Source/negative-mass-i483/notes/warp")
sys.argv = [sys.argv[0], "--mutate=jets-urr"]
import sympy as sp
import conical_closure_ind_k13_rank as r
ci = r.ci
pt = r.POINTS[0]
out = []
for k in range(2):
    with r.ci_ctx():
        GB = r.G_at(pt)
        F1 = GB.deta(); F2 = F1.deta()
        J = ci.jets_rho1(GB, F1, F2, ci.ETA)
        urr = J[5]
        out.append(dict(urr.c))
        print("ctx", k, "urr terms", sorted(urr.c.items())[:4], "prec", urr.prec, flush=True)
print("same urr:", out[0] == out[1])
