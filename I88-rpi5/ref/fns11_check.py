#!/usr/bin/env python
"""Scratch check for #76: [FNS11] Eq. 2.1 against the 4-to-2 reduction of frank_loss.md section 2.

Run: python fns11_check.py            every check, exits 1 if one fails
     python fns11_check.py --mutate=M one mutation (must exit 1)
     python fns11_check.py --controls every mutation beside the unmutated run (exits 1 unless all fire)
Mutations: sigma, chisign, conj, frame, conf, trk, g0block, lower
"""
import subprocess
import sys

import sympy as sp

MUTS = ["sigma", "chisign", "conj", "frame", "conf", "trk", "g0block", "lower"]
mut = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
if mut is not None and mut not in MUTS:
    sys.exit(f"unknown mutation {mut}")


TARGETS = {
    "sigma": ["fns11_3_1_is_sigmabar_grad", "fns11_3_1_paper_solution"],
    "chisign": ["pauli_form_equiv"],
    "conj": ["conjugation_exchanges_blocks"],
    "frame": ["bent_plane_eq21"],
    "conf": ["conformal_law"],
    "trk": ["K_is_sym_grad_beta", "chiF_equals_minus_trK"],
    "g0block": ["reduction_4_to_2"],
    "lower": ["spin_vector_lowering"],
}
if "--controls" in sys.argv:
    base = subprocess.run([sys.executable, __file__], capture_output=True, text=True)
    ok_all = base.returncode == 0
    print(f"unmutated: exit {base.returncode}")
    for m in MUTS:
        r = subprocess.run([sys.executable, __file__, f"--mutate={m}"], capture_output=True, text=True)
        failed = [ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith("FAIL")]
        fired = r.returncode == 1 and all(t in failed for t in TARGETS[m])
        ok_all &= fired
        print(f"{'FIRED' if fired else 'MISSED'}  --mutate={m}  exit {r.returncode}  fails: {', '.join(failed) or '-'}")
    sys.exit(0 if ok_all else 1)

I = sp.I
x, y, z = sp.symbols("x y z", real=True)
X = (x, y, z)
s1 = sp.Matrix([[0, 1], [1, 0]])
s2 = sp.Matrix([[0, -I], [I, 0]])
s3 = sp.Matrix([[1, 0], [0, -1]])
sig = [s1, s2, s3]
sigT = [m.T for m in sig]  # (sx, -sy, sz)
Z2 = sp.zeros(2, 2)
results = []


def rec(name, ok, note=""):
    results.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def zero(e):
    e = sp.Matrix(e) if not isinstance(e, sp.MatrixBase) else e
    return all(sp.simplify(sp.expand(c)) == 0 for c in e)


def pdot(mats, f):
    """sum_j mats[j] d_j f for a column f"""
    out = sp.zeros(f.rows, 1)
    for m, xj in zip(mats, X):
        out += m * f.diff(xj)
    return out


lam = sp.Matrix([sp.Function("l0", complex=True)(*X), sp.Function("l1", complex=True)(*X)])
chiF = sp.Function("chiF", real=True)(*X)
tau = sp.Function("tau", real=True)(*X)

# ---------------------------------------------------------------------------------------------
# 1. [FNS11] Eq. (3.1), as printed, is sigma-bar . grad (sigma-bar = (sx, -sy, sz)), up to sign,
#    and the paper's own explicit solution solves it (planted truth from the paper).
A, B, C, D = sp.symbols("A B C D")
l0 = -(A + B) * z**2 + A * x**2 + B * y**2 - C
l1 = 2 * z * (A * x - I * B * y) - D
sol = sp.Matrix([l0, l1])
mats = sig if mut == "sigma" else sigT
eq1 = lambda f: f[0].diff(z) + f[1].diff(x) + I * f[1].diff(y)
eq2 = lambda f: f[1].diff(z) - f[0].diff(x) + I * f[0].diff(y)
ident = pdot(mats, lam) - sp.Matrix([eq1(lam), -eq2(lam)])
rec("fns11_3_1_is_sigmabar_grad", zero(ident), "(3.1) rows = (sigma-bar.grad lam)_0 and -(...)_1")
rec("fns11_3_1_paper_solution", zero(pdot(mats, sol)), "the paper's solution solves sigma-bar.grad lam = 0")

