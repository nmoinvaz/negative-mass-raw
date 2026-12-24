#!/usr/bin/env python3
"""Evolution of an M-AdS wormhole along its growing radial mode (#244): #217's double-null kernel and potential (evolve.py, evolve_potential.py, dn.py,
all imported unchanged) on a strip that ends at a timelike boundary line at a finite tortoise coordinate (the AdS end, cut off at rho_b < 0).
Design, derivation and results: evolve_mads.md.

    evolve_mads.py check [--only=ID,ID] [--mutate=NAME]      the code checks (geometry, static member, boundary planted cases, growth rate, shape, series oracle)
    evolve_mads.py job --c=C --h=H [--rho_b=R] [--m0=M] --out=DIR [--X=X]    extraction, bisection of the departure sign, series, for one (member, resolution)
    evolve_mads.py analyze --raw=DIR [--mutate=NAME]         A*_h and its order, the lifetime slope against 1/W, the controls
    evolve_mads.py wb --c=C --rho_b=R                        the growth rate W_b of the cutoff problem and W of #218 (1D shooting; shares polar.py's equation)

Units b = 1, 8 pi G = 1, D = 4, eps = -1.  t = (x+ + x-)/sqrt2 is the member's Killing time (e^{-f} = A), l = (x+ - x-)/sqrt2 its tortoise coordinate.
Exit status 1 when a check fails (a mutated run is meant to exit 1).
"""
import json
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "wormhole_evolution"))
import evolve as ev                # noqa: E402
import evolve_potential as ep      # noqa: E402

SQ2 = math.sqrt(2.0)
MUT = None                          # --mutate=NAME; names in MUTATIONS
MUTATIONS = ("bc_dirichlet", "bc_phi_sign", "bc_f_sign", "rb_off", "time_unit", "mode_sign", "W_off", "pstar_off", "ads_ref")
RHO_C = 1.0
EPS = np.array([-1.0])


def mut(name):
    return MUT == name


# --------------------------------------------------------------------------------------------------------------------
# geometry: the boundary line in the double-null grid
# --------------------------------------------------------------------------------------------------------------------
def phi_member(r):
    """phi of the member on the AdS side as a function of the areal radius, rho = -sqrt(r^2 - 1)."""
    return SQ2 * np.arctan(-np.sqrt(np.maximum(r * r - 1.0, 0.0)))


class Geom:
    """Member c, corner at rho_c = 1 (l = 0), boundary line at rho_b < 0, i.e. at l_b = -int_{rho_b}^{rho_c} drho / A.
    On the grid x+ = i h, x- = j h the node (i, j) has l = (i - j) h / sqrt2; the boundary line is i - j = -m, so h = sqrt2 |l_b| / m.
    kind 'member' (the M-AdS member) or 'ads' (pure AdS, phi = phi_b, the planted case of the reflection)."""

    def __init__(self, c, rho_b, m, kind="member", rho_c=RHO_C):
        from scipy.integrate import quad
        self.mem = ep.Member(c)
        self.c, self.rho_b, self.m, self.kind, self.rho_c = float(c), float(rho_b), int(m), kind, float(rho_c)
        self.kap = math.sqrt(2.0 * self.c)
        if kind == "member":
            self.lb = -quad(lambda r: 1.0 / self.mem.A(r), rho_b, self.rho_c, epsabs=1e-13, epsrel=1e-13, limit=200)[0]
            self.Rb = float(self.mem.R(rho_b))
            self.phi_ref = phi_member
        else:                                         # AdS vacuum: A = 1 + 2c r^2 = 1/sin^2(kap (l - l*)), r = cot(kap (l - l*))/kap, r(0) = 1
            self.lstar = -math.atan2(1.0, self.kap) / self.kap          # r = cot(kap (l - l*)) / kap, r(l = 0) = 1
            Rb = float(rho_b)                          # rho_b is the areal radius of the cutoff in this kind
            self.Rb = Rb
            self.lb = self.lstar + math.atan2(1.0, self.kap * Rb) / self.kap
            self.phi_ref = lambda r: -math.pi / SQ2 * np.ones_like(np.asarray(r, float))
        self.D = SQ2 * abs(self.lb)
        self.h = self.D / self.m
        self.Dl = abs(self.lb)

    def l_nodes(self, k):
        return np.asarray(k, float) * self.h / SQ2

    def member_nodes(self, ls):
        """(r, f, phi) of the static member (or AdS) at tortoise coordinates ls (array)."""
        ls = np.asarray(ls, float)
        if self.kind == "member":
            rho, A, f = ev.tortoise_rho(self.mem, self.rho_c, ls)
            return np.array([self.mem.R(rho), f, self.mem.phi(rho)])
        s = np.sin(self.kap * (ls - self.lstar))
        r = np.cos(self.kap * (ls - self.lstar)) / (self.kap * s)
        return np.array([r, 2.0 * np.log(s), -math.pi / SQ2 * np.ones_like(ls)])

    def rays(self, N):
        """data on the two rays through the corner: Sp (3, N+1) on x- = 0 (right ray, l >= 0), Sm (3, m+1) on x+ = 0 (left ray, l from 0 to l_b)."""
        k = np.arange(N + 1)
        Sp = self.member_nodes(k * self.h / SQ2)
        Sm = self.member_nodes(-np.arange(self.m + 1) * self.h / SQ2)
        return Sp, Sm


