#!/usr/bin/env python3
"""Own check of #377's four weight-7 masters (README.md). Imports nothing from the repository."""
import sys
import mpmath as mp
MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
mp.mp.dps = 34
z3, z5, z7, pi = mp.zeta(3), mp.zeta(5), mp.zeta(7), mp.pi
lt = lambda t: mp.log(2 * mp.cos(t))                        # noqa: E731
C = lambda t: mp.clsin(2, pi - 2 * t)                       # noqa: E731
D3 = lambda t: mp.clcos(3, pi - 2 * t) + 3 * z3 / 4         # noqa: E731
K2 = lambda t: mp.quad(lambda u: lt(u) ** 2, [0, t])        # noqa: E731
CO = {"<lt^4 D3>": ((-43, 48, 7560), 384), "<lt^4 th C>": ((-43, -20, 5400), 320),
      "<lt^3 th K2>": ((-16, 48, 837), 384), "<lt^2 C K2>": ((-19, 120, 1050), 960)}
INT = {"<lt^4 D3>": lambda t: lt(t) ** 4 * D3(t), "<lt^4 th C>": lambda t: lt(t) ** 4 * t * C(t),
       "<lt^3 th K2>": lambda t: lt(t) ** 3 * t * K2(t), "<lt^2 C K2>": lambda t: lt(t) ** 2 * C(t) * K2(t)}
fails = []
for name, ((a, b, c), d) in CO.items():
    c7 = mp.mpf(c) * (mp.mpf("1.001") if MUT == "z7_scale" else 1)
    closed = pi * (a * pi ** 4 * z3 + b * pi ** 2 * z5 + c7 * z7) / d
    quad = mp.re(mp.quad(INT[name], [0, pi / 4, pi / 2]))
    rel = abs(closed - quad) / abs(quad)
    ok = rel <= mp.mpf("1e-25")
    print(f"{name}: closed {mp.nstr(closed, 30)}, quadrature {mp.nstr(quad, 30)}, relative {mp.nstr(rel, 3)}: IND {'pass' if ok else 'FAIL'}", flush=True)
    fails += [name] * (not ok)
print(f"failed {fails}; mutation {MUT}")
sys.exit(1 if fails else 0)
