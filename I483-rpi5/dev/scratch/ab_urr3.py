import sys
sys.path.insert(0, "/home/nathan/Source/negative-mass-i483/notes/warp")
sys.argv = [sys.argv[0], "--mutate=jets-urr"]
import sympy as sp
import conical_closure_ind_k13_rank as r
ci = r.ci
pt = r.POINTS[0]
with r.ci_ctx():
    GB = r.G_at(pt)
    for i in range(3):
        D2 = r.k13.perturbed_det(GB, (2, 0))
        print("call", i, "val", D2.val, "coeff8", sp.sympify(D2.coeff(8)), flush=True)
    G0 = ci.series_input(13)
    print("series_input is G_sym:", G0 is r.G_sym())
