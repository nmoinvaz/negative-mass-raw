import sys; sys.path.insert(0,'/home/sprite/out290/dev')
from core import *
for c0 in (-0.6,-0.4,-0.2,0.0,0.2,0.5,1.0,2.0,4.0):
    f=Jp(c0)
    for g in (-0.3-0.03j,-0.6-0.05j,-0.3+0.02j):
        try:
            r,it=E.secant(f,g,g*1.01+0.005j,maxit=60)
            print(c0,g,'->',r,it,abs(f(r)),ray(r),flush=True)
        except Exception as e: print(c0,g,'err',str(e)[:80])
