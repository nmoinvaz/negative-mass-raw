#!/usr/bin/env python3
"""indep_eval_om8.py: the printed closed form of Omega8 (run_07_closed8.log, "Omega8 = ...") evaluated at 55 digits by code that shares with order10.py only mpmath:
the expression is parsed by sympy from the log, zeta(5,3) = sum_{n>=2} n^-5 (zeta(3) - zeta(3, n)) by nsum (order9.mzv2 is not used), and compared with G1.json.
Not one of the declared checks (raw README, A5); the run of record of ID8 is run_07."""
import json
import os
import sympy as sp
from mpmath import mp, mpf, zeta, nsum, inf, pi, log

here = os.path.dirname(os.path.abspath(__file__))
mp.dps = 55
line = next(l for l in open(os.path.join(here, "run_07_closed8.log")) if l.startswith("  Omega8 = "))[len("  Omega8 = "):]
p2, q, z3, z5, z7, z9, z53 = sp.symbols("p2 q z3 z5 z7 z9 z53")
expr = sp.sympify(line, locals=dict(p2=p2, q=q, z3=z3, z5=z5, z7=z7, z9=z9, z53=z53))
z53v = nsum(lambda n: n ** -5 * (zeta(3) - zeta(3, n)), [2, inf])
F = lambda x: sp.Float(str(x), 55)
val = expr.evalf(55, subs={p2: F(pi ** 2), q: F(log(2)), z3: F(zeta(3)), z5: F(zeta(5)), z7: F(zeta(7)), z9: F(zeta(9)), z53: F(z53v)})
for g in ("G1", "G2"):
    ref = mpf(json.load(open(os.path.join(here, f"{g}.json")))[g]["Om8"])
    v = mpf(str(val))
    d = abs(v - ref) / abs(ref)
    print(f"{g}: closed form {mp.nstr(v, 50)} against Omega8 {mp.nstr(ref, 50)}: relative difference {mp.nstr(d, 3)}; terms {len(sp.Add.make_args(sp.expand(expr)))}; zeta(5,3) = {mp.nstr(z53v, 30)}")
    assert d < mpf(10) ** -50
print("ok")
