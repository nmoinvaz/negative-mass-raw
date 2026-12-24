import sys; sys.path.insert(0,'/home/sprite/out290/dev')
from core import *
for n in (2,3):
  f=Je(n)
  for W in (-0.2,-0.4,-0.8):
    a=f(complex(W,1e-3)); b=f(complex(W,-1e-3)); c=f(complex(W,0))
    print(n,W,'above',a,'cont-below',b,'mirror',np.conj(a), 'disc',abs(b-np.conj(a)),flush=True)
  # ray independence
  W=-0.5+0.05j
  print([f2 for f2 in [J_el(n,W,'even',th,24/((W*np.exp(1j*th)).real)) for th in (-1.9,-2.1,-2.3)]])
  print('lm',[J_el(n,W,'even',-2.1,24/((W*np.exp(-2.1j)).real),lm) for lm in (2.0,3.0,5.0)])
