"""dev 4: planar analog (iota = 0) of the complex pair: does Re(c e^{k1 (x + 2 i rho)}) + v solve it?"""
import sys, time, itertools
sys.argv = [sys.argv[0]]
sys.path.insert(0, "/home/nathan/Source/negative-mass-i181/notes/warp")
import sympy as sp
import sum_products as S
E = S.E_SYM
A0,A1,A2,B0,B1,B2,a0,a1,a2,b0,b1,b2,v = S.A0,S.A1,S.A2,S.B0,S.B1,S.B2,S.a0,S.a1,S.a2,S.b0,S.b1,S.b2,S.v
k1,k2,z1,z2,io,t,p,q = sp.symbols("k1 k2 z1 z2 io t p q")
sub = {A0: z1, A1: k1*z1, A2: k1**2*z1, B0: z2, B1: k2*z2, B2: k2**2*z2}
Ec = sp.expand(E.subs(sub, simultaneous=True))
P = sp.Poly(Ec, z1, z2)
# generic complex pair: all (i,j) classes separate (a != 0).  k2 = conj(k1): treat k1, k2 independent symbols.
# planar branch: a1 = lam a0, a2 = lam^2 a0, b1 = mu b0, b2 = mu^2 b0
for lam, mu in [(2*sp.I*k1, 2*sp.I*k2), (2*sp.I*k1, -2*sp.I*k2), (-2*sp.I*k1, 2*sp.I*k2), (-2*sp.I*k1, -2*sp.I*k2)]:
    sb = {a1: lam*a0, a2: lam**2*a0, b1: mu*b0, b2: mu**2*b0}
    eqs = []
    for (i, j), cc in P.terms():
        e = sp.expand(cc.subs(sb))
        # a0^i b0^j factor
        e = sp.cancel(e / (a0**i * b0**j)) if (i or j) else e
        eqs.append(sp.factor(e))
    eqs = [e for e in eqs if e != 0]
    G = sp.groebner([sp.expand(e) for e in eqs] + [a0*b0*t - 1], t, a0, b0, v, k1, k2, order="grevlex")
    print("lam, mu =", lam, mu, "->", G.exprs[:6], len(G.exprs))
