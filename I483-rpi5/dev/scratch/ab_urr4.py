import sys
sys.path.insert(0, "/home/nathan/Source/negative-mass-i483/notes/warp")
sys.argv = [sys.argv[0], "--mutate=jets-urr"]
import sympy as sp
import conical_closure_ind_k13_rank as r
ci = r.ci
pt = r.POINTS[0]
print("modules same:", ci is sys.modules["conical_closure_ind"], r.k13.ci is ci)
for k in range(3):
    with r.ci_ctx():
        print("ctx", k, "MUT", ci.MUT, "jets_rho1(1,2,3,4)[5] =", ci.jets_rho1(1, 2, 3, 4)[5], flush=True)
        GB = r.G_at(pt)
        D2 = r.k13.perturbed_det(GB, (2, 0))
        print("   coeff8", sp.sympify(D2.coeff(8)), flush=True)
