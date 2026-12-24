import sys,time; sys.path.insert(0,'/home/sprite/out290/dev')
from core import *
import ref, mpmath as mp
P=dict(PP); P['g']=-0.3435
f=Jp(P)
W=-0.4-0.05j
print('scan',f(W))
for dps in (25,40):
    R=ref.Ref(3.0,1.0,-0.3435,0.5,dps)
    for th,lm in ((-2.3,2),(-2.0,3)):
        t=time.time(); j=R.J(W,th,lm=lm); print(dps,th,lm,mp.nstr(j,20),time.time()-t,flush=True)
