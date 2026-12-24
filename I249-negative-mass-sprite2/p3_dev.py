"""Phase 3 development: the 1D master equation with the static term M(x) as a source (c = -1, classes A0, A1R, A1L).  Merged into horizon_recount.py later."""
import math
import os
import sys
import time

import numpy as np

HERE = os.path.expanduser("~/w249/notes/black_universe")
sys.path.insert(0, HERE)
MUTS = set(a.split("=", 1)[1] for a in sys.argv if a.startswith("--mutate="))
_keep = sys.argv[:]
sys.argv = [a for a in sys.argv if not a.startswith("--mutate=") and not a.startswith("--only=")]
import numba as nb
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
import linear as L
import linear_derive as LD
sys.argv = _keep

SQ2 = math.sqrt(2.0)


def m_coeff_funcs(c=-1.0):
    Mx, info = LD.master_coeffs(c)
    syms = (LD.a, LD.e, LD.ap, LD.am, LD.d, LD.ep, LD.em)
    cs = [Mx.coeff(q) for q in syms]
    import mpmath as mp
    mp.mp.dps = 40
    fm = sp.lambdify(LD.rho, cs, "mpmath")
    def f(rho):
        rho = np.atleast_1d(rho)
        out = np.zeros((7, len(rho)))
        for i, r in enumerate(rho):
            v = fm(mp.mpf(float(r)))
            out[:, i] = [float(x) for x in v]
        return out
    return f


def ray_M(su, spec, f_coef):
    """M along the right ray (p_j, sigma = 0) and the left ray (p = 0, sigma_i) from the ray data and the transverse derivatives"""
    ch = su.chart
    par, tab = ch.par, ch.tab
    b, ss = ch.b, ch.par[L.P_SS]
    hp, hs = su.hp, su.hs
    UR, UL = su.UR, su.UL
    Np, Ns = UR.shape[1] - 1, UL.shape[1] - 1
    pn = np.arange(Np + 1) * hp
    smax = float(ch.sigma_of_m(np.array([su.Np * hp]))[0])
    Ns = min(Ns, int(smax / hs) + 4)
    UL = UL[:, :Ns + 1]
    sn = np.arange(Ns + 1) * hs
    sR = CubicSpline(pn, UR, axis=1)
    sL = CubicSpline(sn, UL, axis=1)
    B0, Bp, Bm = np.zeros((3, 3)), np.zeros((3, 3)), np.zeros((3, 3))
    a1R, a1L = spec.get("a1R", 0.0), spec.get("a1L", 0.0)
    # transverse derivative along the right ray: U_sigma(p), dU_sigma/dp = B0 U + Bp U_p + Bm U_sigma
    def rhsR(p, y):
        L.coef(p, 0.0, par, tab, 0.0, B0, Bp, Bm)
        return B0 @ sR(p) + Bp @ sR(p, 1) + Bm @ y
    solR = solve_ivp(rhsR, [0.0, pn[-1]], [a1L, 0.0, 0.0], method="DOP853", rtol=1e-12, atol=1e-18, t_eval=pn)
    Us = solR.y                                                  # (3, Np+1)
    def rhsL(s, y):
        L.coef(0.0, s, par, tab, 0.0, B0, Bp, Bm)
        return B0 @ sL(s) + Bp @ y + Bm @ sL(s, 1)
    solL = solve_ivp(rhsL, [0.0, sn[-1]], [a1R, 0.0, 0.0], method="DOP853", rtol=1e-12, atol=1e-18, t_eval=sn)
    Up = solL.y                                                  # U_p along the left ray
    rhoR = np.array([L.bg(p, 0.0, par, tab, 0.0)[0] for p in pn])
    rhoL = np.array([L.bg(0.0, s, par, tab, 0.0)[0] for s in sn])
    dR = sR(pn, 1)
    dL = sL(sn, 1)
    # right ray: ap = d dr/dp, am = (d sigma/d m) dr_sigma, sigma = 0
    t0 = math.tanh(b * ss)
    cR = np.array(f_coef(rhoR))                                  # (7, Np+1)
    cL = np.array(f_coef(rhoL))
    def comb(cc, a_, e_, ap_, am_, d_):
        return cc[0] * a_ + cc[1] * e_ + cc[2] * ap_ + cc[3] * am_ + cc[4] * d_
    M_R = comb(cR, UR[0], UR[2], dR[0], t0 * Us[0], UR[1])
    tL = np.tanh(b * (ss - sn))
    M_L = comb(cL, UL[0], UL[2], Up[0], tL * dL[0], UL[1])
    return pn, sn, M_R, M_L, rhoR, rhoL


