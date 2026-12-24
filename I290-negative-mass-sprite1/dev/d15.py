import sys,time; sys.path.insert(0,'/home/sprite/out290/dev')
from core import *
import ref, mpmath as mp
P=dict(PP); P['g']=-0.3435
f=Jp(P)
r,it=E.secant(f,-0.27-0.09j,-0.27-0.09j+0.003,maxit=50); print('scan',r,it,abs(f(r)))
for dps in (30,45):
    R=ref.Ref(3.0,1.0,-0.3435,0.5,dps)
    t=time.time()
    z=mp.findroot(lambda w:R.J(w,-2.3),(mp.mpc(-0.27,-0.09),mp.mpc(-0.268,-0.091)),solver='secant',tol=mp.mpf(10)**(-dps+8),maxsteps=40)
    print(dps,mp.nstr(z,28),time.time()-t,flush=True)
    z2=mp.findroot(lambda w:R.J(w,-2.0,lm=3),(mp.mpc(-0.27,-0.09),mp.mpc(-0.268,-0.091)),solver='secant',tol=mp.mpf(10)**(-dps+8),maxsteps=40)
    print(dps,'alt',mp.nstr(z2,28),flush=True)
