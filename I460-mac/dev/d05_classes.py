# dev 5: E' on the B family, classes in powers of x, unit ideal with t*P-1 (own sympy)
import sympy as sp, time
src = open('d02_sigma.py').read().split("s0,s1,s2,s3 =")[0]
exec(src)
y = sp.Symbol('y',positive=True)
k,b1,b2,t = sp.symbols('k b1 b2 t')
cases = {
 'half':  dict(A=y,        B=k*y**5+b1*y+b2/y,         x=y**2),
 'm25':   dict(A=y**-2,    B=k*y**8+b1/y+b2/y**2,      x=y**5),
}
for name,c in cases.items():
    xs = c['x']; dx = lambda f: sp.diff(f,y)/sp.diff(xs,y)
    jet = {}
    for nm,f in (('A',c['A']),('B',c['B'])):
        g=f
        for j in range(3):
            jet[sp.Symbol(f'{nm}{j}')]=sp.simplify(g); g=dx(g)
    E = sp.expand(Ep.subs(jet))
    # E is a Laurent poly in y; collect
    E = sp.expand(E)
    pw = sp.Poly(sp.expand(E*y**200),y)
    classes = {m[0]-200:sp.factor(co) for m,co in pw.terms()}
    print(name,len(classes),'distinct powers of y (x=y^2 or y^5):',sorted(classes))
    top = max(classes)
    print('  leading class (y^%d):'%top, classes[top])
    print('  class at k=0 with b1=b2=0:', sp.factor(sum(classes.values()).subs({k:0,b1:0,b2:0})) )
    polys=[sp.expand(sp.numer(sp.together(v))) for v in classes.values()]+[t*PP-1]
    t0=time.time()
    G=sp.groebner(polys,t,R,PP,S,k,b1,b2,order='grevlex')
    print('  groebner:',G.exprs,round(time.time()-t0,1),'s')
