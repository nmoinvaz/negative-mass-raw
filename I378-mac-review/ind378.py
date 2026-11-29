#!/usr/bin/env python3
"""Independent check of two of #378's free weight-8 masters (README.md). Imports nothing from the repository."""
import sys
import mpmath as mp
MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
mp.mp.dps = 34
z3, z5 = mp.zeta(3), mp.zeta(5)
z53 = mp.nsum(lambda n: (z3 - mp.zeta(3, n)) / n ** 5, [1, mp.inf])
print(f"zeta(5,3) = {mp.nstr(z53, 30)} (literature 0.037707672984847544011...): {mp.nstr(z53, 20) == '0.037707672984847544011'}")
lt = lambda t: mp.log(2 * mp.cos(t))                    # noqa: E731
C = lambda t: mp.clsin(2, mp.pi - 2 * t)                # noqa: E731
K2 = lambda t: mp.quad(lambda u: lt(u) ** 2, [0, t])    # noqa: E731
CO = {"<lt^3 C K2>": ((-21821, 7257600), (27, 64), (285, 16), (81, 16)),
      "<lt^4 th K2>": ((-42937, 18144000), (15, 32), (141, 8), (81, 20))}
INT = {"<lt^3 C K2>": lambda t: lt(t) ** 3 * C(t) * K2(t), "<lt^4 th K2>": lambda t: lt(t) ** 4 * t * K2(t)}
fails = []
for name, cs in CO.items():
    c = [mp.mpf(a) / b for a, b in cs]
    if MUT == "c4_sign":
        c[3] = -c[3]
    closed = mp.pi * (c[0] * mp.pi ** 8 + c[1] * mp.pi ** 2 * z3 ** 2 + c[2] * z3 * z5 + c[3] * z53)
    quad = mp.quad(INT[name], [0, mp.pi / 4, mp.pi / 2])
    rel = abs(closed - quad) / abs(quad)
    ok = rel <= mp.mpf("1e-25")
    print(f"{name}: closed {mp.nstr(closed, 30)}, quadrature {mp.nstr(quad, 30)}, relative difference {mp.nstr(rel, 3)}: IND {'pass' if ok else 'FAIL'}", flush=True)
    fails += [name] * (not ok)
print(f"failed {fails}; mutation {MUT}")
sys.exit(1 if fails else 0)
