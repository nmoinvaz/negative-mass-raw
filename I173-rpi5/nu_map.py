#!/usr/bin/env python3
"""Derived map between [GGS09c]'s (gamma_1 = 0, nu, beta) and [BGKKN25]'s (M/r_T, omega_I r_T). Derived here, not printed in
either paper. Usage: python3 -I nu_map.py [--mutate=NAME]. Exit 0 if every check passes, 1 otherwise.

Setting b = 1, gamma_0 = 0, gamma_1 = 0, Lambda = i nu ([GGS09c] Eqs. for e^{2d}, r, c_x, m_{+inf}):
  e^{d} = 1/cos(nu y), r = cos(nu y)/cos(y) (so r_T = r(0) = B = 1), M = m_{+inf} = nu sin(nu pi/2) r_T,
  asymptotic time T = t/cos(nu pi/2), so a mode e^{beta t} has omega_I r_T = beta cos(nu pi/2) with t the throat proper time.
"""
import math, sys

MUT = None
for a in sys.argv[1:]:
    if a.startswith("--mutate="):
        MUT = a.split("=", 1)[1]
    else:
        sys.exit("usage: nu_map.py [--mutate=mass|time|inverse|c]")


def mass_over_rT(nu):  # closed form
    return nu * (math.cos if MUT == "mass" else math.sin)(nu * math.pi / 2)


def omega_I_rT(beta, nu):  # closed form
    return beta * (math.sin if MUT == "time" else math.cos)(nu * math.pi / 2)


def nu_of_mass(M):  # inverse of the monotone map nu -> nu sin(nu pi/2) on [0, 1)
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if mass_over_rT(mid) < M:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2 + (1e-3 if MUT == "inverse" else 0.0)


def mass_numeric(nu, eps=1e-8):
    # Misner-Sharp mass m = (r/2)[1 - (x^2+b^2) c_x^2] at y = pi/2 - eps, from c_x = b/(x^2+b^2) [tan y - nu tan(nu y)].
    # (x^2+b^2) c_x^2 = s^2, s = sin y - nu cos y tan(nu y); 1 - s^2 = (1-s)(1+s), 1 - sin y = 2 sin^2(eps/2) avoids cancellation.
    y = math.pi / 2 - eps
    cy, sy = math.sin(eps), math.cos(eps)  # cos y, sin y
    r = math.cos(nu * y) / cy
    one_minus_s = 2 * math.sin(eps / 2) ** 2 + nu * cy * math.tan(nu * y)
    s = 1 - one_minus_s
    return r / 2 * one_minus_s * (1 + s)


fails = 0


def check(name, ok, msg):
    global fails
    print(("PASS " if ok else "FAIL ") + name + " " + msg)
    fails += 0 if ok else 1


# N1 closed-form mass against the mass function evaluated near y = pi/2 (independent of the closed form).
for nu in (0.2, 0.44, 0.55, 0.9):
    cf, nm = mass_over_rT(nu), mass_numeric(nu)
    check("N1", abs(cf - nm) < 1e-6, "nu=%.2f closed %.12f numeric %.12f" % (nu, cf, nm))

# N2 uncharged anchor: BGKKN25 tau_0 = 28 us at r_T = 10 km; omega_I r_T = (r_T/c)/tau_0, versus [GGS09c] beta(nu=0) ~ 1.2.
r_over_c_us = 10e3 / 299792458.0 * 1e6
anchor = r_over_c_us / 28.0
check("N2", abs(anchor - 1.2) < 0.02 and abs(omega_I_rT(1.2, 0.0) - 1.2) < 1e-12, "r_T/c = %.3f us, (r_T/c)/tau_0 = %.4f, beta(0) ~ 1.2" % (r_over_c_us, anchor))

# N3 the values quoted in the closing comment.
vals = {"M(nu=0.55)": (mass_over_rT(0.55), 0.418), "M(nu=0.9)": (mass_over_rT(0.9), 0.889), "M(nu=0.44)": (mass_over_rT(0.44), 0.280),
        "omega_I(nu=0.9,beta=0.25)": (omega_I_rT(0.25, 0.9), 0.039)}
for k, (got, want) in vals.items():
    check("N3", abs(got - want) < 6e-4, "%s = %.4f (quoted %.3f)" % (k, got, want))

# N4 inverse: M/r_T = 0.28 (read by eye from BGKKN25 Fig. 3) corresponds to nu ~ 0.44.
nb = nu_of_mass(0.28)
check("N4", abs(nb - 0.44) < 2e-3, "nu(M/r_T = 0.28) = %.4f" % nb)
check("N4", abs(mass_over_rT(nu_of_mass(0.5)) - 0.5) < 1e-9, "round trip M = 0.5 -> nu = %.6f" % nu_of_mass(0.5))

# N5 [BGKKN25] Fig. 3 (gamma_1 = 0): the two imaginary branches merge at M/r_T ~ 0.28, omega_I r_T ~ 0.42 (read by eye). The same point
# in [GGS09c]'s variable is beta = omega_I r_T / cos(nu pi/2) at nu = nu(0.28); [GGS09c] Fig. 1 left shows omega leaving 0 at beta ~ 0.55 (by eye).
beta_merge = 0.42 / math.cos(nu_of_mass(0.28) * math.pi / 2) if MUT != "time" else 0.42 / math.sin(nu_of_mass(0.28) * math.pi / 2)
check("N5", abs(beta_merge - 0.545) < 0.01, "beta at BGKKN25 merge = %.4f (GGS Fig. 1 onset ~ 0.55, both read by eye)" % beta_merge)

print("RESULT %d failed" % fails)
sys.exit(1 if fails else 0)
