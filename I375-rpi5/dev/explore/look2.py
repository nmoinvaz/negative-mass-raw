import pickle, numpy as np, mpmath as mp
from fractions import Fraction
mp.mp.dps=60
def hank(c):
    K=len(c)-1
    D={k: c[k]**2-c[k-1]*c[k+1] for k in range(1,K)}
    return {k: float(D[k]/D[k-1]) for k in range(2,K)}
for name in ('fam_1_2','fam_1_1','fam_2_1'):
    c=pickle.load(open(name+'.pkl','rb'))[:61]
    h=hank(c)
    ks=sorted(h)
    print(name,'hankel ratio sqrt', [round(h[k]**0.5,4) for k in ks[-14:]])
    # pade poles
    n=28
    cc=[mp.mpf(x.numerator)/x.denominator for x in c]
    # Pade [n/n]: denominator q: sum_{j=0}^n q_j c_{m-j}=0 for m=n+1..2n
    A=mp.matrix(n,n); b=mp.matrix(n,1)
    for i in range(n):
        m=n+1+i
        for j in range(1,n+1):
            A[i,j-1]=cc[m-j] if m-j>=0 else 0
        b[i]=-cc[m]
    q=mp.lu_solve(A,b)
    coeffs=[1]+[q[i] for i in range(n)]
    roots=mp.polyroots(coeffs[::-1],maxsteps=500,extraprec=200)
    # poles of the Pade: zeros of denominator sum q_j x^j -> roots in x
    rs=sorted(roots,key=lambda z:abs(z))
    print('  nearest pade poles |x|, arg', [(float(abs(z)),round(float(mp.arg(z)),3)) for z in rs[:6]])
e=pickle.load(open('even.pkl','rb'))
z=[e[2*k] for k in range(0,31)]
h=hank(z); ks=sorted(h); print('even hankel sqrt',[round(h[k]**0.5,4) for k in ks[-14:]])
