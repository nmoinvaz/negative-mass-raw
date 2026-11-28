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
Ep2 = sp.expand(Ep.subs(a1**2,P)); 
Ep2 = sp.expand(sp.Poly(Ep,a1).as_expr().subs({a1:sp.sqrt(P)}))
Ep2 = sp.expand(Ep2.subs({a0:R,a2:Sx}))
y = sp.symbols('y',positive=True)  # y = x^(1/2)... use x = y^2
k,b1_,b2_ = sp.symbols('k beta1 beta2')
x=y**2
def run(Af, Bf, label):
    dx = lambda f: sp.diff(f,y)/(2*y)   # d/dx = (1/(2y)) d/dy
    sub={A0:Af,A1:dx(Af),A2:dx(dx(Af)),B0:Bf,B1:dx(Bf),B2:dx(dx(Bf))}
    e = sp.expand(sp.simplify(Ep2.subs(sub, simultaneous=True)))
    # collect in powers of y
    e = sp.expand(e)
    Pl = sp.Poly(e*y**60, y)   # clear negative powers
    cs = [c for m,c in Pl.terms()]
    print(label, "x-power classes:", len(cs))
    return cs
cs = run(y, k*y**5 + b1_*y + b2_/y, "A=x^(1/2)")
G=[sp.factor(c) for c in cs]
for g in G[:40]: print(g)
