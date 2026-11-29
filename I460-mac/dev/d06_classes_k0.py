# dev 6: with k = 0 the classes of E' on the B family
import sympy as sp
src = open('d05_classes.py').read().split("for name,c in cases.items():")[0]
exec(src)
for name,c in cases.items():
    xs = c['x']; dx = lambda f: sp.diff(f,y)/sp.diff(xs,y)
    jet = {}
    for nm,f in (('A',c['A']),('B',c['B'].subs(k,0))):
        g=f
        for j in range(3):
            jet[sp.Symbol(f'{nm}{j}')]=sp.simplify(g); g=dx(g)
    E = sp.expand(Ep.subs(jet))
    pw = sp.Poly(sp.expand(E*y**200),y)
    classes = {m[0]-200:sp.factor(co) for m,co in sorted(pw.terms(),reverse=True)}
    print(name)
    for e,cl in classes.items(): print('  y^%d:'%e, cl)
