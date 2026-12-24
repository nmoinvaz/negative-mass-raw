#!/usr/bin/env python3
"""Evolution of an M-AdS wormhole along its growing radial mode (#244): #217's double-null kernel and potential (evolve.py, evolve_potential.py, dn.py,
all imported unchanged) on a strip that ends at a timelike boundary line at a finite tortoise coordinate (the AdS end, cut off at rho_b < 0).
Design, derivation and results: evolve_mads.md.

    evolve_mads.py check [--only=ID,ID] [--mutate=NAME]      the code checks
    evolve_mads.py job --c=C --m=M [--rho_b=R] --out=DIR     extraction, bisection of the departure sign, series, for one (member, resolution)
    evolve_mads.py analyze --raw=DIR [--mutate=NAME]         A*_h and its order, the lifetime slope against 1/W, the controls

Units b = 1, 8 pi G = 1, D = 4, eps = -1.  Node (i, j) is at x+ = i h, x- = j h; t = (x+ + x-)/sqrt2 is the member's Killing time (e^{-f} = A) and
l = (x+ - x-)/sqrt2 its tortoise coordinate.  The grid has ONE data ray, x- = 0, from the boundary corner (node (0, 0), l = l_b) to large l; the boundary line
is i = j.  The observer (rho = 1, l = 0) is at i - j = m.  Exit status 1 when a check fails (a mutated run is meant to exit 1).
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
MUTATIONS = ("bc_dirichlet", "bc_phi_sign", "bc_f_sign", "rb_off", "time_unit", "mode_sign", "W_off", "pstar_off")
RHO_C = 1.0
EPS = np.array([-1.0])
THETA = float(os.environ.get("MADS_THETA", "0.2"))      # relaxation of f toward its constraint value
BC_F = os.environ.get("MADS_BC_F", "dirichlet")      # 'dirichlet': f at the boundary nodes = the member's; 'normal': the normal-derivative relation (Gnormal)


def mut(name):
    return MUT == name


# --------------------------------------------------------------------------------------------------------------------
# geometry: the boundary line in the double-null grid
# --------------------------------------------------------------------------------------------------------------------
def phi_member(r):
    """phi of the member on the AdS side as a function of the areal radius, rho = -sqrt(r^2 - 1)."""
    return SQ2 * np.arctan(-np.sqrt(np.maximum(r * r - 1.0, 0.0)))


class Geom:
    """Member c; the boundary line at rho_b < 0, l_b = -int_{rho_b}^{rho_c} drho / A, rho_c = 1 the observer (l = 0).
    The node (i, j) has l = l_b + (i - j) h / sqrt2.  The observer is at i - j = m, so h = sqrt2 |l_b| / m.
    kind 'ads': pure AdS, phi = phi_b = -pi/sqrt2 (V' = 0 there), r = cot(kap (l - l*)) / kap, kap = sqrt(2c); rho_b is then the areal radius of the cutoff."""

    def __init__(self, c, rho_b, m, kind="member", rho_c=RHO_C):
        from scipy.integrate import quad
        self.mem = ep.Member(c)
        self.c, self.rho_b, self.m, self.kind, self.rho_c = float(c), float(rho_b), int(m), kind, float(rho_c)
        self.kap = math.sqrt(2.0 * self.c)
        if kind == "member":
            self.lb = -quad(lambda r: 1.0 / self.mem.A(r), rho_b, self.rho_c, epsabs=1e-13, epsrel=1e-13, limit=200)[0]
            self.Rb = float(self.mem.R(rho_b))
            self.phi_ref = phi_member
            self.linf = self.lb - quad(lambda r: 1.0 / self.mem.A(r), -np.inf, rho_b, epsabs=1e-14, epsrel=1e-12, limit=200)[0]
        else:
            self.lstar = -math.atan2(1.0, self.kap) / self.kap          # r(l = 0) = 1
            self.Rb = float(rho_b)
            self.lb = self.lstar + math.atan2(1.0, self.kap * self.Rb) / self.kap
            self.linf = self.lstar
            self.phi_ref = lambda r: -math.pi / SQ2 * np.ones_like(np.asarray(r, float))
        self.h = SQ2 * abs(self.lb) / self.m
        self.fb = float(self.member_nodes(np.array([self.lb]))[1, 0])

    def lnode(self, k):
        return self.lb + np.asarray(k, float) * self.h / SQ2

    def member_nodes(self, ls):
        """(r, f, phi) of the static member (or AdS) at tortoise coordinates ls."""
        ls = np.asarray(ls, float)
        if self.kind == "member":
            rho, A, f = ev.tortoise_rho(self.mem, self.rho_c, ls)
            return np.array([self.mem.R(rho), f, self.mem.phi(rho)])
        s = np.sin(self.kap * (ls - self.lstar))
        r = np.cos(self.kap * (ls - self.lstar)) / (self.kap * s)
        return np.array([r, 2.0 * np.log(s), -math.pi / SQ2 * np.ones_like(ls)])

    def ray(self, N):
        """the data on the ray x- = 0: nodes (i, 0), i = 0..N, at l = l_b + i h / sqrt2 (the last node of the left end is the boundary corner)."""
        U = self.member_nodes(self.lnode(np.arange(N + 1)))
        U[0, 0] = self.Rb                                                  # the corner is on the line r = R_b exactly
        return U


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
    """f_+ - f_- on the line r = R_b; a = r_+ = -r_-, pm = phi_-; phi_+ - phi_- from the Neumann condition on Phi (d_n Phi = 0, r_n = r_+ - r_- = 2 a).
    From r constant along the line, C_++ = C_-- = 0 and the r_{+-} equation (eps = -1):
        r_+ (f_+ - f_-) = (r/2)(phi_+^2 + phi_-^2) + 2 r_{+-},   r_{+-} = (r_+^2 - e^{-f}/2)/r + V r e^{-f}/2."""
    rn = 2.0 * a
    pn = phi_ref_prime(g, Rb) * rn - 2.0 * rn * (phi - float(g.phi_ref(Rb))) / Rb
    pp = pm + pn
    V = ep.pot(phi, g.c, g.mem.K)[0]
    ef = math.exp(-f)
    sg = -1.0 if mut("bc_f_sign") else 1.0
    return sg * (0.5 * Rb * (pp * pp + pm * pm) + 2.0 * (a * a - 0.5 * ef) / Rb + V * Rb * ef) / a


def column_a_pm(Rb, phi, c0, c1, h):
    """r_+ = -r_- and phi_- at a boundary node from the column nodes c0 (one step back), c1 (two steps back): one-sided, second order."""
    a = -(3.0 * Rb - 4.0 * c0[0] + c1[0]) / (2.0 * h)
    pm = (3.0 * phi - 4.0 * c0[2] + c1[2]) / (2.0 * h)
    return a, pm


def corner_G(g, ray, h):
    """G = f_+ - f_- at the corner node (0, 0): r_+ along the ray (one-sided), phi_- = phi_+ - (phi_+ - phi_-) with phi_+ along the ray."""
    Rb = float(ray[0, 0])
    a = (-3.0 * ray[0, 0] + 4.0 * ray[0, 1] - ray[0, 2]) / (2.0 * h)
    pp = (-3.0 * ray[2, 0] + 4.0 * ray[2, 1] - ray[2, 2]) / (2.0 * h)
    rn = 2.0 * a
    phi = float(ray[2, 0])
    pn = phi_ref_prime(g, Rb) * rn - 2.0 * rn * (phi - float(g.phi_ref(Rb))) / Rb
    return Gnormal(g, Rb, a, phi, pp - pn, float(ray[1, 0])), Rb


def bc_node(g, S, E, E2, E3, GS, h):
    """The new boundary node N = (ib, j+1) and G = f_+ - f_- at it, from S = (ib-1, j) (boundary node, with G_S), E = (ib, j), E2 = (ib, j-1), E3 = (ib+1, j-1).
    r = R_b: the line is the cutoff surface.
    phi: Phi = r^2 (phi - phi_ref(r)) has zero normal derivative at the midpoint M of S N (second order: E and E3 lie on the normal line through M).
    f: the normal derivative G of the note (Gnormal) at M, the mean of G_S and G_N, by the same midpoint rule: f_N = (9 f_E - f_E3 - 3 h G_M)/4 - f_S, iterated.
    The first boundary node (1, 1) is set to the corner's values by `sweep` (no previous row exists)."""
    Rb = g.Rb * (1.0 + 1e-3 if mut("rb_off") else 1.0)
    if BC_F == "conformal":
        return bc_conformal(g, S, E, E2, E3, h, Rb)
    if BC_F == "fixf":
        return bc_conformal(g, S, E, E2, E3, h, Rb, tie=False)
    if BC_F == "constraintE":
        return bc_constraintE(g, S, E, E2, E3, h, Rb)
    if BC_F == "robin":
        return bc_robin(g, S, E, E2, E3, h), 0.0
    if BC_F.startswith("ghost"):
        return bc_ghost(g, S, E, h)
    if BC_F == "line":
        return bc_line(g, S, E, E2, E3, h, Rb)
    if BC_F == "euler":
        return bc_constraintE(g, S, E, E2, E3, h, Rb, euler=True)
    if mut("bc_dirichlet"):
        PN = 0.0
    elif mut("bc_phi_sign"):
        PN = (9.0 * Phit(E, g) - Phit(E3, g)) / 4.0 + Phit(S, g)
    else:
        PN = (9.0 * Phit(E, g) - Phit(E3, g)) / 4.0 - Phit(S, g)
    phiN = float(g.phi_ref(Rb)) + PN / Rb ** 2
    a, pm = column_a_pm(Rb, phiN, E, E2, h)
    if BC_F == "dirichlet":
        f = g.fb + (0.01 if mut("bc_f_sign") else 0.0)
        return np.array([Rb, f, phiN]), 0.0
    f = S[1]
    for _ in range(30):
        GN = Gnormal(g, Rb, a, phiN, pm, f)
        f_new = (9.0 * E[1] - E3[1] - 1.5 * h * (GS + GN)) / 4.0 - S[1]
        if abs(f_new - f) < 1e-14:
            f = f_new
            break
        f = f_new
    GN = Gnormal(g, Rb, a, phiN, pm, f)
    return np.array([Rb, f, phiN]), GN


LINE = {}
PAR_CACHE = {}


def diamond(S, E, W, h, par):
    """the kernel's second-order predictor-corrector diamond (ev.row_step's arithmetic) for one cell, numpy."""
    ncorr = int(par[4])
    SS, EE, WW = S[:, None], E[:, None], W[:, None]
    c = 0.5 * (EE + WW)
    up, um = (EE - SS) / h, (WW - SS) / h
    Nn = EE + WW - SS + h * h * ev.F_np(c, up, um, par, EPS)
    for _ in range(ncorr):
        c = 0.25 * (SS + EE + WW + Nn)
        up = (EE + Nn - SS - WW) / (2 * h)
        um = (WW + Nn - SS - EE) / (2 * h)
        Nn = EE + WW - SS + h * h * ev.F_np(c, up, um, par, EPS)
    return Nn[:, 0]


def bc_robin(g, S, E, E2, E3, h):
    """The boundary node from the falloffs of the perturbations at the AdS end, as three local conditions at the midpoint of S N (E and E3 on its normal line):
    d_n (Delta dr) = 0 (r = beta/Delta + ..., Delta = l - l_inf), d_n df = 0 (e^{-f} Delta^2 -> const), d_n (r^2 dphi) = 0 (source-free scalar); dX = X - X_member(l).
    Explicit and local; the leading errors are O(Delta^2) relative."""
    Um = g.member_nodes(g.lb + np.array([0.0, 1.0, 3.0]) * h / SQ2)
    D = g.lb + np.array([0.0, 1.0, 3.0]) * h / SQ2 - g.linf
    sg = -1.0 if mut("bc_f_sign") else 1.0
    sS, sE, sE3 = D[0] * (S[0] - Um[0, 0]), D[1] * (E[0] - Um[0, 1]), D[2] * (E3[0] - Um[0, 2])
    rN = Um[0, 0] + ((9.0 * sE - sE3) / 4.0 - sS) / D[0] * (1.0 + (1e-3 if mut("rb_off") else 0.0))
    dS, dE, dE3 = S[1] - Um[1, 0], E[1] - Um[1, 1], E3[1] - Um[1, 2]
    fN = Um[1, 0] + sg * ((9.0 * dE - dE3) / 4.0 - dS)
    if mut("bc_dirichlet"):
        PN = 0.0
    elif mut("bc_phi_sign"):
        PN = (9.0 * Phit(E, g) - Phit(E3, g)) / 4.0 + Phit(S, g)
    else:
        PN = (9.0 * Phit(E, g) - Phit(E3, g)) / 4.0 - Phit(S, g)
    phiN = float(g.phi_ref(rN)) + PN / rN ** 2
    return np.array([rN, fN, phiN])


def bc_ghost(g, S, E, h):
    """ghost node W = the member's value there + (parity) x (E's deviation from the member); N from the unchanged diamond update.  BC_F = 'ghost_xyz': the
    parities (o = odd, e = even) of the deviations of r, f, phi."""
    pr, pf, pp = [1.0 if ch == "e" else -1.0 for ch in BC_F[-3:]]
    k = LINE["k"]                                   # E = (ib, j) has k = i - j = ib - j = 1: l = l_b + h/sqrt2; the ghost is at l_b - h/sqrt2
    Um = g.member_nodes(np.array([g.lb + h / SQ2, g.lb - h / SQ2]))
    dE = E - Um[:, 0]
    W = Um[:, 1] + np.array([pr, pf, pp]) * dE
    par = PAR_CACHE.setdefault("par", ev.params(g.mem))
    return diamond(S, E, W, h, par), 0.0




def bc_line(g, S, E, E2, E3, h, Rb):
    """r = R_b, Phi Neumann (as bc_node); f along the boundary line by the constraint-derived ODE f_T = f_+ + f_- = 2 f_+ - G, with f_+ at S one-sided along the old
    row (S, E, Ep), G from Gnormal at S (a = r_+ at S, phi_+ at S one-sided along the row), advanced by Adams-Bashforth 2 (Euler on the first step)."""
    Ep = LINE["Ep"]
    if mut("bc_dirichlet"):
        PN = 0.0
    elif mut("bc_phi_sign"):
        PN = (9.0 * Phit(E, g) - Phit(E3, g)) / 4.0 + Phit(S, g)
    else:
        PN = (9.0 * Phit(E, g) - Phit(E3, g)) / 4.0 - Phit(S, g)
    phiN = float(g.phi_ref(Rb)) + PN / Rb ** 2
    a = (-3.0 * S[0] + 4.0 * E[0] - Ep[0]) / (2.0 * h)
    pp = (-3.0 * S[2] + 4.0 * E[2] - Ep[2]) / (2.0 * h)
    fp = (-3.0 * S[1] + 4.0 * E[1] - Ep[1]) / (2.0 * h)
    rn = 2.0 * a
    phiS = S[2]
    pn = phi_ref_prime(g, Rb) * rn - 2.0 * rn * (phiS - float(g.phi_ref(Rb))) / Rb
    G = Gnormal(g, Rb, a, phiS, pp - pn, S[1])
    sg = -1.0 if mut("bc_f_sign") else 1.0
    F = sg * (2.0 * fp - G)
    prev = LINE.get("F")
    f = S[1] + h * (F if prev is None else 1.5 * F - 0.5 * prev)
    LINE["F"] = F
    return np.array([Rb, f, phiN]), 0.0


def bc_constraintE(g, S, E, E2, E3, h, Rb, euler=False):
    """r = R_b, Phi Neumann (as above); f_N from C_-- = 0 at E, centred on the column (E2, E, N): r_-- + f_- r_- - (r/2) phi_-^2 = 0, solved for f_N."""
    if mut("bc_dirichlet"):
        PN = 0.0
    elif mut("bc_phi_sign"):
        PN = (9.0 * Phit(E, g) - Phit(E3, g)) / 4.0 + Phit(S, g)
    else:
        PN = (9.0 * Phit(E, g) - Phit(E3, g)) / 4.0 - Phit(S, g)
    phiN = float(g.phi_ref(Rb)) + PN / Rb ** 2
    rmm = (Rb - 2.0 * E[0] + E2[0]) / h ** 2
    rm = (Rb - E2[0]) / (2.0 * h)
    pm = (phiN - E2[2]) / (2.0 * h)
    sg = -1.0 if mut("bc_f_sign") else 1.0
    fm = sg * (0.5 * E[0] * pm * pm - rmm) / rm
    if euler:                                   # one-step: f_N = f_E + h f_-(E) (the leapfrog form has a parasitic root that grows)
        return np.array([Rb, E[1] + h * fm, phiN]), 0.0
    fC = E2[1] + 2.0 * h * fm
    return np.array([Rb, S[1] + THETA * (fC - S[1]), phiN]), 0.0


def bc_conformal(g, S, E, E2, E3, h, Rb, tie=True):
    """The boundary node from three conditions: (i) the conformal boundary metric is fixed, e^{-f}/r^2 = e^{-f_b}/R_b^2 (f = f_b + 2 ln(R_b/r));
    (ii) C_-- = r_-- + f_- r_- - (r/2) phi_-^2 = 0 at E, centred on the column (E2, E, N), second order, solved for r_N by iteration (this keeps the constraint
    that the boundary condition would otherwise leak); (iii) Phi = r^2 (phi - phi_ref(r)) has zero normal derivative at the midpoint of S N (as above)."""
    if mut("bc_dirichlet"):
        PN = 0.0
    elif mut("bc_phi_sign"):
        PN = (9.0 * Phit(E, g) - Phit(E3, g)) / 4.0 + Phit(S, g)
    else:
        PN = (9.0 * Phit(E, g) - Phit(E3, g)) / 4.0 - Phit(S, g)
    sg = -1.0 if mut("bc_f_sign") else 1.0
    rN = 2.0 * E[0] - E2[0]
    for _ in range(60):
        fN = g.fb + (sg * 2.0 * math.log(Rb / rN) if tie else (0.01 if mut("bc_f_sign") else 0.0))
        phiN = float(g.phi_ref(rN)) + PN / rN ** 2
        rm = (rN - E2[0]) / (2.0 * h)
        fm = (fN - E2[1]) / (2.0 * h)
        pm = (phiN - E2[2]) / (2.0 * h)
        rn_new = 2.0 * E[0] - E2[0] - h * h * (fm * rm - 0.5 * E[0] * pm * pm)
        if abs(rn_new - rN) < 1e-15 * abs(rN):
            rN = rn_new
            break
        rN = rn_new
    rN = S[0] + THETA * (rN - S[0])             # low-pass: the boundary radius follows the constraint value with a lag
    fN = g.fb + (sg * 2.0 * math.log(Rb / rN) if tie else (0.01 if mut("bc_f_sign") else 0.0))
    phiN = float(g.phi_ref(rN)) + PN / rN ** 2
    return np.array([rN, fN, phiN]), 0.0


def sweep(g, par, ray, N):
    """Row sweep: yields (j, old, new, ib) after the update of row j+1; old = row j, new = row j+1; the valid nodes of the new row are i >= ib = j + 1.
    ray: (3, N+1), the data on x- = 0.  No excision (the kernel's excise flag is 0)."""
    h = g.h
    older = None
    old = np.ascontiguousarray(ray.copy())
    new = np.empty_like(old)
    dold = np.zeros(N + 1, np.uint8)
    dnew = np.zeros(N + 1, np.uint8)
    GS, _ = corner_G(g, ray, h)
    LINE.clear()
    for j in range(N):
        ib = j + 1
        if j == 0:                                  # the first boundary node: the corner's values (the member's boundary nodes are all equal)
            nd = old[:, 0].copy()
        else:
            LINE["Ep"] = old[:, ib + 1] if ib + 1 <= N else old[:, ib]
            LINE["k"] = 1
            nd, GS = bc_node(g, old[:, ib - 1], old[:, ib], older[:, ib], older[:, ib + 1], GS, h)
        new[:, ib] = nd
        dnew[ib] = 0
        ev.row_step(old[:, ib:], new[:, ib:], dold[ib:], dnew[ib:], h, h, par, EPS, 0.05, 1e300, 0)
        yield j, old, new, ib
        if older is None:
            older = np.empty_like(old)
        older, old, new = old, new, older


def obs_state(g):
    """the static member at the observer cell centre (R, P, Q): as ev.Static, Q = rho R / sqrt2 at rho = rho_c."""
    h = g.h
    ls = np.array([-h / SQ2, 0.0, h / SQ2])
    U = g.member_nodes(ls)
    R = 0.25 * (2 * U[0, 1] + U[0, 2] + U[0, 0])
    P = 0.25 * (2 * U[2, 1] + U[2, 2] + U[2, 0])
    Q = g.rho_c * math.sqrt(g.rho_c ** 2 + 1.0) / SQ2 if g.kind == "member" else 0.0
    return R, P, Q


def obs_cell(g, old, new, j):
    """the observer cell of row j (nodes i = j + m, j + m + 1)."""
    k = j + g.m
    return 0.25 * (old[:, k] + old[:, k + 1] + new[:, k] + new[:, k + 1])


def t_obs(g, j):
    return (2 * j + 1.0) * g.h / SQ2


def evolve_dep(g, par, ray, N, Y0=2e-5, tmin=0.0, stop=True, record=False, Ylimit=None, Yref=None, jmax=None):
    """Row sweep; the observer cell's Y = (r - R) - Q (phi - P) against the static member; departure = the first row (t >= tmin) with |Y| >= Y0, fate = sign of Y.
    With Yref (an array over rows) Y is read relative to it: the departure from the tuned run, so that what the tuned run carries (the reflected truncation
    error) cancels.  t_obs(j) = (2j + 1) h / sqrt2 is the time of row j since the corner."""
    Rs, Ps, Qs = obs_state(g)
    dep = None
    rec = [] if record else None
    for j, old, new, ib in sweep(g, par, ray, N):
        if j + g.m + 1 > N:
            break
        cc = obs_cell(g, old, new, j)
        Yraw = (cc[0] - Rs) - Qs * (cc[2] - Ps)
        tj = t_obs(g, j)
        if record:
            rec.append((tj, Yraw))
        Y = Yraw - Yref[j] if Yref is not None else Yraw
        if dep is None and tj >= tmin and abs(Y) >= Y0:
            dep = dict(j=j, T=tj, sign=1 if Y > 0 else -1, Y=float(Y))
            if stop:
                break
        if (Ylimit is not None and abs(Yraw) > Ylimit) or (jmax is not None and j + 1 >= jmax):
            break
    return dict(dep=dep, rec=rec, rows=j + 1)


def static_error(g, N, J):
    """max |G - exact member| over the valid nodes of rows 1..J (static data on the ray), separately for r, f, phi."""
    par = ev.params(g.mem)
    ray = g.ray(N)
    U = g.member_nodes(g.lnode(np.arange(N + 1)))                         # index k = i - j
    err = np.zeros(3)
    for j, old, new, ib in sweep(g, par, ray, N):
        if j + 1 > J:
            break
        i = np.arange(ib, N + 1)
        d = np.abs(new[:, ib:] - U[:, i - (j + 1)])
        err = np.maximum(err, d.max(axis=1))
    return err


# --------------------------------------------------------------------------------------------------------------------
# the mode family: the mode's shape in the code's own gauge from the member's truncation-seeded departure (as #217), data, runs
# --------------------------------------------------------------------------------------------------------------------
def extract_mode(g, par, N_ext, Y_ext, tmin=0.0):
    """Run the untuned member until the first row (t >= tmin) whose observer cell has |Y| >= Y_ext; the data on the ray x- = js h (row js, from its boundary node
    (js, js) outward) minus the exact member's, divided by Y at the observer node (the node k = m of the ray), so that A = Y at the observer node.
    Returns (d (3, K+1), info)."""
    ray = g.ray(N_ext)
    Rs, Ps, Qs = obs_state(g)
    js, rowS = None, None
    for j, old, new, ib in sweep(g, par, ray, N_ext):
        cc = obs_cell(g, old, new, j)
        tj = t_obs(g, j)
        if tj >= tmin and abs((cc[0] - Rs) - Qs * (cc[2] - Ps)) >= Y_ext:
            js, rowS = j, old.copy()
            break
    if js is None:
        raise RuntimeError("the untuned member did not reach the extraction level inside the grid")
    K = N_ext - js
    d = rowS[:, js:js + K + 1] - ray[:, :K + 1]
    Yc = d[0, g.m] - Qs * d[2, g.m]
    info = dict(js=js, t_s=t_obs(g, js), K=K, Yc=float(Yc), maxd=(np.abs(d).max(axis=1) / abs(Yc)).tolist(), d0=(d[:, 0] / Yc).tolist())
    return d / Yc, info


def mode_data(g, N, A, d):
    s = -1.0 if mut("mode_sign") else 1.0
    return g.ray(N) + s * A * d[:, :N + 1]


def family_run(g, par, N, d, Y0, tmin=0.0, Yref=None):
    def run(A):
        r = evolve_dep(g, par, mode_data(g, N, A, d), N, Y0=Y0, tmin=tmin, Yref=Yref)
        dp = r["dep"]
        return dict(A=A, fate=0 if dp is None else dp["sign"], T=None if dp is None else dp["T"])
    return run


def reference_Y(g, par, N, d, A, J):
    """Y of the observer cell, rows 0..J-1, of the run at amplitude A (the tuned run)."""
    r = evolve_dep(g, par, mode_data(g, N, A, d), N, Y0=1e300, stop=False, record=True, jmax=J)
    return np.array([y for _, y in r["rec"]])


# --------------------------------------------------------------------------------------------------------------------
# planted case: a test scalar reflected off the boundary in pure AdS (phi = phi_b, V' = 0, V = -6c), against the exact reflection
# --------------------------------------------------------------------------------------------------------------------
def ads_reflection(Rb, m, w=0.2, a=1e-6, c=0.5, lc_off=0.3, kp_off=0.5, Tend=1.9, bcf=None):
    """AdS vacuum A = 1 + 2c r^2, tortoise l, r = cot(kap (l - l*)) / kap, kap = sqrt(2c); a conformally coupled scalar (m^2 l_AdS^2 = -2) has u = r dphi obeying
    u_tt = u_ll exactly, and the source-free (Dirichlet at l*) solution is u = F(t + sigma) - F(t - sigma), sigma = l - l*.  Data on the ray x- = 0: u = F(2 l - l_b - l*)
    (a Gaussian of width w centred lc_off right of the cutoff line, so that only the reflected pulse reaches the probe).  The code evolves phi on the strip cut at the
    areal radius Rb; the probe is the cell at l = l_b + kp_off.  Returns the time series (t, u_code, u_exact); u_code = r dphi at the cell centre.
    The domain stays clear of the centre r = 0 (l* + pi/2/kap): the ray ends at l = (t + l_p + l_b)/2 < 0.78."""
    global BC_F
    old_bcf = BC_F
    if bcf is not None:
        BC_F = bcf
    try:
        g = Geom(c, Rb, m, kind="ads")
        h = g.h
        kp = int(round(kp_off * SQ2 / h))
        J = int((Tend * SQ2 / h - kp) / 2.0)
        N = J + kp + 4
        ray = g.ray(N)
        li = g.lnode(np.arange(N + 1))
        z0 = 2.0 * (g.lb + lc_off) - g.lb - g.lstar
        Fz = lambda z: a * np.exp(-((z - z0) / w) ** 2)
        ray[2] = ray[2] + Fz(2.0 * li - g.lb - g.lstar) / ray[0]
        par = ev.params(g.mem)
        phib = -math.pi / SQ2
        t_l, u_l = [], []
        for j, old, new, ib in sweep(g, par, ray, N):
            if j >= J:
                break
            cc = 0.25 * (old[:, j + kp] + old[:, j + kp + 1] + new[:, j + kp] + new[:, j + kp + 1])
            t = (2 * j + 1 + kp) * h / SQ2
            t_l.append(t)
            u_l.append(cc[0] * (cc[2] - phib))
        t_a, u_a = np.array(t_l), np.array(u_l)
        lp = g.lb + kp * h / SQ2
        u_ex = Fz(t_a + lp - g.lstar) - Fz(t_a - lp + g.lstar)
        return t_a, u_a, u_ex, g
    finally:
        BC_F = old_bcf


def ads_cutoff_exact(g, t, lp, a=1e-6, w=0.2, lc_off=0.3):
    """The exact reflection off the cutoff itself: u = F(t + sigma) + G(t - sigma), sigma = l - l*, with the condition d_l (r u) = 0 at l_b, i.e.
    u_l = (A/r) u = k u with k = (1 + 2c R_b^2) / R_b.  G solves G' + k G = F'(s + 2 sigma_b) - k F(s + 2 sigma_b) (an ODE in s = t - sigma_b, solved
    here by an integrating factor on a fine grid; it shares nothing with the grid code)."""
    from scipy.integrate import solve_ivp
    sb = g.lb - g.lstar
    k = (1.0 + 2.0 * g.c * g.Rb ** 2) / g.Rb
    z0 = 2.0 * (g.lb + lc_off) - g.lb - g.lstar
    F = lambda z: a * np.exp(-((z - z0) / w) ** 2)
    Fp = lambda z: F(z) * (-2.0 * (z - z0) / w ** 2)
    rhs = lambda s, G: -k * G + Fp(s + 2 * sb) - k * F(s + 2 * sb)
    s0 = float(t.min()) - 3.0 * w - 2 * sb - lp + g.lstar
    s_end = float(t.max()) - (lp - g.lstar) + 1e-9
    sol = solve_ivp(rhs, [s0, s_end], [0.0], method="Radau", rtol=1e-11, atol=1e-16, dense_output=True)
    Gv = sol.sol(t - (lp - g.lstar))[0]
    return F(t + lp - g.lstar) + Gv


def pulse_ray(g, N, A, xc, w):
    """The member on the ray x- = 0 plus a Gaussian pulse A (G(s) - G(0)) in phi, s = x+ measured from the corner, with the constraint C_++ = 0 solved for the
    change of r by RK4 on the deviation (as ev.member_rays does for its rays): exactly the member at A = 0."""
    ray = g.ray(N)
    if A == 0.0:
        return ray
    h = g.h
    s = np.arange(N + 1) * h
    gc = lambda ss: np.exp(-((ss - xc) / w) ** 2)
    g0 = math.exp(-(xc / w) ** 2)
    ray[2] = ray[2] + A * (gc(s) - g0)

    def at(ss):
        l = g.lb + ss / SQ2
        rho, Av, _ = ev.tortoise_rho(g.mem, g.rho_c, l)
        R = g.mem.R(rho)
        ph0s = (SQ2 / (rho * rho + 1.0)) * Av / SQ2
        ps = ph0s + A * (-2.0 * (ss - xc) / w ** 2) * gc(ss)
        return R, ph0s, ps, -g.mem.Ap(rho) / SQ2
    Rn, ph0n, psn, fsn = at(s)
    Rh, ph0h, psh, fsh = at(s[:-1] + 0.5 * h)
    S0, Sh = 0.5 * Rn * (psn ** 2 - ph0n ** 2), 0.5 * Rh * (psh ** 2 - ph0h ** 2)
    Q0, Qh = 0.5 * psn ** 2, 0.5 * psh ** 2
    dl, dv = np.zeros(N + 1), np.zeros(N + 1)

    def dd(y, S, Q, fq):
        return (y[1], S + Q * y[0] - fq * y[1])
    for i in range(N):
        y = (dl[i], dv[i])
        k1 = dd(y, S0[i], Q0[i], fsn[i])
        k2 = dd((y[0] + 0.5 * h * k1[0], y[1] + 0.5 * h * k1[1]), Sh[i], Qh[i], fsh[i])
        k3 = dd((y[0] + 0.5 * h * k2[0], y[1] + 0.5 * h * k2[1]), Sh[i], Qh[i], fsh[i])
        k4 = dd((y[0] + h * k3[0], y[1] + h * k3[1]), S0[i + 1], Q0[i + 1], fsn[i + 1])
        dl[i + 1] = y[0] + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        dv[i + 1] = y[1] + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
    ray[0] = ray[0] + dl
    return ray
