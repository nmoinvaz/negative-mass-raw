import sys; sys.path.insert(0,'/home/sprite/out290/dev')
from core import *
for g in (-0.40,-0.35,-0.30,-0.25,-0.20,-0.10,0.0):
    P=dict(PP); P['g']=g; f=Jp(P)
    out=[]
    for st in (-0.2-0.02j,-0.4-0.05j,-0.7-0.05j):
        try:
            r,it=E.secant(f,st,st*1.01+0.003j,maxit=50)
            out.append((np.round(r,6),abs(f(r))<1e-10))
        except Exception as e: out.append(str(e)[:40])
    print(g,out,flush=True)
