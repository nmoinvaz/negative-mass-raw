import sympy as sp, sys
sys.path.insert(0,'/home/sprite/w242/notes/black_universe')
import polar as P, types
P.math=types.SimpleNamespace(sqrt=sp.sqrt)
z,rh,A1,A2,L,lam,mu=sp.symbols('z rh A1 A2 L lam mu')
As=A1*z+A2*z**2/2
rho=rh+z
for ell in (2,1):
    if ell==2:
        e=P.m4_entries(rho,lam,L,As,A1+A2*z); nd=4; t=[1,1,1,1/z]
    else:
        e=P.m3_entries(rho,lam,As,A1+A2*z); nd=3; t=[1,z,1]
    M=sp.Matrix(nd,nd,list(e))
    T=sp.diag(*t)
    Mp=T.inv()*M*T-T.inv()*T.diff(z)
    Mp=Mp.applyfunc(lambda x: sp.nsimplify(x,[sp.sqrt(2)],rational=False) if False else x)
    S=(z*Mp).applyfunc(lambda x: sp.simplify(x))
    C0=S.applyfunc(lambda x: sp.limit(x,z,0))
    C0=C0.subs(lam,(mu*A1)**2).applyfunc(sp.simplify)
    print('ell',ell); sp.pprint(C0)
    print('eigenvalues', {sp.simplify(k):v for k,v in C0.eigenvals().items()})
    for k in C0.eigenvals():
        if sp.simplify(k-mu)==0 or sp.simplify(k-1-mu)==0 or sp.simplify(k+1-mu)==0:
            ns=(C0-k*sp.eye(nd)).nullspace()
            print(' exponent',k,[ [sp.factor(x) for x in v] for v in ns])
