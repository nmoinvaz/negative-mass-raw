import sys, os, math, time
sys.dont_write_bytecode=True
sys.path.insert(0, os.path.expanduser('~/w279/notes/black_universe'))
a=sys.argv; sys.argv=a[:1]
import numpy as np
import horizon_sector as hs, linear as lin
sys.argv=a
kc=hs.KChart(-1.0, pi_max=1e12)
ch=lin.Chart(-1.0, rho_c=1.0, sig_star=16.0, p_max=14.2, q_int=0.05)
b=ch.b
print("b",b,"kappa",kc.kappa, math.sqrt(2)*kc.kappa)
# compare backgrounds at several (p,sigma)
for p,s in [(0.3,0.4),(1.0,5.0),(2.0,12.0),(5.0,15.0),(8.0,15.9),(3.0,16.0),(3.0,16.01)]:
    rho,d,rp,rs,emf,fp,fs=lin.bg(p,s,ch.par,ch.tab,0.0)
    V=math.exp(b*p); Q=math.sinh(b*(16-s))/math.sinh(b*16); U=-Q
    Qd=-b*math.cosh(b*(16-s))/math.sinh(b*16)
    x,dd,r,rV,rU,pV,pU,V0,V1,V2,E,FV,FU,rhoV,rhoU=hs.jetsK(V,U,kc.par,kc.tab,0.0)
    emf_k=-b*Qd*V*E   # e^{-f} = -b Q' e^{bp} e^{-F}
    fp_k=FV*b*V-b
    fs_k=-Qd*FU+b*math.tanh(b*(16-s))
    print(p,s,"rho",rho,x,"emf",emf,emf_k,"fp",fp,fp_k,"fs",fs,fs_k)
