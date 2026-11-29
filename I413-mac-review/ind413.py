#!/usr/bin/env python3
"""IND413 (coordinator): two weight-8 masters by direct quadrature against #413's closed forms. Usage: ind413.py [--mutate=c4_off]"""
import sys
import mpmath as mp
mp.mp.dps = 45
mut = "--mutate=c4_off" in sys.argv
F = mp.mpf
z3, z5 = mp.zeta(3), mp.zeta(5)
z53 = z3 * z5 - mp.nsum(lambda m: mp.zeta(3, m) / m**5, [1, mp.inf])
print(f"zeta(5,3) = {mp.nstr(z53, 30)}")
lt = lambda t: mp.log(2 * mp.cos(t))
C = lambda t: mp.clsin(2, mp.pi - 2 * t)
M = {"<lt^5 th C>": (lambda t: lt(t)**5 * t * C(t), ("-57803/7257600", "15/8", "75/2", "27/4")),
     "<lt^3 th^3 C>": (lambda t: lt(t)**3 * t**3 * C(t), ("-587/483840", "9/16", "9/4", "9/4"))}
bad = []
for name, (f, cs) in M.items():
    c = [mp.mpf(mp.fraction(*map(int, x.split("/"))) if "/" in x else int(x)) for x in cs]
    if mut:
        c[3] += F(1) / 1000
    cf = mp.pi * (c[0] * mp.pi**8 + c[1] * mp.pi**2 * z3**2 + c[2] * z3 * z5 + c[3] * z53)
    q = mp.quad(f, [0, mp.pi / 3, mp.pi / 2])
    d = abs(q - cf) / abs(cf)
    dig = float(-mp.log10(d)) if d > 0 else 99.0
    ok = dig >= 30
    print(f"[{'pass' if ok else 'FAIL'}] {name}: quadrature {mp.nstr(q, 32)}, closed form {mp.nstr(cf, 32)}, agreement {dig:.1f} digits (bar 30)")
    bad += [] if ok else [name]
print(f"failed {bad}")
sys.exit(1 if bad else 0)
