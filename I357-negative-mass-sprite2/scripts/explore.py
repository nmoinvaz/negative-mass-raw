import sympy as sp, itertools
P=sp.Matrix([[1,1,0,1],[1,2,1,1],[0,1,2,1],[1,1,1,3]])
print("detP",P.det(), "PINV", P.inv().tolist())
# V(s)=P+s*E ; columns 0,1 unstable, 2,3 stable
E=sp.Matrix([[0,0,0,0],[0,0,0,0],[1,0,0,0],[0,0,0,0]])*0
s=sp.symbols('s')
import random
random.seed(3)
Z0=sp.Matrix([[1,0],[sp.Rational(3,10),sp.Rational(1,2)],[0,1],[sp.Rational(1,5),sp.Rational(1,10)]])  # arbitrary fixed plane (the crate's)
F=sp.Matrix([[1,0],[0,0],[0,1],[0,0]])  # unit columns e0,e2
Y0=sp.Matrix([[1,0],[0,1],[0,0],[0,0]])
def tryE(E):
    V=P+s*E
    dV=sp.simplify(V.det())
    Vi=V.adjugate()  # V^-1 = adj/det
    # sign of det((V^-1 Z)_{rows 2,3}) = sign(det(adj Z rows)) * sign(det V)^2 (2 rows) -> det of 2x2 scales by 1/det^2 >0
    def C(Zm,rows): return sp.simplify((Vi*Zm)[rows,:].det())
    return dV, C(Z0,[2,3]), C(F,[2,3]), C(Y0,[0,1])
best=None
for e in itertools.product([-2,-1,0,1,2],repeat=4):
    E=sp.zeros(4,4)
    E[0,3],E[1,3],E[2,0],E[3,0]=e  # sparse mixing
    if all(x==0 for x in e): continue
    dV,cz,cf,cy=tryE(E)
    # sample s in k/8, k in -8..8
    vals=[(k, dV.subs(s,sp.Rational(k,8)), cz.subs(s,sp.Rational(k,8)), cf.subs(s,sp.Rational(k,8)), cy.subs(s,sp.Rational(k,8))) for k in range(-8,9)]
    sd=lambda i:[sp.sign(v[i]) for v in vals]
    if len(set(sd(1)))==1 and len(set(sd(3)))==1 and len(set(sd(4)))==1 and 0 not in sd(1)+sd(3)+sd(4) and len(set(sd(2)))>1 and 0 not in sd(2):
        print(e, sd(1)[0], sd(2), sd(3)[0], sd(4)[0]); best=(E,vals); break
print(best[0] if best else None)
