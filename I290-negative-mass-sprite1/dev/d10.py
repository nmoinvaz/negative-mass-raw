import sys; sys.path.insert(0,'/home/sprite/out290/dev')
from core import *
P=dict(PP); V=Vfun(P); print(V(2.0), V(1.0+0j), P)
W=0.4
f=lambda l,y:[y[1],(W*W+V(l))*y[0]]
print(f(2.0,[1.0,0.0]))
import inspect; print(inspect.getsource(E.path))
