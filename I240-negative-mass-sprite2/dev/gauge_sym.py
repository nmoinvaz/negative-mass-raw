import sympy as sp, mpmath as mp, random, sys
mp.mp.dps = 50
rho, W, c, Y, Yx, N, Xp, Xm, E = sp.symbols("rho W c Y Yx N Xp Xm E")
bj = sp.symbols("b0:5"); aj = sp.symbols("a0:5")
K = -2*c/sp.pi
A = 1 + c*(rho**2+1) + K*(rho + (rho**2+1)*sp.atan(rho))
R = sp.sqrt(rho**2+1)
Ap = sp.diff(A, rho); Rp = sp.diff(R, rho)
phi0p = sp.sqrt(2)/(rho**2+1)
psi = sp.Symbol("psi")
Vpsi = -c*(2-sp.cos(2*psi)) - K*(sp.Rational(3,2)*sp.sin(2*psi) + psi*(2-sp.cos(2*psi)))
Vf = Vpsi.subs(psi, sp.atan(rho))
V1 = (sp.diff(Vpsi, psi)/sp.sqrt(2)).subs(psi, sp.atan(rho))
V2 = (sp.diff(Vpsi, psi, 2)/2).subs(psi, sp.atan(rho))
s2 = sp.sqrt(2)
q = 1/R**4 - Ap/(A*rho*R**2) - 2/(A*R**2) + W**2/A**2

def build(mut=()):
    L = (Yx/A - Ap*Y/(2*A))/Rp
    if "L_sign" in mut: L = (Yx/A + Ap*Y/(2*A))/Rp
    state = [rho, Y, Yx, N, Xp, Xm, E] + list(bj) + list(aj)
    def Dx_L():
        pass
    # derivation on the ring
    dx_rule = {}
    def Dx(e):
        e = sp.sympify(e)
        out = sp.diff(e, rho)*A + sp.diff(e, Y)*Yx + sp.diff(e, Yx)*((2*A/rho)*Yx + A**2*q*Y)
        out += sp.diff(e, N)*DN + sp.diff(e, Xp)*DXp + sp.diff(e, Xm)*DXm
        return out
    # D_x(N) = D_x(L) - D_x(2Y/R) + 2 A' L, needs D_x of L, Y, rho only (N-free)
    def Dx0(e):
        e = sp.sympify(e)
        return sp.diff(e, rho)*A + sp.diff(e, Y)*Yx + sp.diff(e, Yx)*((2*A/rho)*Yx + A**2*q*Y)
    kN = 1 if "N_coef" not in mut else sp.Rational(1,2)
    DN = Dx0(L) - Dx0(2*Y/R) + 2*kN*Ap*L
    S0 = (L - N)/2
    DXm = s2*S0 - W*Xm
    DXp = W*Xp - s2*S0
    if "S0_sign" in mut: DXp = W*Xp + s2*S0
    def Dp(e):
        e = sp.sympify(e)
        out = (Dx(e) + W*E*sp.diff(e, E))/s2
        out += sum(sp.diff(e, bj[k])*bj[k+1] for k in range(4))
        return out
    def Dm(e):
        e = sp.sympify(e)
        out = (-Dx(e) + W*E*sp.diff(e, E))/s2
        out += sum(sp.diff(e, aj[k])*aj[k+1] for k in range(4))
        return out
    xp_ = Xp*E + bj[0]; xm_ = Xm*E + aj[0]
    xix = (xp_ - xm_)/s2
    dr = E*Y + xix*A*Rp*(-1 if "xi_sign" in mut else 1)
    dph = xix*A*phi0p
    hpp = A*(L-N)*E + 2*(-A)*Dp(xm_)
    hmm = A*(L-N)*E + 2*(-A)*Dm(xp_)
    hpm = -A*(N+L)*E + (-xp_*Dp(A) - xm_*Dm(A) - A*(Dp(xp_)+Dm(xm_)))
    df = hpm/A
    return dict(Dp=Dp, Dm=Dm, dr=dr, dph=dph, df=df, hpp=hpp, hmm=hmm, L=L)

def residuals(mut=()):
    B = build(mut); Dp, Dm = B["Dp"], B["Dm"]
    eta = sp.Symbol("eta")
    eps = -1
    r = R + eta*B["dr"]; f_df = eta*B["df"]; ph = eta*B["dph"]   # phi - phi0 ; f - f0
    f0 = -sp.log(A)
    # derivatives of full fields
    r_p, r_m = Dp(r), Dm(r)
    emf = A*sp.exp(-f_df)                      # e^{-f}
    ph_full = None
    # phi derivatives: phi0 = sqrt2 atan(rho)
    phi0 = s2*sp.atan(rho)
    ph_p, ph_m = Dp(phi0) + Dp(ph), Dm(phi0) + Dm(ph)
    f_p = Dp(f0) + Dp(f_df)
    V = Vf + eta*V1*B["dph"]; V1f = V1 + eta*V2*B["dph"]
    Er = Dm(r_p) + (r_p*r_m + emf/2)/r - sp.Rational(1,2)*V*r*emf
    Ef = Dm(Dp(f0 + f_df)) + 2*(r_p*r_m + emf/2)/r**2 - eps*ph_p*ph_m
    Ep = Dm(Dp(phi0 + ph)) + (r_p*ph_m + r_m*ph_p)/r + sp.Rational(eps,2)*emf*V1f
    Cp = Dp(r_p) + f_p*r_p + r/2*eps*ph_p**2
    f_m = Dm(f0) + Dm(f_df)
    Cm = Dm(r_m) + f_m*r_m + r/2*eps*ph_m**2
    out = {}
    for name, e in (("r+-", Er), ("f+-", Ef), ("phi+-", Ep), ("C++", Cp), ("C--", Cm)):
        e0 = e.subs(eta, 0)
        e1 = sp.diff(e, eta).subs(eta, 0)
        out[name] = (e0, e1)
    out["h++"] = (0, B["hpp"]); out["h--"] = (0, B["hmm"])
    return out, state_syms()

def state_syms():
    return [rho, W, c, Y, Yx, N, Xp, Xm, E] + list(bj) + list(aj)

def evaluate(res, syms, npts=3, seed=1):
    rnd = random.Random(seed)
    worst = {}
    for k, (e0, e1) in res.items():
        for order, e in ((0, e0), (1, e1)):
            if e == 0: continue
            fn = sp.lambdify(syms, e, "mpmath")
            w = mp.mpf(0)
            for _ in range(npts):
                vals = [mp.mpf(rnd.uniform(0.4, 1.8)) for _ in syms]
                vals[2] = mp.mpf(rnd.choice([-1.5, -0.3, -1.01, -2.2]))
                w = max(w, abs(fn(*vals)))
            worst[(k, order)] = w
    return worst
if __name__ == "__main__":
    mut = tuple(sys.argv[1:])
    import time; t0 = time.time()
    res, syms = residuals(mut)
    print("built", time.time()-t0, flush=True)
    w = evaluate(res, syms)
    for k, v in w.items(): print(k, mp.nstr(v, 5))
    print("t", time.time()-t0)
