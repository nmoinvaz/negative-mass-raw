import sys, os
sys.path.insert(0, os.environ["NR"])
import numpy as np
import compact_polar_branch520 as B
CP, F = B.CP, B.F
B.STATE.update(method="ray", mutate=None)
al, s0 = 1.0125, complex(2.5e-4, 0.331)
F.ensure_star(al)
st, ac = CP.make_star(F.spec_of(al, None), 1e-10)
ref = B.problem(st, 2, rtol=CP.RTOL, phi_cut=CP.PHICUT)
pts = [s0, s0 + 1e-3]
dr = [ref.D(s) for s in pts]
print("ref |D| %.5e %.5e   |dD/ds| ~ %.3e" % (abs(dr[0]), abs(dr[1]), abs(dr[1] - dr[0]) / 1e-3))
for name, kw in (("nsc 1", dict(nsc=1.0)), ("nsc 0.5", dict(nsc=0.5)), ("nsc 0.25", dict(nsc=0.25)), ("wrongpair nsc 4", dict(nsc=4.0, wrongpair=True))):
    P = B.problem(st, 2, rtol=CP.RTOL, phi_cut=CP.PHICUT, **kw)
    d = [P.D(s) for s in pts]
    print("%-16s |D| %.5e %.5e   |D| ratio %.5f %.5f   |dD| %.3e %.3e" % (name, abs(d[0]), abs(d[1]), abs(d[0]) / abs(dr[0]), abs(d[1]) / abs(dr[1]), abs(abs(d[0]) - abs(dr[0])), abs(abs(d[1]) - abs(dr[1]))), flush=True)