# --------------------------------------------------------------------------------------------------------------------
# the boundary condition and the sweep
# --------------------------------------------------------------------------------------------------------------------
def Phit(u, g):
    """the scalar combination whose normal derivative vanishes at the AdS end: r^2 (phi - phi_member(r)); = sqrt2 Y (1 + O(1/rho^2)) at linear order."""
    return u[0] ** 2 * (u[2] - g.phi_ref(u[0]))


def phi_ref_prime(g, r):
    """d phi_ref / d r of the member on the AdS side (rho = -sqrt(r^2 - 1)): sqrt2 / (1 + rho^2) * (r / rho)."""
    if g.kind != "member":
        return 0.0
    rho = -math.sqrt(max(r * r - 1.0, 1e-300))
    return SQ2 / (1.0 + rho * rho) * (r / rho)


def Gnormal(g, Rb, a, phi, pm, f):
    """f_+ - f_- on the line r = R_b (see bc_node); a = r_+ = -r_-, pm = phi_-; phi_+ - phi_- from the Neumann condition on Phi (d_n Phi = 0, r_n = 2 a)."""
    rn = 2.0 * a
    pn = phi_ref_prime(g, Rb) * rn - 2.0 * rn * (phi - float(g.phi_ref(Rb))) / Rb
    pp = pm + pn
    V = ep.pot(phi, g.c, g.mem.K)[0]
    ef = math.exp(-f)
    sg = -1.0 if mut("bc_f_sign") else 1.0
    return sg * (0.5 * Rb * (pp * pp + pm * pm) + 2.0 * (a * a - 0.5 * ef) / Rb + V * Rb * ef) / a


def column_a_pm(Rb, phi, c0, c1, h):
    """r_+ = -r_- and phi_- at a boundary node from the column nodes c0 = one step back, c1 = two steps back (one-sided, second order)."""
    a = -(3.0 * Rb - 4.0 * c0[0] + c1[0]) / (2.0 * h)
    pm = (3.0 * phi - 4.0 * c0[2] + c1[2]) / (2.0 * h)
    return a, pm


def bc_node(g, S, E, E2, E3, GS, h):
    """The new boundary node N = (ib, j+1) and the value G = f_+ - f_- at it, from S = (ib-1, j) (boundary node, with G_S), E = (ib, j), E2 = (ib, j-1), E3 = (ib+1, j-1).
    r = R_b: the line is the cutoff surface.
    phi: Phi = r^2 (phi - phi_ref(r)) has zero normal derivative at the midpoint M of S N (second order: E and E3 lie on the normal line through M).
    f: r constant along the line, C_++ = C_-- = 0 and the r_{+-} equation (eps = -1) give
         r_+ (f_+ - f_-) = (r/2)(phi_+^2 + phi_-^2) + 2 r_{+-},   r_{+-} = (r_+^2 - e^{-f}/2)/r + V r e^{-f}/2,   r_+ = -r_-;
       the same midpoint rule with this normal derivative G at M (the mean of G_S and G_N): f_N = (9 f_E - f_E3 - 3 h G_M)/4 - f_S, by iteration."""
    Rb = g.Rb * (1.0 + 1e-3 if mut("rb_off") else 1.0)
    if mut("bc_dirichlet"):
        PN = 0.0
    elif mut("bc_phi_sign"):
        PN = (9.0 * Phit(E, g) - Phit(E3, g)) / 4.0 + Phit(S, g)
    else:
        PN = (9.0 * Phit(E, g) - Phit(E3, g)) / 4.0 - Phit(S, g)
    phiN = float(g.phi_ref(Rb)) + PN / Rb ** 2
    a, pm = column_a_pm(Rb, phiN, E, E2, h)
    f = S[1]
    for _ in range(20):
        GN = Gnormal(g, Rb, a, phiN, pm, f)
        f_new = (9.0 * E[1] - E3[1] - 1.5 * h * (GS + GN)) / 4.0 - S[1]
        if abs(f_new - f) < 1e-14:
            f = f_new
            break
        f = f_new
    GN = Gnormal(g, Rb, a, phiN, pm, f)
    return np.array([Rb, f, phiN]), GN


