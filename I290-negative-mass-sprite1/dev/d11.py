import sys; sys.path.insert(0,'/home/sprite/out290/dev')
from core import *
from scipy.integrate import solve_ivp
P=dict(PP); V=Vfun(P); W=0.4
f=lambda l,y:[y[1],(W*W+V(l))*y[0]]
sol=solve_ivp(lambda l,y:f(l,y),(60,2),[1.0,-0.4],method='DOP853',rtol=1e-12,atol=1e-15)
print(sol.status, sol.t[-1], sol.y[1,-1]/sol.y[0,-1])
S,Sp=start_pl(W,60.0,vser(P)); print(S,Sp)
b=E.path(f,[S,Sp],2.0,1.0,-58.0,1e-12); print(b,b[1]/b[0])
b=E.path(f,[S,Sp],60.0,-1.0,58.0,1e-12); print(b,b[1]/b[0])
