"""dev 2: double root, R2 = c constant (b1 = b2 = 0): coefficient list and Groebner basis."""
import sys, time
sys.argv = [sys.argv[0]]
sys.path.insert(0, "/home/nathan/Source/negative-mass-i181/notes/warp")
import sympy as sp
import sum_products as S
E = S.E_SYM
A0,A1,A2,B0,B1,B2,a0,a1,a2,b0,b1,b2,v = S.A0,S.A1,S.A2,S.B0,S.B1,S.B2,S.a0,S.a1,S.a2,S.b0,S.b1,S.b2,S.v
k, x, z, c, t = sp.symbols("k x z c t")
sub = {A0: z, A1: k*z, A2: k**2*z, B0: x*z, B1: (1+k*x)*z, B2: (2*k+k**2*x)*z}
Ed = sp.expand(E.subs(sub, simultaneous=True).subs({b0: c, b1: 0, b2: 0}))
P = sp.Poly(Ed, z, x)
coefs = {m: sp.factor(cc) for m, cc in P.terms()}
for m in sorted(coefs): print(m, coefs[m])
t0=time.time()
polys = [sp.expand(cc) for cc in dict(P.terms()).values()]
G = sp.groebner(polys + [t*c*a1 - 1], t, a0, a1, a2, c, v, k, order="grevlex")
print("generic k (k a parameter variable, saturate c a1):", G.exprs, time.time()-t0)
G = sp.groebner(polys + [t*c*a1*k - 1], t, a0, a1, a2, c, v, k, order="grevlex")
print("saturate c a1 k:", G.exprs, time.time()-t0)
