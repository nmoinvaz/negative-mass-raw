import sys; sys.path.insert(0,'/home/sprite/out290/dev')
from core import *
def uout(W,th,P,lm=2.0,T=24):
    m=(W*np.exp(1j*th)).real; sfar=T/m
    V=Vfun(P); f=lambda l,y:[y[1],(W*W+V(l))*y[0]]
    d=np.exp(1j*th); lfar=lm+d*sfar
    S,Sp=start_pl(W,lfar,vser(P))
    back=E.path(f,[S,Sp],lm,d,-sfar,1e-12)
    return back[1]/back[0]
for P in (dict(PP), dict(c=3.0,a=1.0,g=-1.0,b=0.5), dict(c=1.0,a=1.0,g=0,b=.5), dict(c=-3.0,a=1.0,g=0,b=.5)):
    W=-0.4+0j
    a=uout(W,-1.9,P); b=uout(W,+1.9,P)
    print(P, 'logder above',a,'below',b)
