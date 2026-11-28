import sys, time, subprocess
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
s0,s1,s2,s3,t = sp.symbols('s0 s1 s2 s3 t')
sig = s0+s1*R+s2*R**2+s3*P
e = sp.expand(Ep2.subs(Sx,sig))
eqs=[c for m,c in sp.Poly(e,R,P).terms()]
def sing(eqs, vars_, sat=None, mod=0):
    names=[str(x) for x in vars_]
    s = f"ring r = {mod},({','.join(names)}),dp;\noption(redSB);\nideal I = " + ",\n".join(str(sp.expand(q)).replace('**','^') for q in eqs) + ";\n"
    s += "ideal J = std(I);\nprint(J[1]);\nprint(size(J));\nquit;\n"
    t0=time.time()
    out = subprocess.run(['/usr/bin/Singular','-q'],input=s,capture_output=True,text=True,timeout=3000)
    return out.stdout.strip(), out.stderr.strip()[:300], time.time()-t0
vars_=[t,A0,A1,A2,B0,B1,B2,s0,s1,s2,s3]
print(sing(eqs+[t*A0*A1-1], vars_))
# additive (no A1 saturation): A0 only
vars2=[t,A0,A1,A2,B0,B1,B2,s0,s1,s2,s3]
o=sing(eqs+[t*A0-1], vars2)
print(o)