# ---------------------------------------------------------------------------------------------
# 2. Eq. 2.1 in Pauli form: sigma-bar.grad lam + (1/2) chiF lam = 0.  psi = sigma_y lam then
#    obeys sigma.grad psi = (1/2) chiF psi.
c = -sp.Rational(1, 2) if mut == "chisign" else sp.Rational(1, 2)
psiF = s2 * lam
lhs = s2 * (pdot(sigT, lam) + c * chiF * lam)
rhs = -(pdot(sig, psiF) - sp.Rational(1, 2) * chiF * psiF)
rec("pauli_form_equiv", zero(lhs - rhs), "sigma_y (sbar.grad + chiF/2) lam = -(sigma.grad - chiF/2) sigma_y lam")

# ---------------------------------------------------------------------------------------------
# 3. Charge conjugation C psi = i sigma_y conj(psi) exchanges the two blocks of section 2.
psi = sp.Matrix([sp.Function("p0", complex=True)(*X), sp.Function("p1", complex=True)(*X)])
Cpsi = (I * s2 * psi) if mut == "conj" else (I * s2 * psi.conjugate())
E = lambda f, t: pdot(sig, f) - sp.Rational(1, 2) * t * f  # block with -t/2 coefficient
# E(Cpsi, -tau) = sigma.grad Cpsi + tau/2 Cpsi should be  -i sigma_y conj( sigma.grad psi - tau/2 psi )
lhs = pdot(sig, Cpsi) + sp.Rational(1, 2) * tau * Cpsi
rhs = -I * s2 * (pdot(sig, psi) - sp.Rational(1, 2) * tau * psi).conjugate()
rec("conjugation_exchanges_blocks", zero(lhs - rhs), "block(+tau)(psi) = 0 => block(-tau)(C psi) = 0")

# ---------------------------------------------------------------------------------------------
# 4. The 4x4 operator of the notes splits into the same two blocks (as frank_loss.py `reduction`).
g0 = I * sp.diag(1, 1, -1, -1)
if mut == "g0block":
    g0 = I * sp.diag(1, 1, 1, 1)  # lower block of gamma^0 flipped
gam = [sp.Matrix(sp.BlockMatrix([[Z2, m], [m, Z2]])) for m in sig]
a = sp.Matrix([sp.Function("a0", complex=True)(*X), sp.Function("a1", complex=True)(*X)])
b = sp.Matrix([sp.Function("b0", complex=True)(*X), sp.Function("b1", complex=True)(*X)])
eps = sp.Matrix.vstack(a, b)
Dt = sum((gam[j] * eps.diff(X[j]) for j in range(3)), sp.zeros(4, 1)) + sp.Rational(1, 2) * tau * g0 * eps
u, w = Dt[:2, :], Dt[2:, :]
p, q = a + I * b, a - I * b
r1 = pdot(sig, p) - sp.Rational(1, 2) * tau * p
r2 = pdot(sig, q) + sp.Rational(1, 2) * tau * q
rec("reduction_4_to_2", zero(sp.Matrix.vstack(w + I * u - r1, w - I * u - r2)),
    "w+iu = (sigma.grad - tau/2) psi, w-iu = (sigma.grad + tau/2) chi")

