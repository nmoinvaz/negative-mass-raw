import sys; sys.path.insert(0,'/home/sprite/out290/dev')
from core import *
r=-0.352593-0.117938j
for g in np.arange(-0.35,-0.29,0.005):
    P=dict(PP); P['g']=float(g); f=Jp(P)
    try:
        r,it=E.secant(f,r,r*1.002+0.001j,maxit=50)
        print(round(g,4),np.round(r,6),flush=True)
    except Exception as e: print(g,str(e)[:60]); break
