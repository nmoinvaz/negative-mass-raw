"""dev version of the analytic mode builder (to become part of evolve_families.py)"""
import sys, os, math, time
sys.path.insert(0, os.path.expanduser("~/w240/notes/black_universe")); sys.path.insert(0, os.path.expanduser("~/w240/notes/wormhole_evolution"))
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import evolve as ev, evolve_potential as ep, stability as sb

SQ2 = math.sqrt(2.0)
rho, W, c = sp.symbols("rho W c")
Y, Yx, N, Xp, Xm, E = sp.symbols("Y Yx N Xp Xm E")
bj = sp.symbols("b0:3"); aj = sp.symbols("a0:3")
As, Aps, Apps = sp.symbols("As Aps Apps")

def ring(Aexpr, mut=()):
    """the derivation on the ring of jets; returns dict of expressions. Aexpr: expression of rho."""
    R = sp.sqrt(rho**2 + 1)
    Ap = sp.diff(Aexpr, rho); Rp = sp.diff(R, rho)
    phi0p = sp.sqrt(2)/(rho**2 + 1)
    s2 = sp.sqrt(2)
    q = 1/R**4 - Ap/(Aexpr*rho*R**2) - 2/(Aexpr*R**2) + W**2/Aexpr**2
    L = (Yx/Aexpr - Ap*Y/(2*Aexpr))/Rp
    if "L_sign" in mut: L = (Yx/Aexpr + Ap*Y/(2*Aexpr))/Rp
    Yxx = (2*Aexpr/rho)*Yx + Aexpr**2*q*Y
    def Dx0(e):
        e = sp.sympify(e)
        return sp.diff(e, rho)*Aexpr + sp.diff(e, Y)*Yx + sp.diff(e, Yx)*Yxx
    kN = 1 if "N_coef" not in mut else sp.Rational(1, 2)
    DN = Dx0(L) - Dx0(2*Y/R) + 2*kN*Ap*L
    S0 = (L - N)/2
    DXm = s2*S0 - W*Xm
    DXp = W*Xp - s2*S0
    if "S0_sign" in mut: DXp = W*Xp + s2*S0
    def Dx(e):
        e = sp.sympify(e)
        return Dx0(e) + sp.diff(e, N)*DN + sp.diff(e, Xp)*DXp + sp.diff(e, Xm)*DXm
    def Dp(e):
        e = sp.sympify(e)
        return (Dx(e) + W*E*sp.diff(e, E))/s2 + sum(sp.diff(e, bj[k])*bj[k+1] for k in range(2))
    def Dm(e):
        e = sp.sympify(e)
        return (-Dx(e) + W*E*sp.diff(e, E))/s2 + sum(sp.diff(e, aj[k])*aj[k+1] for k in range(2))
    xp_ = Xp*E + bj[0]; xm_ = Xm*E + aj[0]
    xix = (xp_ - xm_)/s2
    sg = -1 if "xi_sign" in mut else 1
    dr = E*Y + sg*xix*Aexpr*Rp
    dph = xix*Aexpr*phi0p
    hpm = -Aexpr*(N + L)*E + (-xp_*Dp(Aexpr) - xm_*Dm(Aexpr) - Aexpr*(Dp(xp_) + Dm(xm_)))
    return dict(L=L, DN=DN, S0=S0, df=hpm/Aexpr, dr=dr, dph=dph, xix=xix, R=R, Rp=Rp, phi0p=phi0p)

def numeric_funcs(mut=()):
    Af = sp.Function("A")(rho)
    rg = ring(Af, mut)
    def tosym(e):
        e = e.subs(sp.Derivative(Af, (rho, 3)), sp.Symbol("Appps"))
        e = e.subs(sp.Derivative(Af, (rho, 2)), Apps).subs(sp.Derivative(Af, rho), Aps).subs(Af, As)
        return e
    out = {}
    base = (rho, As, Aps, Apps, W, Y, Yx)
    out["L"] = sp.lambdify(base, tosym(rg["L"]), "numpy")
    out["DN"] = sp.lambdify(base, tosym(rg["DN"]), "numpy")
    return rg, tosym, out

