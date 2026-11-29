import sys,time,pickle
sys.argv=[sys.argv[0]]
sys.path.insert(0,'/home/nathan/Source/negative-mass-i375/notes/warp')
import conical_series_radius as m
import mpmath as mp
from fractions import Fraction
SP='/tmp/claude-1000/-home-nathan-Source-negative-mass-i375/a3173413-0d65-48f1-a69c-3ae631b1d937/scratchpad/'
import glob;print(glob.glob(SP+'*.pkl'))
a=m.pair_series(Fraction(1,2),Fraction(85,100),-3,4,60)
b=m.poch_series(Fraction(3,2),Fraction(-1,1),60)
c2=[x+y/3 for x,y in zip(a,b)]
n=28
def poles(c,n,dps,extra,ep):
    with mp.workdps(dps):
        cc=[mp.mpf(x.numerator)/x.denominator for x in c]
        A=mp.matrix(n,n);bb=mp.matrix(n,1)
        for i in range(n):
            mm=n+1+i
            for j in range(1,n+1): A[i,j-1]=cc[mm-j] if 0<=mm-j<len(cc) else 0
            bb[i]=-cc[mm]
        t=time.time();q=mp.lu_solve(A,bb);t1=time.time()-t
        co=[mp.mpf(1)]+[q[i] for i in range(n)]
        with mp.workdps(dps+extra):
            t=time.time();r=mp.polyroots(co[::-1],maxsteps=3000,extraprec=ep);t2=time.time()-t
        return t1,t2,sorted([complex(z) for z in r],key=abs)
for dps,extra,ep in ((300,200,600),(100,50,100),(100,20,60),(60,20,60)):
    t1,t2,r=poles(c2,n,dps,extra,ep)
    print(dps,extra,ep,round(t1,2),round(t2,2),[round(abs(p),5) for p in r[:4]],flush=True)
