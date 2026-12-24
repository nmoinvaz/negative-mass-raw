import sys; sys.path.insert(0,'/home/sprite/out290/dev')
from core import *
def lg(W,th,P,lm=2.0,T=24):
    m=(W*np.exp(1j*th)).real; sfar=T/m; d=np.exp(1j*th); lfar=lm+d*sfar
    V=Vfun(P); f=lambda l,y:[y[1],(W*W+V(l))*y[0]]
    S,Sp=start_pl(W,lfar,vser(P))
    back=E.path(f,[S,Sp],lm,d,-sfar,1e-12)
    return back[1]/back[0]
P=dict(PP)
for W,th in [(0.4,0.0),(0.4,-0.5),(0.4+0.3j,-0.3),(-0.4+0.3j,-1.9),(-0.4+0.3j,-2.2),(-0.4+0.01j,-1.9),(-0.4+0.0j,-1.9),(-0.4-0.3j,-2.3),(-0.4,-2.3),(-0.4,-1.6),(-0.4,-2.4)]:
    print(W,th,lg(W,th,P),'free',-W)
