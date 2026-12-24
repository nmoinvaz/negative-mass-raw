import sys; sys.path.insert(0,'/home/sprite/out290/dev')
from core import *
W=-0.4+0j; th=-1.9; lm=2.0; m=(W*np.exp(1j*th)).real; sfar=24/m
d=np.exp(1j*th); lfar=lm+d*sfar
print(m,sfar,lfar)
for P in (dict(c=0.0,a=1.0,g=0.0,b=0.5), dict(PP)):
    V=Vfun(P); f=lambda l,y:[y[1],(W*W+V(l))*y[0]]
    S,Sp=start_pl(W,lfar,vser(P)); print('start',S,Sp)
    back=E.path(f,[S,Sp],lm,d,-sfar,1e-12)
    print(back, back[1]/back[0])