# ---------------------------------------------------------------------------------------------
# 5. Spin-vector map used for the t- and D-terms of Eq. 2.1 (Penrose-Rindler 3.1.20, recalled,
#    unverified): V^{AA'} = (V0 + V^i sbar_i)/sqrt2, eps_{01} = 1, lowering gives
#    V_{AA'} = (V_0 + V_i sigma_i)/sqrt2 with V_i = -V^i, and t_{AA'} = 1/sqrt2.
V0, V1, V2, V3 = sp.symbols("V0 V1 V2 V3", real=True)
Vup = (V0 * sp.eye(2) + V1 * sigT[0] + V2 * sigT[1] + V3 * sigT[2]) / sp.sqrt(2)
epsm = sp.Matrix([[0, 1], [-1, 0]])
eps_lo = epsm.T if mut == "lower" else epsm
Vlow = epsm.T * Vup * eps_lo  # V_{AA'} = eps_{BA} eps_{B'A'} V^{BB'}
Vlow_expected = (V0 * sp.eye(2) - V1 * sig[0] - V2 * sig[1] - V3 * sig[2]) / sp.sqrt(2)
rec("spin_vector_lowering", zero(Vlow - Vlow_expected), "V_{AA'} = (V_0 + V_i sigma_i)/sqrt2, V_i = -V^i")
rec("spin_vector_norm", sp.simplify(2 * Vup.det() - (V0**2 - V1**2 - V2**2 - V3**2)) == 0,
    "V_a V^a = 2 det V^{AA'}")

# ---------------------------------------------------------------------------------------------
# 6. Bent plane in Minkowski space (signature +---): the slice (T(s), X(s)) x R^2 with
#    T' = sinh(eta), X' = cosh(eta) is intrinsically flat with chi_F = +eta'.  A constant 4D
#    spinor lam0 has components L^{-1} lam0 in the boosted frame, L = exp(eta sigma_x / 2),
#    and must satisfy Eq. 2.1: sigma_x d_s lam' + (1/2) chi_F lam' = 0.
s = sp.symbols("s", real=True)
eta = sp.Function("eta", real=True)(s)
L = sp.cosh(eta / 2) * sp.eye(2) + sp.sinh(eta / 2) * s1  # exp(eta sigma_x / 2)
tmat = L * (sp.eye(2) / sp.sqrt(2)) * L.H  # active boost of t^{AA'} = 1/sqrt2
t_expected = (sp.cosh(eta) * sp.eye(2) + sp.sinh(eta) * s1) / sp.sqrt(2)  # t = (cosh, sinh, 0, 0)
rec("boost_generator", zero((tmat - t_expected).applyfunc(lambda e: e.rewrite(sp.exp))),
    "L t L^dagger is the unit normal (cosh eta, sinh eta)")
tv = sp.Matrix([sp.cosh(eta), sp.sinh(eta)])  # (t, x) components of the normal
ev = sp.Matrix([sp.sinh(eta), sp.cosh(eta)])  # unit tangent d/ds of the curve
g2 = lambda p_, q_: p_[0] * q_[0] - p_[1] * q_[1]  # signature + - in the (t, x) plane
geom_ok = sp.simplify(g2(tv, ev)) == 0 and sp.simplify(g2(ev, ev) + 1) == 0 and sp.simplify(g2(tv, tv) - 1) == 0
rec("bent_plane_frame", geom_ok, "t.e = 0, e.e = -1, t.t = 1")
# chi_11 = g(nabla_e t, e), h^{11} = -1, so chi_F = -chi_11
chiF_bent = sp.simplify(-g2(tv.diff(s), ev))
rec("bent_plane_chiF", sp.simplify(chiF_bent - eta.diff(s)) == 0, "chi_F = h^{ab} P grad t = +eta'")
lam0 = sp.Matrix(sp.symbols("m0 m1"))
lamp = (L * lam0) if mut == "frame" else (L.inv() * lam0)
res = (s1 * lamp.diff(s) + sp.Rational(1, 2) * chiF_bent * lamp).applyfunc(lambda e: e.rewrite(sp.exp))
rec("bent_plane_eq21", zero(res), "constant 4D spinor solves Eq. 2.1 with +chi_F/2 and chi_F = +div t")

# ---------------------------------------------------------------------------------------------
# 7. [FNS11]'s conformal law (below Eq. 2.2): chi_ab -> Omega chi_ab + t^e d_e(Omega) h_ab,
#    which fixes chi_ab = +P P grad t.  Checked on spatially flat FRW with a generic Omega.
tt, xx, yy, zz = sp.symbols("tt xx yy zz", real=True)
co = [tt, xx, yy, zz]
aF = sp.Function("aF", positive=True)(tt)
Om = sp.Function("Om", positive=True)(*co)


