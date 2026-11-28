"""dev 1: structure of E for the double-root x-side (e^{kx}, x e^{kx}) and the complex pair."""
import sys, time
sys.argv = [sys.argv[0]]
sys.path.insert(0, "/home/nathan/Source/negative-mass-i181/notes/warp")
import sympy as sp
import sum_products as S
E = S.E_SYM
A0,A1,A2,B0,B1,B2,a0,a1,a2,b0,b1,b2,v = S.A0,S.A1,S.A2,S.B0,S.B1,S.B2,S.a0,S.a1,S.a2,S.b0,S.b1,S.b2,S.v
k, x, z = sp.symbols("k x z")
# double root: X1 = e^{kx}, X2 = x e^{kx}
sub = {A0: z, A1: k*z, A2: k**2*z, B0: x*z, B1: (1+k*x)*z, B2: (2*k+k**2*x)*z}
t0=time.time()
Ed = sp.expand(E.subs(sub, simultaneous=True))
P = sp.Poly(Ed, z, x)
print("terms (z,x):", len(P.terms()), time.time()-t0)
mons = sorted(P.monoms())
print("monomials z^n x^m:", mons)
# top coefficient
for (n,m) in [(6,6),(6,5),(6,0),(0,6)]:
    c = P.coeff_monomial(z**n*x**m)
    print((n,m), sp.factor(c))