@nb.njit(cache=True)
def march_M(uL, uR, h, Vx, Mx, off, mscale):
    N = len(uR) - 1
    old = uL.copy()
    new = np.zeros_like(old)
    diag = np.zeros(N + 1)
    diag[0] = uL[0]
    for j in range(1, N + 1):
        new[0] = uR[j]
        for k in range(N):
            n = j - k - 1 + off
            V = Vx[n]
            S, E, W = old[k], new[k], old[k + 1]
            new[k + 1] = (E + W - S - h * h * V * (S + E + W) / 8.0 + h * h * mscale * Mx[n]) / (1.0 + h * h * V / 8.0)
        old, new = new, old
        diag[j] = old[j]
    return diag


def run_class(spec, h, P, mscale, f_coef, c=-1.0):
    su = L.mksetup(c, h, P, spec)
    t0 = time.time()
    r = su.run(xs=(0.0,))
    ch = su.chart
    par, tab = ch.par, ch.tab
    N = su.Np
    pn, sn, M_R, M_L, rhoR, rhoL = ray_M(su, spec, f_coef)
    mgrid = np.arange(N + 1) * h
    sg = ch.sigma_of_m(mgrid)
    ML_m = CubicSpline(sn, M_L)(sg)                              # M on the left ray at the tortoise nodes
    off = N
    Mx = np.zeros(2 * N + 2)
    Vx = np.zeros(2 * N + 2)
    for n in range(-N, N + 1):
        x = n * h / SQ2
        rho = L.rho_of_x(x, par, tab, 0.0)[0]
        Vx[n + off] = L.vhat(rho, par)
        Mx[n + off] = M_R[n] if n >= 0 else ML_m[-n]
    # data u = Y/rho on the rays
    def Yray(U, ps, ss_):
        out = np.zeros(U.shape[1])
        g = 0.0
        for i in range(U.shape[1]):
            out[i], g = L.Ynode(U[:, i], ps[i], ss_[i], par, tab, g)
        return out
    Np1 = N + 1
    YR = Yray(su.UR[:, :Np1], pn[:Np1], np.zeros(Np1))
    YL_nodes = Yray(su.UL[:, :len(sn)], np.zeros(len(sn)), sn)
    YL = CubicSpline(sn, YL_nodes)(sg)
    uR = np.array([YR[j] / L.rho_of_x(pn[j] / SQ2, par, tab, 0.0)[0] for j in range(Np1)])
    uL = np.array([YL[k] / L.rho_of_x(-mgrid[k] / SQ2, par, tab, 0.0)[0] for k in range(Np1)])
    uL[0] = uR[0] = YR[0] / ch.rho_c
    diag = march_M(uL, uR, h, Vx, Mx, off, mscale)
    t = SQ2 * pn[:Np1]
    y1 = ch.rho_c * diag
    t_dn, y_dn = r["t"][0], r["Y"][0]
    sel = (t_dn >= 2.0) & (t_dn <= 19.0) & np.isfinite(y_dn)
    ymax = np.maximum.accumulate(np.abs(y_dn[sel]))
    dev = float(np.max(np.abs(y1[sel] - y_dn[sel]) / ymax))
    return dev, t_dn, y_dn, y1, time.time() - t0


if __name__ == "__main__":
    h = float(next((a.split("=")[1] for a in sys.argv if a.startswith("--h=")), 0.04))
    P = float(next((a.split("=")[1] for a in sys.argv if a.startswith("--P=")), 6.0))
    f_coef = m_coeff_funcs(-1.0)
    for name, spec in (("A0", dict(a0=1e-3)), ("A1R", dict(a1R=1e-3)), ("A1L", dict(a1L=1e-3))):
        for ms in (1.0, 0.0, -1.0):
            dev, t, y, y1, sec = run_class(spec, h, P, ms, f_coef)
            print(f"{name} Mscale={ms:+.0f}: dev/running max = {dev:.3e}  ({sec:.0f} s)  Y_dn(end)={y[-1]:.4e} Y_1d(end)={y1[-1]:.4e}", flush=True)
