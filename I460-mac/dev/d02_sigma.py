# dev 2: the sigma system, by hand-style elimination, own sympy
import sympy as sp
exec(open('d01_eprime.py').read().split("print('rem'")[0])  # reuse symbols and E
Ep = sp.expand(sp.div(sp.Poly(E,a1), sp.Poly(a1**2,a1))[0].as_expr().subs(a1,sp.sqrt(sp.Symbol('PP',positive=True))))
PP = sp.Symbol('PP',positive=True)
Ep = sp.expand(Ep)
print('has sqrt?', Ep.has(sp.sqrt(PP)))
s0,s1,s2,s3 = sp.symbols('s0:4')
sig = s0+s1*R+s2*R**2+s3*PP
G = sp.expand(Ep.subs(S,sig))
Pl = sp.Poly(G,R,PP)
eqs = {m:sp.factor(c) for m,c in Pl.terms()}
for m in sorted(eqs): print(m,eqs[m])
print(len(eqs),'equations')
