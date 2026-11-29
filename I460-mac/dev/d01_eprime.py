# dev 1: derive E = 8D at R2 = 1 from D's formula, independent of sum_products_c.py
import sympy as sp
A0,A1,A2,B0,B1,B2 = sp.symbols('A0 A1 A2 B0 B1 B2')
R,a1,S = sp.symbols('R a1 S')   # a0=R, a1=R', a2=S=R''+R'/rho
u   = A0*R+B0
ux  = A1*R+B1
uxx = A2*R+B2
ur  = A0*a1
uxr = A1*a1
lap = A0*S                     # u_rr + u_r/rho
Pm = -(ux**2+u*uxx)
Qm = -sp.Rational(1,2)*lap
Zm = sp.Rational(1,2)*uxr
Ym = ux*ur+sp.Rational(1,2)*u*uxr
hm = sp.Rational(1,2)*ur**2
D = hm*(hm**2-Pm**2-Qm**2+Ym**2+Zm**2)-Pm*(Ym**2-Zm**2)+2*Qm*Ym*Zm
E = sp.expand(8*D)
q,rem = sp.div(sp.Poly(E,a1), sp.Poly(a1**2,a1))
print('rem',rem)
Ep = sp.expand(q.as_expr())
PP = sp.symbols('PP')
Ep = sp.expand(Ep.subs(a1**2,PP))
print('free of a1?',Ep.has(a1))
Pl = sp.Poly(Ep,R,PP,S)
print(len(Pl.terms()),'monomials')
for mon,c in sorted(Pl.terms()):
    print(mon, sp.factor(c))
