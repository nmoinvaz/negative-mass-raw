import sys,time
sys.argv=[sys.argv[0]]
sys.path.insert(0,'/home/nathan/Source/negative-mass-i375/notes/warp')
import conical_series_radius as m
import mpmath as mp
from fractions import Fraction
c=m.poch_series(Fraction(1,2),Fraction(2,3),60)
a=m.pair_series(Fraction(1,2),Fraction(85,100),-3,4,60)
b=m.poch_series(Fraction(3,2),Fraction(-1,1),60)
c2=[x+y/3 for x,y in zip(a,b)]
for dps in (300,150,100,60):
    t=time.time()
    P=m.pade_poles(c2,28,dps=dps)
    print(dps,time.time()-t,[ (round(abs(p),4)) for p in P[:4]],flush=True)
