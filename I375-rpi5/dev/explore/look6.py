import pickle, mpmath as mp, sys
from fractions import Fraction
mp.mp.dps=400
def pade_poles(c,n):
    cc=[mp.mpf(x.numerator)/x.denominator for x in c]
    A=mp.matrix(n,n); b=mp.matrix(n,1)
    for i in range(n):
        m=n+1+i
        for j in range(1,n+1): A[i,j-1]=cc[m-j] if m-j>=0 else 0
        b[i]=-cc[m]
    q=mp.lu_solve(A,b)
    co=[1]+[q[i] for i in range(n)]
    rts=mp.polyroots(co[::-1],maxsteps=2000,extraprec=800)
    return sorted(rts,key=lambda z:abs(z))
def show(name,c,ns):
    for n in ns:
        r=pade_poles(c,n)
        print(name,'n',n,[(round(float(abs(z)),4),round(float(mp.arg(z)),3)) for z in r[:5]],flush=True)
e=pickle.load(open('even60.pkl','rb')); z=[e[2*k] for k in range(61)]
show('even z',z,(20,24,28,30))
for nm in ('fam_1_2','fam_1_1'):
    c=pickle.load(open(nm+'.pkl','rb'))[:61]; show(nm,c,(24,28,30))
