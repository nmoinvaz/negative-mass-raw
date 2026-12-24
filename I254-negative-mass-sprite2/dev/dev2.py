import sys,math,time; sys.path.insert(0,'/home/sprite/w254/notes/wormhole_evolution')
import numpy as np, static_member as sm, throat_locus as tl, dn
SQ2=math.sqrt(2)
case=(2,'g',0.5,None,1.0)
m=sm.make_member(case)
# constraint residual of data with pulse
h=0.01; N=1000
d=sm.member_rays(m,N,h,A=0.01)
U=d.Sp; r,f,ph=U
rss=(r[2:]-2*r[1:-1]+r[:-2])/h**2; fs=(f[2:]-f[:-2])/(2*h); rs=(r[2:]-r[:-2])/(2*h); ps=(ph[2:]-ph[:-2])/(2*h)
C=rss+fs*rs-(r[1:-1]/2)*ps**2
print('constraint resid (+ ray, A=.01)',np.abs(C).max())
U=d.Sm; r,f,ph=U
rss=(r[2:]-2*r[1:-1]+r[:-2])/h**2; fs=(f[2:]-f[:-2])/(2*h); rs=(r[2:]-r[:-2])/(2*h); ps=(ph[2:]-ph[:-2])/(2*h)
print('constraint resid (- ray)',np.abs(rss+fs*rs-(r[1:-1]/2)*ps**2).max())
