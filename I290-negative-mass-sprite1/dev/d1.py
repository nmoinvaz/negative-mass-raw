import sys; sys.path.insert(0,'/home/sprite/out290/dev')
from core import *
import time
for W,th in [(-0.4+0.01j,-1.9),(-0.4+0.01j,-2.1),(-0.4+0.01j,-2.3),(-0.4-0.05j,-2.1),(-0.4-0.05j,-2.3)]:
    for T in (20,28):
        m=(W*np.exp(1j*th)).real
        t=time.time(); print(W,th,T,J_pl(W,'even',th,T/m),time.time()-t)
