import sys,time; sys.path.insert(0,'/home/sprite/out290/dev')
import mpmath as mp
from ref5 import Ref5
z0=mp.mpc(-0.38528205,-0.32113011)
for dps,th,rm in [(20,-2.7,3),(20,-2.9,4)]:
    R=Ref5(dps); t=time.time()
    print('J at z0',mp.nstr(R.J(z0,th,rm),8),flush=True)
    z=mp.findroot(lambda w:R.J(w,th,rm),(z0,z0*(1+1e-5)),solver='secant',tol=mp.mpf(10)**(-dps+6),maxsteps=30)
    print(dps,th,rm,mp.nstr(z,20),time.time()-t,flush=True)
