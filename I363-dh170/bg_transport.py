#!/usr/bin/env python3
"""Proposition 3 of choptuik-large-d (CLD): the fast WKB mode e^{-n Phi(x)} on the Proposition 1 background and its
transport equation, derived through a code path of my own.

CLD's solver/largeD_transport_sympy.py differentiates the nonlinear equations in a bookkeeping parameter and divides
by the exponential. This script writes the linearized operators of E1-E4 by hand and replaces d/dx on the perturbation
by d/dx - n Phi', so the two share only the equations E1-E4 (CLD README, hp/src/model.rs) and the ansatz.

With n = D - 2, eps = 1/n, h = sqrt(eps), G = (n-1) c (b-1):
    E1  x c_x          = G
    E2  x b_x          = b (p^2 + m^2) - (n-1) b (b-1)
    E3  x (x-c) p_x + x (mu + w d_th) p = G p - c p + (n/2) c (p + m)
    E4  x (x+c) m_x + x (mu + w d_th) m = -G m + c m - (n/2) c (p + m)
The background (mu = 0) is the Proposition 1 form p = h x F, m = -p + h^3 m3, c = 1 - h^2 F^2 (1-x^2) + h^4 c2,
b = 1 + 2 h^4 x^2 F^2 + h^6 b3 (m3, c2, b3 are left unknown, to show where they enter). The perturbation of a field
e^{mu tau} e^{-n Phi} (...) has p: A + h^2 a1 + h^4 a2, m: B + h^2 b1 + h^4 b2, b: h^3 beta, c: h^3 gamma.

--field=full  keeps delta b, delta c (CLD's Proposition 3: the linearization of E1-E4).
--field=test  sets delta b = delta c = 0 (the test field: E3, E4 on the frozen background).
--mu=0        the time dependence of CLD's check. The default keeps mu symbolic.

Checks (a failing one exits non-zero), see README.md of the raw folder for the declared effect of each mutation:
  R0 background: E1, E2 at O(eps) with c(1) = 1
  R1 leading 2x2 system: the non-zero roots of Phi' are 1/(x(1-x^2))
  R2 leading null vector: B = A (1-x)/(1+x)
  R3 half-integer orders vanish
  R4 delta b, delta c: E1, E2 lowest orders fix (beta, gamma), no lower order forcing
  R5 order-1 combination (1+x) E3 - (1-x) E4: a1, b1 absent, and -2/(1+x) times the transport target
  R6 beta, gamma absent from the order-1 combination
  R7 closed form along characteristics solves the transport equation identically

    python3 bg_transport.py [--field=full|test] [--mu=0] [--mutate=phi|nexp|dcord|gsign|bgc|char] [--cld PATH]
"""
import argparse
import subprocess
import sys
import time

import mpmath
import numpy
import sympy as sp

ap = argparse.ArgumentParser()
ap.add_argument("--field", default="full", choices=["full", "test"])
ap.add_argument("--mu", default=None, help="set mu to this value (default: symbolic)")
ap.add_argument("--mutate", default="")
ap.add_argument("--cld", default="/home/nathan/Source/negative-mass-i363-cld")
args = ap.parse_args()
MUT = set(filter(None, args.mutate.split(",")))
FAILS = []


def say(*a):
    print(*a, flush=True)


