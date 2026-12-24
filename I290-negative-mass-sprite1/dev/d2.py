import sys; sys.path.insert(0,'/home/sprite/out290/dev')
from core import *
def F(c0,c1=3.0,a=1.0,th=-2.1,T=24):
    def f(W):
        m=(W*np.exp(1j*th)).real
        return J_pl(W,'even',th,T/m,c0,c1,a)
    return f
for c0 in (0.0,2.0,6.0,-1.0,-3.0):
    f=F(c0)
    best=[]
    for re in np.arange(-0.8,-0.09,0.05):
        for im in np.arange(-0.3,0.051,0.05):
            W=complex(re,im); best.append((abs(f(W)),W))
    best.sort(key=lambda x:x[0]); print(c0,[(round(a,3),w) for a,w in best[:3]],flush=True)