class Profile:
    """#212's Y(x) of the growing mode on the whole static region, Y = 1 at rho = rho_c, and the gauge functions N, Xi+-"""
    def __init__(self, c, rc=1.0, W=None, X=30.0, mut=()):
        self.c, self.rc = c, rc
        self.mut = mut
        self.mem = ep.Member(c)
        self.fam = sb.Fam(c, "R2")
        fam, mem = self.fam, self.mem
        if W is None:
            W0 = ev.W212[c]
            f = lambda w: sb.mismatch(fam, w)
            lo, hi = W0*(1 - 1e-6), W0*(1 + 1e-6)
            assert f(lo)*f(hi) < 0
            W = brentq(f, lo, hi, xtol=1e-15, rtol=1e-14)
        self.W = W
        if "W_off" in mut: self.W = W*1.1
        Wv = self.W
        p = fam.res
        # left branch: horizon outward in zeta
        s0 = np.array([math.log(p["z0"]), 1.0, Wv])
        evL = lambda x, s: fam.rh + math.exp(s[0]) - rc
        evL.terminal = True; evL.direction = 1
        self.solL = solve_ivp(sb.rhs_zeta(fam, W), [0.0, 1e3], s0, method="DOP853", rtol=1e-13, atol=[1e-13, 1e-300, 1e-300], dense_output=True, events=evL)
        self.xl_end = self.solL.t[-1]
        # right branch: from large rho inward
        r0 = max(p["rmax0"], p["rmaxW"]/W)
        lg = -W - fam.Vhat(r0)/(2*W)
        s2 = np.array([r0, 1.0, fam.A(r0)/r0 + lg]); s2[1:] /= np.hypot(s2[1], s2[2])
        evR = lambda x, s: s[0] - rc
        evR.terminal = True; evR.direction = -1
        self.solR = solve_ivp(sb.rhs_x(fam, W), [0.0, -1e3], s2, method="DOP853", rtol=1e-13, atol=[1e-13, 1e-300, 1e-300], dense_output=True, events=evR)
        self.xr_end = self.solR.t[-1]
        yl = self.solL.sol(self.xl_end); yr = self.solR.sol(self.xr_end)
        self.sl, self.sr = 1.0/yl[1], 1.0/yr[1]
        self.mismatch = abs(yl[2]/yl[1] - yr[2]/yr[1])/abs(yl[2]/yl[1])
        self.rg, self.tosym, self.nf = numeric_funcs(mut)
        self.nf = self.nf
        rg, ts = self.rg, self.tosym
        base = (rho, As, Aps, Apps, W_, Y, Yx)
        self.df_syms = (rho, As, Aps, Apps, W_, Y, Yx, N, Xp, Xm, E, bj[0], bj[1], aj[0], aj[1])
        dfe = ts(rg["df"])
        self.bsolve = sp.lambdify(self.df_syms, sp.solve(dfe, bj[1])[0], "numpy")
        self.asolve = sp.lambdify(self.df_syms, sp.solve(dfe, aj[1])[0], "numpy")
        self.xmax = X/SQ2 + 1.0
        self.K = mem.K
        self.passes()

    def geom(self, z, r):
        A = z*self.mem.a_over_z(z)
        Ap = self.mem.Ap(r)
        App = 2*self.c + 2*self.mem.K*(np.arctan(r) + r/(1 + r*r))
        return A, Ap, App

    def Yf(self, x):
        """(z, rho, Y, Yx) at absolute tortoise coordinates x (array)"""
        x = np.atleast_1d(np.asarray(x, float))
        z = np.empty_like(x); r = np.empty_like(x); Yv = np.empty_like(x); Yxv = np.empty_like(x)
        m = x <= 0
        if m.any():
            s = self.solL.sol(x[m] + self.xl_end)
            z[m] = np.exp(s[0]); r[m] = self.fam.rh + z[m]; Yv[m] = s[1]*self.sl; Yxv[m] = s[2]*self.sl
        if (~m).any():
            s = self.solR.sol(x[~m] + self.xr_end)
            r[~m] = s[0]; z[~m] = r[~m] - self.fam.rh; Yv[~m] = s[1]*self.sr; Yxv[~m] = s[2]*self.sr
        return z, r, Yv, Yxv

    def fields(self, x):
        z, r, Yv, Yxv = self.Yf(x)
        A, Ap, App = self.geom(z, r)
        L = self.nf["L"](r, A, Ap, App, self.W, Yv, Yxv)
        DN = self.nf["DN"](r, A, Ap, App, self.W, Yv, Yxv)
        return z, r, A, Ap, App, Yv, Yxv, L, DN

    def passes(self):
        Wv = self.W
        xs, xe = -self.xmax, self.xmax
        # N backward from xe with N(xe) = 0
        def fN(x, y):
            return [self.fields(x)[8][0]]
        self.solN = solve_ivp(fN, [xe, xs], [0.0], method="DOP853", rtol=1e-12, atol=1e-14, dense_output=True)
        Nf = lambda x: self.solN.sol(x)[0]
        # Xi- forward from xs: local particular solution at xs
        z, r, A, Ap, App, Yv, Yxv, L, DN = [v[0] for v in self.fields(np.array([xs]))]
        A1 = 2*self.mem.kappa
        Nx = Nf(np.array([xs]))[0]
        n1 = DN/(Wv - A1)
        n0 = Nx - n1
        s1 = (L - n1)/2; s0 = -n0/2
        xim0 = SQ2*s1/(2*Wv - A1) + SQ2*s0/Wv
        def fXm(x, y):
            f = self.fields(np.array([x]))
            S0 = (f[7][0] - Nf(x))/2
            return [SQ2*S0 - Wv*y[0]]
        self.solXm = solve_ivp(fXm, [xs, xe], [xim0], method="DOP853", rtol=1e-12, atol=1e-14, dense_output=True)
        # Xi+ backward from xe: Xi+(xe) = sqrt2 S0(xe)/(2W)
        f = [v[0] for v in self.fields(np.array([xe]))]
        xip0 = SQ2*((f[7] - 0.0)/2)/(2*Wv)
        def fXp(x, y):
            f = self.fields(np.array([x]))
            S0 = (f[7][0] - Nf(x))/2
            return [Wv*y[0] - SQ2*S0]
        self.solXp = solve_ivp(fXp, [xe, xs], [xip0], method="DOP853", rtol=1e-12, atol=1e-14, dense_output=True)

    def rays(self, h, Nn):
        """delta-hat on the two rays (3, Nn+1) each, in the kernel gauge delta f = 0 on the rays, Y = 1 at the corner."""
        Wv = self.W
        sf = np.arange(0, 2*Nn + 1)*h/2.0
        out = {}
        for ray in ("+", "-"):
            x = (sf/SQ2) if ray == "+" else (-sf/SQ2)
            z, r, A, Ap, App, Yv, Yxv, L, DN = self.fields(x)
            Nv = self.solN.sol(x)[0]; Xpv = self.solXp.sol(x)[0]; Xmv = self.solXm.sol(x)[0]
            Ev = np.exp(Wv*sf/SQ2)           # e^{W t}: t = x on the + ray, t = -x on the - ray
            out[ray] = dict(x=x, z=z, r=r, A=A, Ap=Ap, App=App, Y=Yv, Yx=Yxv, L=L, N=Nv, Xp=Xpv, Xm=Xmv, E=Ev)
        # corner constant u = a'(0) = b'(0)
        c0 = out["+"]
        def args(d, i, b0, b1, a0, a1):
            return (d["r"][i], d["A"][i], d["Ap"][i], d["App"][i], Wv, d["Y"][i], d["Yx"][i], d["N"][i], d["Xp"][i], d["Xm"][i], d["E"][i], b0, b1, a0, a1)
        g = lambda u: self.bsolve(*args(c0, 0, 0.0, 0.0, 0.0, u)) - u
        g0 = g(0.0); u = -g0/(g(1.0) - g0)
        self.u = u
        res = {}
        # + ray: b0' = bsolve(b0, a0 = 0, a1 = u)
        d = out["+"]
        def bl(i, b0):
            return self.bsolve(*args(d, i, b0, 0.0, 0.0, u))
        b = np.zeros(Nn + 1)
        for k in range(Nn):
            i = 2*k
            k1 = bl(i, b[k]); k2 = bl(i + 1, b[k] + 0.5*h*k1); k3 = bl(i + 1, b[k] + 0.5*h*k2); k4 = bl(i + 2, b[k] + h*k3)
            b[k + 1] = b[k] + h/6*(k1 + 2*k2 + 2*k3 + k4)
        xiP = d["Xp"][::2]*d["E"][::2] + b; xiM = d["Xm"][::2]*d["E"][::2]
        xix = (xiP - xiM)/SQ2
        Rp = d["r"][::2]/np.sqrt(d["r"][::2]**2 + 1); R_x = d["A"][::2]*Rp
        dphi0p = SQ2/(d["r"][::2]**2 + 1)
        res["+"] = np.array([d["Y"][::2]*d["E"][::2] + xix*R_x, np.zeros(Nn + 1), xix*d["A"][::2]*dphi0p])
        d = out["-"]
        def al(i, a0):
            return self.asolve(*args(d, i, 0.0, u, a0, 0.0))
        a = np.zeros(Nn + 1)
        for k in range(Nn):
            i = 2*k
            k1 = al(i, a[k]); k2 = al(i + 1, a[k] + 0.5*h*k1); k3 = al(i + 1, a[k] + 0.5*h*k2); k4 = al(i + 2, a[k] + h*k3)
            a[k + 1] = a[k] + h/6*(k1 + 2*k2 + 2*k3 + k4)
        xiP = d["Xp"][::2]*d["E"][::2]; xiM = d["Xm"][::2]*d["E"][::2] + a
        xix = (xiP - xiM)/SQ2
        Rp = d["r"][::2]/np.sqrt(d["r"][::2]**2 + 1); R_x = d["A"][::2]*Rp
        dphi0p = SQ2/(d["r"][::2]**2 + 1)
        res["-"] = np.array([d["Y"][::2]*d["E"][::2] + xix*R_x, np.zeros(Nn + 1), xix*d["A"][::2]*dphi0p])
        self.aux = out
        return res["+"], res["-"]
W_ = W