def sweep(g, par, Sp, Sm, N):
    """Row sweep on the strip: yields (j, old, new, ib) after the update of row j+1; old = row j, new = row j+1; the valid nodes of the new row are i >= ib.
    Sp: right ray (3, N+1); Sm: left ray (3, m+1).  No excision (the kernel's excise flag is 0)."""
    m, h = g.m, g.h
    older = np.empty_like(Sp)
    old = np.ascontiguousarray(Sp.copy())
    new = np.empty_like(old)
    dold = np.zeros(N + 1, np.uint8)
    dnew = np.zeros(N + 1, np.uint8)
    GS = None
    for j in range(N):
        if j + 1 <= m:
            new[:, 0] = Sm[:, j + 1]
            dnew[0] = 0
            ev.row_step(old, new, dold, dnew, h, h, par, EPS, 0.05, 1e300, 0)
            ib = 0
        else:
            ib = j + 1 - m
            if GS is None:                      # G at the end node of the left ray, from its column
                Rb = float(Sm[0, m])
                a, pm = column_a_pm(Rb, float(Sm[2, m]), Sm[:, m - 1], Sm[:, m - 2], h)
                GS = Gnormal(g, Rb, a, float(Sm[2, m]), pm, float(Sm[1, m]))
            nd, GS = bc_node(g, old[:, ib - 1], old[:, ib], older[:, ib], older[:, ib + 1], GS, h)
            new[:, ib] = nd
            dnew[ib] = 0
            ev.row_step(old[:, ib:], new[:, ib:], dold[ib:], dnew[ib:], h, h, par, EPS, 0.05, 1e300, 0)
        yield j, old, new, ib
        older, old, new = old, new, older


def diag_state(g):
    """the static member at the diagonal cell: (R, P, Q) of ev.Static at k = N, Q = rho R / sqrt2 (rho = 1)."""
    h = g.h
    ls = np.array([-h / SQ2, 0.0, h / SQ2])
    U = g.member_nodes(ls)
    R = 0.25 * (2 * U[0, 1] + U[0, 2] + U[0, 0])
    P = 0.25 * (2 * U[2, 1] + U[2, 2] + U[2, 0])
    if g.kind == "member":
        Q = g.rho_c * math.sqrt(g.rho_c ** 2 + 1.0) / SQ2
    else:
        Q = 0.0
    return R, P, Q


def diag_cell(old, new, j):
    return 0.25 * (old[:, j] + old[:, j + 1] + new[:, j] + new[:, j + 1])


def evolve_dep(g, par, Sp, Sm, N, Y0=2e-5, tmin=0.0, stop=True, record=False, Ylimit=None, Yref=None):
    """Row sweep; departure = the first row (t >= tmin) whose diagonal cell has |Y| >= Y0, fate = sign of Y (as ev.evolve_dep, no finder).
    t of the diagonal cell of row j is (2j + 1) h / sqrt2.  With Yref (an array over rows) Y is read relative to it: the departure from the tuned run, so that
    what the tuned run carries (the ringing of the reflected truncation error) cancels."""
    Rs, Ps, Qs = diag_state(g)
    h = g.h
    dep = None
    rec = [] if record else None
    for j, old, new, ib in sweep(g, par, Sp, Sm, N):
        cc = diag_cell(old, new, j)
        Y = (cc[0] - Rs) - Qs * (cc[2] - Ps)
        tj = (2 * j + 1.0) * h / SQ2
        if record:
            rec.append((tj, Y))
        if Yref is not None:                                 # the departure from the tuned run
            Y = Y - Yref[j]
        if dep is None and tj >= tmin and abs(Y) >= Y0:
            dep = dict(j=j, T=tj, sign=1 if Y > 0 else -1, Y=float(Y))
            if stop:
                break
        if Ylimit is not None and abs(Y) > Ylimit:
            break
    return dict(dep=dep, rec=rec, rows=j + 1)


