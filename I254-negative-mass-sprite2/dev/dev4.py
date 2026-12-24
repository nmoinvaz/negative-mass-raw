import sys,math,time; sys.path.insert(0,'/home/sprite/w254/notes/wormhole_evolution')
import numpy as np, static_member as sm, throat_locus as tl, dn
m=sm.make_member((2,'g',0.5,None,1.0))
h=0.01;N=1000
a=sm.member_rays(m,N,h,A=0.0); b=sm.member_rays(m,N,h,A=0.01)
print(np.abs(a.Sp-b.Sp).max(axis=1), np.abs(a.Sm-b.Sm).max(axis=1))
# residual of the *difference* = linearized: check full constraint on b minus on a at the pulse
def C(d):
    r,f,ph=d.Sp
    return (r[2:]-2*r[1:-1]+r[:-2])/h**2+((f[2:]-f[:-2])/(2*h))*((r[2:]-r[:-2])/(2*h))-(r[1:-1]/2)*((ph[2:]-ph[:-2])/(2*h))**2
print(np.abs(C(b)-C(a)).max())
