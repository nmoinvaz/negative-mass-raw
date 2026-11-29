import sys, time
from fractions import Fraction
sys.argv=[sys.argv[0]]
sys.path.insert(0,'/home/nathan/Source/negative-mass-i375/notes/warp')
import sympy as sp
import det_classify as dc
F0,F1,F2,eta = dc.F0_, dc.F1_, dc.F2_, dc.ETA
P = sp.Poly(sp.expand(dc.conical_N()), F0,F1,F2,eta)
TERMS = sorted((a,b,c,m,int(co)) for (a,b,c,m),co in zip(P.monoms(),P.coeffs()))
print(len(TERMS),'monomials', max(t[0] for t in TERMS), max(t[1] for t in TERMS), max(t[2] for t in TERMS))

def mul(x,y,M):
    r=[Fraction(0)]*(M+1)
    for i,xi in enumerate(x):
        if xi==0: continue
        if i>M: break
        for j,yj in enumerate(y):
            if i+j>M: break
            if yj: r[i+j]+=xi*yj
    return r

def nser(coef, M, terms=TERMS):
    # series of F,F',F'' to order M from coef (list of Fractions, missing = 0)
    n=len(coef)
    f=[coef[i] if i<n else Fraction(0) for i in range(M+1)]
    d1=[(i+1)*coef[i+1] if i+1<n else Fraction(0) for i in range(M+1)]
    d2=[(i+2)*(i+1)*coef[i+2] if i+2<n else Fraction(0) for i in range(M+1)]
    cache={}
    def pw(name,s,k):
        if (name,k) not in cache:
            if k==0: cache[(name,k)]=[Fraction(1)]+[Fraction(0)]*M
            else: cache[(name,k)]=mul(pw(name,s,k-1),s,M)
        return cache[(name,k)]
    tot=[Fraction(0)]*(M+1)
    for a,b,c,m,co in terms:
        if m>M: continue
        t=mul(mul(pw('f',f,a),pw('d1',d1,b),M-m),pw('d2',d2,c),M-m)
        for i in range(M+1-m): tot[i+m]+=co*t[i]
    return tot

def solve_family(f0,g,K,verbose=False):
    coef=[Fraction(f0),Fraction(g)]+[Fraction(0)]*(K)
    t0=time.time()
    for m in range(2,K+1):
        o=m-1
        vals=[]
        for v in (0,1):
            coef[m]=Fraction(v); vals.append(nser(coef,o)[o])
        coef[m]=-vals[0]/(vals[1]-vals[0])
        if verbose and m%10==0: print(m, time.time()-t0, flush=True)
    return coef
if __name__=='__main__':
    t=time.time(); c=solve_family(1,1,12,True); print(c[:6], time.time()-t)
    t=time.time(); c=solve_family(1,1,30,True); print(time.time()-t)
