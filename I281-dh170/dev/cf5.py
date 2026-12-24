import sympy as sp
def run(nn):
    u,v,A,s,m=sp.symbols("u v A s m",positive=True)
    n=sp.Integer(nn); S=u+v
    r=S**(1/n); phi=A*sp.asin((u-v)/S)
    f=((n-1)/n-A**2)*sp.log(S/2)+A**2*sp.log(u*v)
    d=sp.diff
    # worldline u = m s, v = s ; tangent (m,1); dtau/ds = sqrt(2 m) e^{-f/2}
    dtau=sp.sqrt(2*m)*sp.exp(-f/2)
    Hn=(m*d(r,u)+d(r,v))/r
    H=sp.simplify((Hn/dtau).subs({u:m*s,v:s}))
    rho=-sp.exp(f)*(m**2*d(phi,u)**2+d(phi,v)**2)/(2*m)
    rho=sp.simplify(rho.subs({u:m*s,v:s}))
    c=sp.simplify(-rho/H**2)
    nu=(m-1)/(m+1)
    c_claim=n**2*A**2/2*(1-nu**2)
    # k: 1/H ~ (tau_s - tau)/k ; d(1/H)/dtau = -1/k
    dtau_s=sp.simplify(dtau.subs({u:m*s,v:s}))
    k=sp.simplify(-1/(sp.diff(1/H,s)/dtau_s))
    k_claim=2/(n*A**2-n-1)
    print(nn,"c-claim residual",sp.simplify(c-c_claim),"| k-claim residual",sp.simplify(k-k_claim))
for nn in (2,3,4): run(nn)
