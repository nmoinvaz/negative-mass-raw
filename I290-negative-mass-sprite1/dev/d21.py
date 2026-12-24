import sys,time; sys.path.insert(0,'/home/sprite/out290/dev'); sys.path.insert(0,'/home/sprite/w290/notes/wormhole_evolution')
import numpy as np, mpmath as mp, second_sheet as S
from ref4 import Ref4
R=Ref4(25)
for W,th,lm in [(-0.5+0.03j,-2.3,2),(-0.2-0.26j,-2.7,5),(-0.6-0.1j,-2.3,2)]:
    t=time.time(); a=R.J(W,th,lm); 
    ph=S.phi_of(W); th2=-2.3 if lm==2 else -2.7
    b=S.J_ellis(W,2,'even',th2,24/((W*np.exp(1j*th2)).real),float(lm),1e-12)
    print(W,mp.nstr(a,15),b,abs(complex(a)-b)/abs(b),time.time()-t,flush=True)
