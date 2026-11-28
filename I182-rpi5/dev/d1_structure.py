import sys
sys.path.insert(0,'/home/nathan/Source/negative-mass-i182/notes/warp')
argv0=sys.argv[:]; sys.argv=[argv0[0]]
import sum_products as S
sys.argv=argv0
import sympy as sp
from sympy import symbols
A0,A1,A2,B0,B1,B2,a0,a1,a2,b0,b1,b2,v = S.A0,S.A1,S.A2,S.B0,S.B1,S.B2,S.a0,S.a1,S.a2,S.b0,S.b1,S.b2,S.v
E = S.E_SYM.subs({b0:1,b1:0,b2:0})
E = sp.expand(E)
print(len(sp.Poly(E,*S.XV,a0,a1,a2,v).terms()))
# group by rho monomials in (a0,a1,a2)
P = sp.Poly(E, a0,a1,a2)
for mon,co in sorted(P.terms()):
    print(mon, len(sp.Poly(co,*S.XV,v).terms()))
