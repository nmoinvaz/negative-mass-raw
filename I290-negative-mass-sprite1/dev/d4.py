import sys; sys.path.insert(0,'/home/sprite/out290/dev')
from core import *
f=Jp(-0.6)
for W in (-0.1,-0.2,-0.4,-0.8,-1.5):
    for eps in (0.0,1e-3,-1e-3):
        w=complex(W,eps); print(w, f(w))
