# scratch: E0 of SH02 Table I for variants of the pulse definition (not a record)
import numpy as np
from scipy.integrate import solve_ivp
SQ2=np.sqrt(2.0)
rows=[(-1e-4,3.0,4.39e-5),(-1e-3,3.0,4.38e-4),(-1e-2,3.0,4.32e-3),(-1e-1,3.0,3.70e-2),(-1e-1,6.0,2.60e-2),(-1e-1,9.0,2.12e-2)]
def E20(ca,cb,cc,var):
    def wp(x):
        s=x/SQ2 if var in ("l","lc") else x
        return 1/np.sqrt(2+x*x)+ca*np.exp(-cb*(s-cc)**2)
    # y = r, rp, rm ; r'' = wp^2/r ; rm' = -(rp rm + 1/2)/r (f=0, n=2)
    def rhs(x,y):
        r,rp,rm=y
        return [rp,wp(x)**2/r,-(rp*rm+0.5)/r]
    s=solve_ivp(rhs,[0,20],[1.0,0.0,0.0],rtol=1e-12,atol=1e-14,method="DOP853")
    r,rp,rm=s.y[:,-1]
    return 0.5*r+r*rp*rm
for var,cc in (("l",3.0),("x",3.0),("l",3*SQ2),("x",3/SQ2)):
    print(var,cc)
    for ca,cb,E0p in rows:
        e0=E20(ca,cb,cc,var)-E20(0.0,cb,cc,var)
        print(f"   ca={ca:g} cb={cb:g}  E0={e0:.4e}  SH02={E0p:.3e}  ratio={e0/E0p:.4f}")
