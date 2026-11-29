# dev 4: x-side of the dim-1 case, own sympy
import sympy as sp, time
src = open('d02_sigma.py').read().split("s0,s1,s2,s3 =")[0]
exec(src)   # symbols, Ep (in R, PP, S)
x = sp.Symbol('x',positive=True)
k,b1,b2,lam = sp.symbols('k b1 b2 lam')
def jets(Ax,Bx):
    d={}
    for i,(f,n) in enumerate([(Ax,'A'),(Bx,'B')]):
        for j in range(3):
            d[sp.Symbol(f'{n}{j}')]=sp.diff(f,x,j)
    return d
f11 = sp.Poly(Ep,R,PP,S).coeff_monomial(R**3)
f12 = sp.Poly(Ep,R,PP,S).coeff_monomial(R**4)
fR2P= sp.Poly(Ep,R,PP,S).coeff_monomial(R**2*PP)
# factorization of f12
print('f12 factored', sp.factor(f12))
for s in [sp.Rational(1,2), -sp.Rational(2,5), sp.Rational(1,3), -sp.Rational(1,5), 2]:
    Ax = x**s
    print('A = x^',s,' f12 =', sp.simplify(f12.subs(jets(Ax,sp.Integer(0)))))
# indicial polynomials: f11 on B = x^a
a = sp.Symbol('a')
for s in [sp.Rational(1,2), -sp.Rational(2,5)]:
    Ax = x**s
    Bx = x**a
    val = sp.simplify(f11.subs(jets(Ax,Bx))/ x**(a+4*s-2-sp.Rational(1,1)+0))
    val = sp.simplify(sp.powsimp(sp.expand_power_base(f11.subs(jets(Ax,Bx)),force=True),force=True))
    # divide by pure power: find exponent
    ex = sp.simplify(sp.log(val.subs(a,0)) ) if False else None
    ind = sp.factor(sp.simplify(val/ x**sp.simplify(sp.degree(1,x) if False else 0)))
    print('s=',s,'f11[x^a] =',sp.factor(val))
    print('  fR2P =', sp.simplify(fR2P.subs(jets(Ax,sp.Integer(0)))))
