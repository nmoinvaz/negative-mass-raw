import pickle, numpy as np, time
from fractions import Fraction
from scipy.integrate import solve_ivp
from eng_dev import TERMS
def coeffs(eta,F,Fp):
    A=[0.0]*4
    for a,b,c,m,co in TERMS: A[c]+=co*F**a*Fp**b*eta**m
    return A
def ser(c,x,d=0):
    s=0.0
    for k in range(len(c)-1,-1,-1):
        pass
    import math
    if d==0: return float(sum(float(ck)*x**k for k,ck in enumerate(c)))
    if d==1: return float(sum(k*float(ck)*x**(k-1) for k,ck in enumerate(c) if k>=1))
    return float(sum(k*(k-1)*float(ck)*x**(k-2) for k,ck in enumerate(c) if k>=2))
def root(eta,F,Fp,guess):
    A=coeffs(eta,F,Fp)
    r=np.roots(A[::-1]); r=r[abs(r.imag)<1e-9*(1+abs(r.real))].real
    x=r[np.argmin(abs(r-guess))]
    for _ in range(3):
        p=A[3]*x**3+A[2]*x**2+A[1]*x+A[0]; dp=3*A[3]*x**2+2*A[2]*x+A[1]
        x-=p/dp
    return x, sorted(r)
c=pickle.load(open('fam_1_1.pkl','rb'))[:61]
for eta in (0.01,0.05,0.2):
    F,Fp,Fpp=ser(c,eta),ser(c,eta,1),ser(c,eta,2)
    x,rs=root(eta,F,Fp,Fpp)
    print(eta,'Fpp series',Fpp,'root',x,'diff',x-Fpp,'roots',rs)
# integrate from 0.01 to 0.25
eta0=0.01
def rhs(t,y):
    Fpp,_=root(t,y[0],y[1],ser(c,t,2))
    return [y[1],Fpp]
for tol in (1e-10,1e-12,1e-13):
    t0=time.time()
    s=solve_ivp(rhs,(eta0,0.25),[ser(c,eta0),ser(c,eta0,1)],method='DOP853',rtol=tol,atol=tol*1e-3,dense_output=True)
    for t in (0.05,0.1,0.25):
        y=s.sol(t); print(tol,t,y[0]-ser(c,t),y[1]-ser(c,t,1), time.time()-t0)
