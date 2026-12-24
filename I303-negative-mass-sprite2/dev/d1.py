import sympy as sp
V,U=sp.symbols('V U'); eps=-1; Pi=-V*U
rr,r1,r2,F1,F2,p1,p2,E,V0,V1,V2,s,x=sp.symbols('rr r1 r2 F1 F2 p1 p2 E V0 V1 V2 s x')
a,aV,aU,aVV,aVU,aUU,d,dV,dU,e,eV,eU=sp.symbols('a aV aU aVV aVU aUU d dV dU e eV eU')
rV=-U*r1; rU=-V*r1; pV=-U*p1; pU=-V*p1; FV=-U*F1; FU=-V*F1
Rr,Rp,Rm,PHp,PHm=sp.symbols('Rr Rp Rm PHp PHm')
Vq=V0+V1*x+V2*x**2/2; Vpq=V1+V2*x
Fr=-(Rp*Rm+E/2)/Rr+Vq*Rr*E/2
Ff=-2*(Rp*Rm+E/2)/Rr**2+eps*PHp*PHm
Fp=-(Rp*PHm+Rm*PHp)/Rr-sp.Rational(eps,2)*E*Vpq
pert={Rr:rr+s*a,Rp:rV+s*aV,Rm:rU+s*aU,E:E*sp.exp(-s*d),PHp:pV+s*eV,PHm:pU+s*eU,x:s*e}
def lin(Fx): return sp.expand(sp.diff(Fx.subs(pert,simultaneous=True),s).subs(s,0))
Lr,Lf,Lp=[lin(z) for z in (Fr,Ff,Fp)]
CVV=aVV+FV*aV+dV*rV+sp.Rational(eps,2)*(a*pV**2+2*rr*pV*eV)
# Phi
al=rr*(Pi*F1-1); ga=eps*rr**2*Pi*p1; ze=rr*Pi*r1
Phi=al*a+rr*V*aV+rr*U*aU+ga*e+ze*d   # V*r (not r V) fine
# note r*V*dr_V : coefficient is rr*V
# total derivative d/dV
def DV(ex):
    ex=sp.sympify(ex)
    out=sp.diff(ex,V)
    out+=sp.diff(ex,rr)*rV+sp.diff(ex,r1)*(-U*r2)+sp.diff(ex,F1)*(-U*F2)+sp.diff(ex,p1)*(-U*p2)
    out+=sp.diff(ex,E)*(-FV*E)+sp.diff(ex,V0)*V1*pV+sp.diff(ex,V1)*V2*pV
    out+=sp.diff(ex,a)*aV+sp.diff(ex,aV)*aVV+sp.diff(ex,aU)*aVU+sp.diff(ex,e)*eV+sp.diff(ex,d)*dV
    return out
def DU(ex):
    ex=sp.sympify(ex)
    out=sp.diff(ex,U)
    out+=sp.diff(ex,rr)*rU+sp.diff(ex,r1)*(-V*r2)+sp.diff(ex,F1)*(-V*F2)+sp.diff(ex,p1)*(-V*p2)
    out+=sp.diff(ex,E)*(-FU*E)+sp.diff(ex,V0)*V1*pU+sp.diff(ex,V1)*V2*pU
    out+=sp.diff(ex,a)*aU+sp.diff(ex,aU)*aUU+sp.diff(ex,aV)*aVU+sp.diff(ex,e)*eU+sp.diff(ex,d)*dU
    return out
dPV=DV(Phi); dPU=DU(Phi)
CUU=aUU+FU*aU+dU*rU+sp.Rational(eps,2)*(a*pU**2+2*rr*pU*eU)
sub1={aVV:sp.solve(CVV,aVV)[0], aUU:sp.solve(CUU,aUU)[0], aVU:Lr}
dPV=sp.expand(dPV.subs(sub1)); dPU=sp.expand(dPU.subs(sub1))
# background
r2ev=sp.solve(sp.Eq(-r1-Pi*r2,-(-Pi*r1**2+E/2)/rr+V0*rr*E/2),r2)[0]
F2ev=sp.solve(sp.Eq(-F1-Pi*F2,-2*(-Pi*r1**2+E/2)/rr**2+eps*(-Pi)*p1**2),F2)[0]
p2ev=sp.solve(sp.Eq(-p1-Pi*p2,-(-2*Pi*r1*p1)/rr-sp.Rational(eps,2)*E*V1),p2)[0]
r2con=-F1*r1-sp.Rational(eps,2)*rr*p1**2
F1sol=sp.solve(sp.Eq(r2ev,r2con),F1)[0]
print('F1 =',F1sol)
def red(ex):
    ex=ex.subs({r2:r2ev,F2:F2ev,p2:p2ev})
    ex=ex.subs(F1,F1sol)
    return sp.simplify(ex)
for nm,ex in (('dV',dPV),('dU',dPU)):
    ex=sp.expand(ex)
    vars_=[a,aV,aU,e,eV,eU,d,dV,dU]
    print(nm)
    for v in vars_:
        c=ex.coeff(v)
        print(' ',v, red(c))
    rest=ex.subs({v:0 for v in vars_})
    print('  rest',red(rest))