def static_error(g, N, J):
    """max |G - exact member| over the valid nodes of rows 1..J, separately for r, f, phi (static data on the rays, no perturbation)."""
    par = ev.params(g.mem)
    Sp, Sm = g.rays(N)
    U = g.member_nodes(np.arange(-g.m, N + 1) * g.h / SQ2)          # index k + m, k = i - j
    err = np.zeros(3)
    for j, old, new, ib in sweep(g, par, Sp, Sm, N):
        if j + 1 > J:
            break
        i = np.arange(ib, N + 1)
        d = np.abs(new[:, ib:] - U[:, i - (j + 1) + g.m])
        err = np.maximum(err, d.max(axis=1))
    return err


# --------------------------------------------------------------------------------------------------------------------
# the mode family: the mode's shape in the code's own gauge from the member's truncation-seeded departure (as #217), data, runs
# --------------------------------------------------------------------------------------------------------------------
def extract_mode(g, par, N_ext, Y_ext=2e-4, tmin=2.0):
    """Run the untuned member on the strip until the first row after tmin whose diagonal cell has |Y| >= Y_ext; take the data on the two rays through that
    diagonal corner (right ray: row js from i = js; left ray: column i = js to the boundary line), minus the exact member's, divided by Y at the corner node.
    Returns (dR (3, K+1), dL (3, m+1), info)."""
    Sp, Sm = g.rays(N_ext)
    Rs, Ps, Qs = diag_state(g)
    h, m = g.h, g.m
    js, rowS, col = None, None, []
    for j, old, new, ib in sweep(g, par, Sp, Sm, N_ext):
        if js is None:
            cc = diag_cell(old, new, j)
            tj = (2 * j + 1.0) * h / SQ2
            if tj >= tmin and abs((cc[0] - Rs) - Qs * (cc[2] - Ps)) >= Y_ext:
                js, rowS = j, old.copy()
        if js is not None:
            col.append(new[:, js].copy())
            if len(col) == m:
                break
    if js is None or len(col) < m:
        raise RuntimeError("the untuned member did not reach the extraction level inside the grid")
    K = N_ext - js
    right = rowS[:, js:js + K + 1].copy()
    left = np.array([rowS[:, js]] + col).T.copy()
    dR = right - Sp[:, :K + 1]
    dL = left - Sm
    Yc = dR[0, 0] - Qs * dR[2, 0]
    info = dict(js=js, t_s=(2 * js + 1.0) * h / SQ2, K=K, Yc=float(Yc), maxd_R=(np.abs(dR).max(axis=1) / abs(Yc)).tolist(),
                maxd_L=(np.abs(dL).max(axis=1) / abs(Yc)).tolist(), dL_end=(dL[:, -1] / Yc).tolist())
    return dR / Yc, dL / Yc, info


def mode_data(g, N, A, dR, dL):
    Sp, Sm = g.rays(N)
    s = -1.0 if mut("mode_sign") else 1.0
    return Sp + s * A * dR[:, :N + 1], Sm + s * A * dL


def family_run(g, par, N, dR, dL, Y0, tmin=0.0, Yref=None):
    def run(A):
        Sp, Sm = mode_data(g, N, A, dR, dL)
        r = evolve_dep(g, par, Sp, Sm, N, Y0=Y0, tmin=tmin, Yref=Yref)
        dp = r["dep"]
        return dict(A=A, fate=0 if dp is None else dp["sign"], T=None if dp is None else dp["T"])
    return run


def reference_Y(g, par, N, dR, dL, A, J):
    """Y on the diagonal, rows 0..J-1, of the run at amplitude A (the tuned run)."""
    Sp, Sm = mode_data(g, N, A, dR, dL)
    r = evolve_dep(g, par, Sp, Sm, N, Y0=1e300, stop=False, record=True, Ylimit=None)
    Y = np.array([y for _, y in r["rec"]])
    return Y