def chi_ab(g, tlow, sgn):
    gi = g.inv()
    tup = gi * tlow
    Gam = lambda k, i, j: sum(gi[k, m] * (g[m, i].diff(co[j]) + g[m, j].diff(co[i]) - g[i, j].diff(co[m]))
                              for m in range(4)) / 2
    nab = sp.Matrix(4, 4, lambda c_, d: tlow[d].diff(co[c_]) - sum(Gam(e, c_, d) * tlow[e] for e in range(4)))
    P = sp.Matrix(4, 4, lambda c_, a_: (1 if c_ == a_ else 0) - tlow[a_] * tup[c_])  # P^c_a
    return sgn * (P.T * nab * P)


g0m = sp.diag(1, -aF**2, -aF**2, -aF**2)
t0 = sp.Matrix([1, 0, 0, 0])
sgn = -1 if mut == "conf" else 1
chi0 = chi_ab(g0m, t0, sgn)
h0 = g0m - t0 * t0.T
gh = Om**2 * g0m
chih = chi_ab(gh, Om * t0, sgn)
law = chih - (Om * chi0 + Om.diff(tt) * h0)
rec("conformal_law", zero(law), "chi_ab = +P P grad t reproduces chi^_ab = Omega chi_ab + t^e d_e Omega h_ab")
trace0 = sp.simplify(sum((g0m.inv() - t0 * t0.T)[i, j] * chi0[i, j] for i in range(4) for j in range(4)))
rec("chi_expanding", sp.simplify(trace0 - 3 * aF.diff(tt) / aF) == 0, "FRW: chi_F = +3 a'/a = div t > 0")

# ---------------------------------------------------------------------------------------------
# 8. chi_F = div t = -tr K for the notes' K_ij = -g(nabla_{e_i} n, e_j), lapse 1, flat g_ij, shift beta.
t_, x1, x2, x3 = sp.symbols("t_ x1 x2 x3", real=True)
cc = [t_, x1, x2, x3]
beta = [sp.Function(f"beta{i}", real=True)(*cc) for i in (1, 2, 3)]
gm = sp.zeros(4, 4)
gm[0, 0] = -1 + sum(bb**2 for bb in beta)
for i in range(3):
    gm[0, i + 1] = gm[i + 1, 0] = beta[i]
    gm[i + 1, i + 1] = 1
gmi = sp.simplify(gm.inv())
nup = sp.Matrix([1] + [-bb for bb in beta])
nlow = sp.simplify(gm * nup)
Gm = lambda k, i, j: sum(gmi[k, m] * (gm[m, i].diff(cc[j]) + gm[m, j].diff(cc[i]) - gm[i, j].diff(cc[m]))
                         for m in range(4)) / 2
Ksgn = 1 if mut == "trk" else -1
K = sp.Matrix(3, 3, lambda i, j: Ksgn * (nlow[j + 1].diff(cc[i + 1]) - sum(Gm(e, i + 1, j + 1) * nlow[e] for e in range(4))))
trK = sp.simplify(K.trace())
divn = sp.simplify(sum(nup[a_].diff(cc[a_]) for a_ in range(4)))  # sqrt(-g) = 1
rec("K_is_sym_grad_beta", zero(K - sp.Matrix(3, 3, lambda i, j: (beta[j].diff(cc[i + 1]) + beta[i].diff(cc[j + 1])) / 2)),
    "K_ij = (d_i beta_j + d_j beta_i)/2, as mass_bounds.md Conventions")
rec("chiF_equals_minus_trK", sp.simplify(divn + trK) == 0, "div n = -tr K, so chi_F = -tr K")

print()
bad = [n for n, ok in results if not ok]
print(f"{len(results) - len(bad)}/{len(results)} checks pass" + (f", failed: {', '.join(bad)}" if bad else ""))
sys.exit(1 if bad else 0)
