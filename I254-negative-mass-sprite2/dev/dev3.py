import sys,math,time; sys.path.insert(0,'/home/sprite/w254/notes/wormhole_evolution')
import numpy as np, static_member as sm, throat_locus as tl, dn
SQ2=math.sqrt(2)
def cres(m,h,A,X=10.0):
    N=int(round(X/h)); d=sm.member_rays(m,N,h,A=A)
    out=[]
    for U in (d.Sp,d.Sm):
        r,f,ph=U
        rss=(r[2:]-2*r[1:-1]+r[:-2])/h**2; fs=(f[2:]-f[:-2])/(2*h); rs=(r[2:]-r[:-2])/(2*h); ps=(ph[2:]-ph[:-2])/(2*h)
        out.append(np.abs(rss+fs*rs-(r[1:-1]/m.n)*ps**2).max())
    return out
for case in ((2,'g',0.5,None,1.0),(3,'s',0.15,1.1,1.0)):
    m=sm.make_member(case)
    for A in (0.0,0.01):
        print(case[:3],A,[cres(m,h,A) for h in (0.02,0.01,0.005)])