def check(name, ok, detail=""):
    say(f"  {name}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        FAILS.append(name)


x = sp.symbols("x", positive=True)
th, w = sp.symbols("theta omega", real=True)
h = sp.symbols("h", positive=True)
mu = sp.symbols("mu", real=True) if args.mu is None else sp.sympify(args.mu)
n = 1 / h**2

F = sp.Function("F")(th)
A, B, a1, b1, a2, b2, be, ga, m3, c2, b3 = (sp.Function(s)(x, th) for s in
                                            "A B a1 b1 a2 b2 beta gamma m3 c2 b3".split())

PP = sp.Symbol("PP")  # stands for Phi'(x) until the orders are collected
Phip = 1 / (x * (1 - x**2))
if "phi" in MUT:
    Phip = 1 / (x * (1 + x**2))
Phi_gap = PP * (1 - h**2) if "nexp" in MUT else PP  # n -> n - 1 in the exponent

# background
p0 = h * x * F
m0 = -h * x * F + h**3 * m3
c0 = 1 - (2 if "bgc" in MUT else 1) * h**2 * F**2 * (1 - x**2) + h**4 * c2
b0 = 1 + 2 * h**4 * x**2 * F**2 + h**6 * b3
G0 = (n - 1) * c0 * (b0 - 1)
gs = -1 if "gsign" in MUT else 1


def Dx(f):
    """d/dx of e^{-n Phi} f, divided by the exponential"""
    return sp.diff(f, x) - n * Phi_gap * f


def Dt(f):
    return mu * f + w * sp.diff(f, th)


dpp = A + h**2 * a1 + h**4 * a2
dmm = B + h**2 * b1 + h**4 * b2
if args.field == "test":
    dbb = dcc = sp.Integer(0)
elif "dcord" in MUT:
    dbb, dcc = h * be, h * ga
else:
    dbb, dcc = h**3 * be, h**3 * ga

dG = (n - 1) * (dcc * (b0 - 1) + c0 * dbb)

# linearized operators, written out by hand
L1 = x * Dx(dcc) - (n - 1) * (dcc * (b0 - 1) + c0 * dbb)
L2 = (x * Dx(dbb) - dbb * (p0**2 + m0**2) - 2 * b0 * (p0 * dpp + m0 * dmm)
      + (n - 1) * dbb * (2 * b0 - 1))
L3 = (x * (x - c0) * Dx(dpp) - x * dcc * sp.diff(p0, x) + x * Dt(dpp)
      - gs * (dG * p0 + G0 * dpp) + dcc * p0 + c0 * dpp - (n / 2) * dcc * (p0 + m0) - (n / 2) * c0 * (dpp + dmm))
L4 = (x * (x + c0) * Dx(dmm) + x * dcc * sp.diff(m0, x) + x * Dt(dmm)
      + gs * (dG * m0 + G0 * dmm) - dcc * m0 - c0 * dmm + (n / 2) * dcc * (p0 + m0) + (n / 2) * c0 * (dpp + dmm))


def orders(expr, shift):
    """coefficients of h^k in expr * h^shift, as {k: coefficient}"""
    e = sp.expand(sp.expand(expr) * h**shift)
    out = {}
    for key, c in sp.collect(e, h, evaluate=False).items():
        k = 0 if key == 1 else key.as_base_exp()[1]
        out[int(k)] = sp.simplify(c.subs(PP, Phip))
    return out


say(f"python {sys.version.split()[0]} sympy {sp.__version__} numpy {numpy.__version__} mpmath {mpmath.__version__}")
cld = subprocess.run(["git", "-C", args.cld, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
say(f"CLD (read only) {args.cld} at {cld}")
say(f"field={args.field} mu={mu} mutate={sorted(MUT)}")
t0 = time.time()

say("\nR0 background, E1 and E2 at O(eps)")
E1b = x * sp.diff(c0, x) - G0
E2b = x * sp.diff(b0, x) - b0 * (p0**2 + m0**2) + (n - 1) * b0 * (b0 - 1)
o1 = orders(E1b, 0)
o2 = orders(E2b, 0)
say(f"  E1 residual by order of h (absent = zero): {({k: v for k, v in sorted(o1.items()) if k <= 4})}")
say(f"  E2 residual by order of h: {({k: v for k, v in sorted(o2.items()) if k <= 4})}")
check("R0 E1 through h^2 and E2 through h^2 are zero", all(sp.simplify(o1.get(k, 0)) == 0 for k in (0, 1, 2))
      and all(sp.simplify(o2.get(k, 0)) == 0 for k in (0, 1, 2)))
check("R0 c(1) = 1", sp.simplify(c0.subs(x, 1) - 1 - h**4 * c2.subs(x, 1)) == 0)

say("\nR1-R2 leading order, h^0 of h^2 E3 and h^2 E4")
O3 = orders(L3, 2)
O4 = orders(L4, 2)
say(f"  orders present in h^2 E3: {sorted(O3)}; in h^2 E4: {sorted(O4)}")
P = sp.symbols("P")  # Phi' unknown
M = sp.Matrix([[sp.diff(O3[0], A), sp.diff(O3[0], B)], [sp.diff(O4[0], A), sp.diff(O4[0], B)]])
# solve for Phi' with the mutation undone: rebuild the leading matrix with symbol P
lead3 = -x * (x - 1) * P * A - sp.Rational(1, 2) * (A + B)
lead4 = -x * (x + 1) * P * B + sp.Rational(1, 2) * (A + B)
det = sp.factor(sp.Matrix([[sp.diff(lead3, A), sp.diff(lead3, B)], [sp.diff(lead4, A), sp.diff(lead4, B)]]).det())
roots = sp.solve(det, P)
say(f"  determinant in P = Phi': {det}; roots {roots}")
check("R1 roots are 0 and 1/(x(1-x^2))", set(sp.simplify(r) for r in roots) == {0, sp.simplify(1 / (x * (1 - x**2)))})
detm = sp.simplify(M.det())
say(f"  determinant of the leading matrix actually used: {detm}")
check("R1 the leading matrix used is singular", detm == 0)
sol = sp.solve([O3[0], O4[0]], [B], dict=True)
Bsol = sol[0][B] if sol else None
say(f"  leading null vector: B = {Bsol}")
check("R2 B = A (1-x)/(1+x)", Bsol is not None and sp.simplify(Bsol - A * (1 - x) / (1 + x)) == 0)

say("\nR3 half-integer orders of h^2 E3, h^2 E4")
odd3 = {k: v for k, v in O3.items() if k % 2 == 1 and k <= 3}
odd4 = {k: v for k, v in O4.items() if k % 2 == 1 and k <= 3}
say(f"  odd orders E3: {odd3}; E4: {odd4}")
check("R3 odd orders vanish", all(sp.simplify(v) == 0 for v in list(odd3.values()) + list(odd4.values())))

if args.field == "full":
    say("\nR4 delta b, delta c leading orders (E1, E2)")
    L1o = orders(L1, -1)
    L2o = orders(L2, -1)
    say(f"  E1 lowest orders {{k: coefficient}}: {({k: v for k, v in L1o.items() if k <= 1})}")
    say(f"  E2 lowest orders: {({k: v for k, v in L2o.items() if k <= 1})}")
    lo = min(L1o)
    lo2 = min(L2o)
    bsol = sp.solve(L2o[lo2].subs(B, A * (1 - x) / (1 + x)), be)
    gsol = sp.solve(L1o[lo].subs(be, bsol[0]), ga) if bsol else []
    say(f"  lowest orders at h^{lo + 1} (E1), h^{lo2 + 1} (E2); beta = {bsol}, gamma = {gsol}")
    check("R4 E1, E2 start at the order of delta b, delta c (h^3 relative, no lower forcing)", lo == 0 and lo2 == 0,
          f"(lowest shifted orders {lo}, {lo2})")
    check("R4 beta and gamma are fixed", len(bsol) == 1 and len(gsol) == 1)

say("\nR5 order-1 combination (1+x) E3 - (1-x) E4 at h^2")
S1 = sp.expand((1 + x) * O3.get(2, 0) - (1 - x) * O4.get(2, 0))
S1 = sp.simplify(S1.subs(B, A * (1 - x) / (1 + x)).doit())
dep = {s: S1.has(s) for s in (a1, b1, be, ga, m3, c2, b3)}
say(f"  depends on a1, b1, beta, gamma, m3, c2, b3: {dep}")
check("R5 a1 and b1 absent", not S1.has(a1) and not S1.has(b1))
# the transport target with mu: x(1-x^2) A_x - 2 x^2 (mu A + w A_th) - (1 + x - 2 x^2 F^2) A
target = (x * (1 - x**2) * sp.diff(A, x) - 2 * x**2 * (mu * A + w * sp.diff(A, th))
          - (1 + x - 2 * x**2 * F**2) * A)
ratio = sp.simplify(S1 / target)
say(f"  combination / target = {ratio}")
check("R5 combination = -2/(1+x) * target", sp.simplify(ratio + 2 / (1 + x)) == 0)
check("R5 background corrections m3, c2, b3 absent", not (S1.has(m3) or S1.has(c2) or S1.has(b3)))
if args.field == "full":
    check("R6 beta, gamma absent", not (S1.has(be) or S1.has(ga)))
    # where they first appear
    S2 = sp.expand((1 + x) * O3.get(4, 0) - (1 - x) * O4.get(4, 0))
    say(f"  beta, gamma first appear at h^4 of the combination: {S2.has(be) or S2.has(ga)}")

say("\nR7 closed form along characteristics")
t = sp.symbols("t", positive=True)
th0 = sp.Symbol("theta0", real=True)
Phi_x = sp.log(x) - sp.log(1 - x**2) / 2
sgn = 1 if "char" in MUT else -1
# R7a: the transport operator is x(1-x^2) d/dx along theta = theta0 + w ln(1-x^2), on x^a e^{k theta} (a, k symbolic)
aa, kk = sp.symbols("a k")
Ag = x**aa * sp.exp(kk * th)
curve = th0 + w * sp.log(1 - x**2)
along = x * (1 - x**2) * sp.diff(Ag.subs(th, curve), x)
opAg = (x * (1 - x**2) * sp.diff(Ag, x) - 2 * w * x**2 * sp.diff(Ag, th)).subs(th, curve)
r7a = sp.simplify(along - opAg)
say(f"  R7a chain-rule residual on x^a e^(k theta): {r7a}")
check("R7a transport operator = x(1-x^2) d/dx on characteristics", r7a == 0)
# R7b: the closed form solves the ODE along the curve for any F(theta0 + w ln(1-x^2))^2
Q = sp.Function("Q")(x)
Ft2 = sp.Function("Ft2")(x)
Atil = x / (1 - x) * (1 - x**2)**(-mu) * sp.exp(-Q)
r7b = x * (1 - x**2) * sp.diff(Atil, x) - 2 * x**2 * mu * Atil - (1 + x - 2 * x**2 * Ft2) * Atil
r7b = sp.simplify(sp.powsimp(sp.expand((r7b / Atil).subs(sp.Derivative(Q, x), 2 * x * Ft2 / (1 - x**2))), force=True))
say(f"  R7b ODE residual with Q' = 2 x F^2/(1-x^2): {r7b}")
check("R7b closed form solves the characteristic ODE", r7b == 0)
# R7c: numerical, the PDE at the closed form with a chosen F, A0
mpmath.mp.dps = 30
Fn = lambda q: 1 + mpmath.mpf("0.3") * mpmath.cos(q) + mpmath.mpf("0.2") * mpmath.sin(2 * q)
A0n = lambda q: 1 + mpmath.mpf("0.5") * mpmath.cos(q)
wn, mun = mpmath.mpf("3.82"), mpmath.mpf("0.37")


def Anum(xx, tt):
    t0 = tt + sgn * wn * mpmath.log(1 - xx**2)
    Jn = mpmath.quad(lambda s: 2 * s * Fn(t0 + wn * mpmath.log(1 - s**2))**2 / (1 - s**2), [0, xx])
    return A0n(t0) * xx / (1 - xx) * (1 - xx**2)**(-mun) * mpmath.exp(-Jn)


import random
random.seed(363)
worst = 0
for _ in range(4):
    xx, tt = mpmath.mpf(random.uniform(0.2, 0.8)), mpmath.mpf(random.uniform(0, 6))
    Ax = mpmath.diff(lambda q: Anum(q, tt), xx)
    At = mpmath.diff(lambda q: Anum(xx, q), tt)
    Av = Anum(xx, tt)
    res = xx * (1 - xx**2) * Ax - 2 * xx**2 * (mun * Av + wn * At) - (1 + xx - 2 * xx**2 * Fn(tt)**2) * Av
    worst = max(worst, abs(res / Av))
say(f"  R7c worst |residual / A| over 4 points: {mpmath.nstr(worst, 3)}")
check("R7c closed form solves the PDE numerically (< 1e-18)", worst < mpmath.mpf("1e-18"))
say(f"  e^(-n Phi) at x = 1/sqrt(2): {sp.simplify(sp.exp(-sp.Symbol('n') * Phi_x.subs(x, 1 / sp.sqrt(2))))}")

say(f"\nelapsed {time.time() - t0:.1f} s; failed: {FAILS if FAILS else 'none'}")
sys.exit(1 if FAILS else 0)
