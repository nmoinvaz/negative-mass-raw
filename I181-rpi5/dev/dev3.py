"""dev 3: complex pair k1 = a+ib, k2 = conj: coefficient classes of E; branch lambda with iota = 0 (planar) and iota free."""
import sys, time
sys.argv = [sys.argv[0]]
sys.path.insert(0, "/home/nathan/Source/negative-mass-i181/notes/warp")
import sympy as sp
import sum_products as S
E = S.E_SYM
A0,A1,A2,B0,B1,B2,a0,a1,a2,b0,b1,b2,v = S.A0,S.A1,S.A2,S.B0,S.B1,S.B2,S.a0,S.a1,S.a2,S.b0,S.b1,S.b2,S.v
k1,k2,z1,z2,io,lam,mu,t = sp.symbols("k1 k2 z1 z2 io lam mu t")
sub = {A0: z1, A1: k1*z1, A2: k1**2*z1, B0: z2, B1: k2*z2, B2: k2**2*z2}
Ec = sp.expand(E.subs(sub, simultaneous=True))
P = sp.Poly(Ec, z1, z2)
print("monomials:", len(P.terms()))
c60 = P.coeff_monomial(z1**6)
print("c60 =", sp.factor(c60))
c40 = P.coeff_monomial(z1**4)
print("c40 =", sp.factor(c40))
# branch: R1 = c e^{lam rho}: a0 = 1 (times c e^{lam rho}), a1 = lam, a2 = lam^2 + lam*io
for name, rel in [("2ik1: lam^2 = -4 k1^2", lam**2 + 4*k1**2), ("i sqrt5 k1: lam^2 = -5 k1^2", lam**2 + 5*k1**2)]:
    cls = []
    for i in range(0, 7):
        ci = P.coeff_monomial(z1**i)
        if ci == 0: continue
        e = sp.expand(ci.subs({a0: 1, a1: lam, a2: lam**2 + lam*io}))
        cls.append((i, sp.Poly(e, io)))
    print(name)
    for i, pe in cls:
        print("  z1^%d: coefficients in io:" % i, [sp.factor(sp.rem(cc, rel, lam)) for cc in pe.all_coeffs()])
    polys = []
    for i, pe in cls:
        polys += [sp.expand(cc) for cc in pe.all_coeffs()]
    G = sp.groebner(polys + [rel, t*lam*k1 - 1], t, lam, k1, v, order="grevlex")
    print("  Groebner with relation and t*lam*k1 - 1:", G.exprs)
    # planar: io = 0
    polys0 = [sp.expand(pe.as_expr().subs(io, 0)) for i, pe in cls]
    G0 = sp.groebner(polys0 + [rel, t*lam*k1 - 1], t, lam, k1, v, order="grevlex")
    print("  planar (io = 0):", G0.exprs)
