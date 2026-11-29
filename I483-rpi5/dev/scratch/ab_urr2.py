import sys
sys.path.insert(0, "/home/nathan/Source/negative-mass-i483/notes/warp")
sys.argv = [sys.argv[0], "--mutate=jets-urr"]
import sympy as sp
import conical_closure_ind_k13_rank as r
ci = r.ci
pt = r.POINTS[0]
print("ci.MUT outside", ci.MUT, "r.MUT", r.MUT)
with r.ci_ctx():
    print("ci.MUT inside", ci.MUT)
    GA = r.G_sym(); GB = r.G_at(pt)
    for name, G in (("A", GA), ("B", GB)):
        e, _ = ci.eval_block(G)
        d = ci.det_ser(e)
        print(name, "unperturbed val", d.val, "coeff8", sp.sympify(d.coeff(8)))
        D2 = r.k13.perturbed_det(G, (2, 0))
        print(name, "perturbed val", D2.val, "coeff8", sp.sympify(D2.coeff(8)))
    print("A coeff8 at pt", sp.sympify(r.k13.perturbed_det(GA, (2,0)).coeff(8)).subs({r.SF: pt[0], r.SC: pt[1]}))
print("rows_B direct", r.rows_B(2, pt)[0][0][0], "rows_A", r.rows_A(2)[0][0][0].subs({r.SF: pt[0]}))
