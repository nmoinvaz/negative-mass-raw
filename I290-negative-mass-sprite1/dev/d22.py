import sys,time; sys.path.insert(0,'/home/sprite/out290/dev')
import mpmath as mp
from ref4 import Ref4
for dps,th,lm in [(25,-2.7,5),(25,-2.9,8)]:
    R=Ref4(dps); t=time.time()
    z=mp.findroot(lambda w:R.J(w,th,lm),(mp.mpc(-0.2001,-0.2620),mp.mpc(-0.2000,-0.2621)),solver='secant',tol=mp.mpf(10)**(-dps+6),maxsteps=40)
    print(dps,th,lm,mp.nstr(z,22),time.time()-t,flush=True)
