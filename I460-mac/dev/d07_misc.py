# dev 7: compact form, gauge, reflection, explicit-u check, planted additive family (own sympy)
import sympy as sp
src = open('d02_sigma.py').read().split("s0,s1,s2,s3 =")[0]
exec(src)
# compact form
m = 2*A0*B1+A1*B0
yv = 3*A0*A1*R+m
Th = ux**2+u*uxx
U1 = A1**2+A0**4*PP+2*A0**2*Th
U2 = yv**2+A0**4*PP-2*A0**2*Th
U3 = A0**3*S+A1*yv
print('compact form:', sp.expand(U1*U2-U3**2-A0**2*Ep)==0)
# gauge
kap=sp.Symbol('kappa')
lhs = Ep.subs({A0:kap*A0,A1:kap*A1,A2:kap*A2},simultaneous=True)
rhs = kap**2*Ep.subs({R:kap*R,PP:kap**2*PP,S:kap*S},simultaneous=True)
print('gauge:', sp.expand(lhs-rhs)==0)
# reflection
refl = Ep.subs({A1:-A1,B1:-B1},simultaneous=True)
print('reflection:', sp.expand(refl-Ep)==0)
# explicit u at exact points
x,rho = sp.symbols('x rho',positive=True)
Ax = 1+x**2/3+x**3; Bx = 2-x+x**2/5; Rr = rho**3/7+rho**2-3*rho+sp.Rational(1,2)
uu = Ax*Rr+Bx
def Dform(uf):
    ux_=sp.diff(uf,x); uxx_=sp.diff(uf,x,2); ur_=sp.diff(uf,rho); uxr_=sp.diff(uf,x,rho)
    lap_=sp.diff(uf,rho,2)+ur_/rho
    P_=-(ux_**2+uf*uxx_); Q_=-lap_/2; Z_=uxr_/2; Y_=ux_*ur_+uf*uxr_/2; h_=ur_**2/2
    return h_*(h_**2-P_**2-Q_**2+Y_**2+Z_**2)-P_*(Y_**2-Z_**2)+2*Q_*Y_*Z_
D8 = 8*Dform(uu)
jet={A0:Ax,A1:sp.diff(Ax,x),A2:sp.diff(Ax,x,2),B0:Bx,B1:sp.diff(Bx,x),B2:sp.diff(Bx,x,2),
     R:Rr,PP:sp.diff(Rr,rho)**2,S:sp.diff(Rr,rho,2)+sp.diff(Rr,rho)/rho}
rhs = sp.diff(Rr,rho)**2*Ep.subs(jet)
for pt in [(sp.Rational(1,2),sp.Rational(3,2)),(sp.Rational(7,3),sp.Rational(2,5)),(2,3)]:
    d = sp.simplify((D8-rhs).subs({x:pt[0],rho:pt[1]}))
    print('explicit u at',pt,'8D - R\'^2 E\' =',d)
# planted additive
c = sp.Rational(3,10)
add = sp.expand(Ep.subs({A0:1,A1:0,A2:0,B1:c,B2:0}))
print('additive E\' - ((P+2c^2)^2 - S^2) with B0 free:', sp.expand(add-((PP+2*c**2)**2-S**2)))
