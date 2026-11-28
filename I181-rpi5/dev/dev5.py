"""dev 5: k = 0 double root (1, x): x-coefficients, b1^6, remaining q_m, comparator E_add; wronskian of the real pair."""
import sys, time
sys.argv = [sys.argv[0]]
sys.path.insert(0, "/home/nathan/Source/negative-mass-i181/notes/warp")
import sympy as sp
import sum_products as S
import det_classify as dc
E = S.E_SYM
A0,A1,A2,B0,B1,B2,a0,a1,a2,b0,b1,b2,v = S.A0,S.A1,S.A2,S.B0,S.B1,S.B2,S.a0,S.a1,S.a2,S.b0,S.b1,S.b2,S.v
x, c = sp.symbols("x c")
Ex = sp.expand(E.subs({A0: 1, A1: 0, A2: 0, B0: x, B1: 1, B2: 0}, simultaneous=True))
P = sp.Poly(Ex, x)
print("degree in x:", P.degree())
for (m,), cc in sorted(P.terms()):
    print(m, sp.factor(cc))
Ec = sp.expand(Ex.subs({b0: c, b1: 0, b2: 0}))
print("with b0=c, b1=b2=0:", sp.factor(Ec))
comp = sp.expand(Ec - 4*a1**2*dc.E_add_poly(c*x + v, c, 0, a0, a1, a2))
print("comparator difference:", comp)
# wronskian of the real pair from R1~ = c e^{lam rho}
r = sp.symbols("rho", real=True)
cr, ci, lr, li = sp.symbols("c_r c_i l_r l_i", real=True)
R1 = (cr + sp.I*ci)*sp.exp((lr + sp.I*li)*r)
Pp = R1 + sp.conjugate(R1)
Qq = sp.I*(R1 - sp.conjugate(R1))
W = sp.simplify(sp.expand(Pp*sp.diff(Qq, r) - Qq*sp.diff(Pp, r)))
print("W_rho =", sp.factor(sp.simplify(W)))
