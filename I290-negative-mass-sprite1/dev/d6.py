import sys; sys.path.insert(0,'/home/sprite/out290/dev')
from core import *
P=dict(PP); 
f=Jp(P)
for W in (-0.2,-0.4,-0.8):
    a=f(complex(W,1e-3)); b=f(complex(W,-1e-3))
    print(W,a,b,'disc',abs(b-np.conj(a)),flush=True)
W=-0.5+0.05j
print([J_pl(W,'even',th,24/((W*np.exp(1j*th)).real),P) for th in (-1.9,-2.1,-2.3)])
