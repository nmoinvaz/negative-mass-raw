import sympy as sp, mpmath as mp, time, sys
x,u,W=sp.symbols('x u W')
def ellis_ode(n):
    s2=1-x**(2*(n-1))
    A=x**4*s2; B=(n+2)*x**3*s2+(n-1)*x**(2*n+1); C=n*x**2*s2+(n-1)*x**(2*n)-W**2
    return A,B,C
def hode(A,B,C,gam,sub_pref):
    # Y = x^-gam exp(-W/x) h ; Y' = E(h' + a h), Y''=E(h''+2a h'+(a^2+a')h), a = W/x^2 - gam/x
    a=W/x**2-gam/x
    P2=A; P1=2*a*A+B; P0=(a**2+sp.diff(a,x))*A+a*B+C
    return [sp.together(P) for P in (P0,P1,P2)]
def to_u(P):
    # multiply by common denominator power of x, substitute x=1-u, get polynomial in u (d/dx=-d/du sign handled by caller)
    return P
def build(n):
    A,B,C=ellis_ode(n)
    P0,P1,P2=hode(A,B,C,sp.Rational(n,2),None)
    # clear denominators: multiply all by x^k
    k=3
    P=[sp.expand(sp.simplify(Pi*x**k)) for Pi in (P0,P1,P2)]
    # d/dx = -d/du : P1 h_x = -P1 h_u
    Pu=[sp.expand(P[0].subs(x,1-u)), sp.expand(-P[1].subs(x,1-u)), sp.expand(P[2].subs(x,1-u))]
    return Pu
if __name__=='__main__':
    n=int(sys.argv[1]); Pu=build(n)
    for i,Pi in enumerate(Pu): print(i,sp.factor(Pi))

def coeffs(Pu):
    # cancel common factor
    g=sp.gcd(sp.gcd(Pu[0],Pu[1]),Pu[2])
    Q=[sp.cancel(P/g) for P in Pu]
    # polynomial table p[i][j] = coefficient poly in W of u^j in Q[i]
    tab={}
    for i,Qi in enumerate(Q):
        pol=sp.Poly(sp.expand(Qi),u)
        for (j,),cf in pol.terms():
            tab[(i,j)]=[mp.mpf(sp.Rational(c).p)/sp.Rational(c).q for c in reversed(sp.Poly(cf,W).all_coeffs())] if cf.has(W) else [mp.mpf(sp.Rational(cf).p)/sp.Rational(cf).q]
    return Q,tab
def F(tab,Wv,s,N,dps=30):
    mp.mp.dps=dps
    Wv=mp.mpmathify(Wv)
    # per (i,j) numeric
    num={}
    for (i,j),cl in tab.items():
        num[(i,j)]=sum(c*Wv**e for e,c in enumerate(cl))
    ds=sorted(set(j-i for (i,j) in num))
    a=[mp.mpc(1)]
    s=mp.mpf(s)
    def Cd(d,m):
        k=m-d
        tot=0
        for i in range(3):
            j=i+d
            if (i,j) in num:
                ff=1
                for q in range(i): ff*= (k+s-q)
                tot+=num[(i,j)]*ff
        return tot
    for m in range(N):
        tot=0
        for d in ds:
            if d==-1: continue
            k=m-d
            if 0<=k<=m: tot+=Cd(d,m)*a[k]
        a.append(-tot/Cd(-1,m))
    tot=0
    for d in ds:
        if d==-1: continue
        k=N-d
        if 0<=k<=N: tot+=Cd(d,N)*a[k]
    return tot,a
if __name__=='__main__':
    Q,tab=coeffs(Pu)
    print(sorted(tab))
    # indicial check
    print('ds',sorted(set(j-i for (i,j) in tab)))
    n_=n
    W0=mp.mpf('1.727703') if n==3 else mp.mpf('1.181970')
    for N in (50,100,200,400):
        t0=time.time(); f,a=F(tab,W0,0,N); print(N,mp.nstr(f,6),mp.nstr(abs(a[-1]),4),time.time()-t0)
    f=lambda W: F(tab,W,0,400)[0]
    r=mp.findroot(f,W0,tol=1e-18,maxsteps=30); print('root even',r)
