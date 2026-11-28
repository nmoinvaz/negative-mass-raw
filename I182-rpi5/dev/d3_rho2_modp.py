import sys, time
sys.path.insert(0,'/home/nathan/Source/negative-mass-i182/notes/warp')
argv0=sys.argv[:]; sys.argv=[argv0[0]]
import sum_products as S
sys.argv=argv0
import sympy as sp
A0,A1,A2,B0,B1,B2,a0,a1,a2,b0,b1,b2,v = S.A0,S.A1,S.A2,S.B0,S.B1,S.B2,S.a0,S.a1,S.a2,S.b0,S.b1,S.b2,S.v
E = sp.expand(S.E_SYM.subs({b0:1,b1:0,b2:0,v:0}))
Ep = sp.expand(sp.cancel(E/a1**2))
R,P,Sx = sp.symbols('R P S')
Ep2 = sp.expand(sp.Poly(Ep,a1).as_expr().subs({a1:sp.sqrt(P)}))
Ep2 = sp.expand(Ep2.subs({a0:R,a2:Sx}))
# R = rho^2: P = 4R, S = 4
e = sp.expand(Ep2.subs({P:4*R, Sx:4}))
cs = sp.Poly(e,R).all_coeffs()[::-1]
print(len(cs))
for c in cs: print(len(sp.Poly(c,A0,A1,A2,B0,B1,B2).terms()))
# Groebner with saturation by A0*A1: use t
t=sp.symbols('t')
G = sp.groebner(cs+[t*A0*A1-1], t,A2,B2,A0,A1,B0,B1, order='grevlex', modulus=32003)
print(G.exprs[:3], len(G.exprs))
