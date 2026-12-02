import pickle, sympy as sp, numpy as np
from scipy.interpolate import CubicHermiteSpline
d=pickle.load(open('red0.pkl','rb')); cons=d['cons']; sH0p,sH1p,sKp=d['sol']; kg=d['kg']
r,s,w,Q,LL,LAM,MU=sp.symbols('r s omega Q LL Lambda mu')
sy=sp.Symbol
A,B,f,fp=sy('A_0'),sy('B_0'),sy('f_0'),sy('f_1')
H0,H1,K,p,q=[sy(n+'_0') for n in ('H0','H1','K','p','q')]
P,Qq=sp.symbols('P Qq')
jets=[H0,H1,K,p,P,q,Qq]
C=cons['rr']
V=lambda z: z/2-LAM*z**2/4+MU*z**3/6
dV2=lambda z: 1-LAM*z+MU*z**2
kin=(w**2*f**2/A+fp**2/B)/2
rho=kin+V(f**2); pr=kin-V(f**2)
Ap=A*((B-1)/r+Q*r*B*pr); Bp=B*((1-B)/r+Q*r*B*rho)
fpp=-(2/r+Ap/(2*A)-Bp/(2*B))*fp+B*(dV2(f**2)-w**2/A)*f
def ddr(z):
    out=sp.diff(z,r)+sp.diff(z,A)*Ap+sp.diff(z,B)*Bp+sp.diff(z,f)*fp+sp.diff(z,fp)*fpp
    out+=sp.diff(z,H0)*sH0p+sp.diff(z,H1)*sH1p+sp.diff(z,K)*sKp+sp.diff(z,p)*P+sp.diff(z,q)*Qq+sp.diff(z,P)*kg['P']+sp.diff(z,Qq)*kg['Q']
    return out
dC=ddr(C)
y0=[sy('y%d'%i) for i in range(7)]
# lambda = dC/C : since independent of y, evaluate dC with y=e_H0 / C
lam=sp.cancel(dC.coeff(H0)/C.coeff(H0))
fl=sp.lambdify([r,A,B,f,fp,s,w,Q,LL,LAM,MU],lam,'numpy')
dd=np.load('/home/nathan/Source/negative-mass-raw/I6-mac/stars/snap/star_a1.3000.npz')
sp_=CubicHermiteSpline(dd['x'],dd['y'].T,dd['yp'].T)
om=float(dd['p'][0])
for rr in (1e-3,1e-2,0.1,0.5,1,3,10,20,28,35):
    psi,u,m,nu=sp_(rr)
    Av=np.exp(nu); Bv=1/(1-2*m/rr); fv=np.exp(psi); fpv=u*fv
    for sv in (0.0191j,):
        l=fl(rr,Av,Bv,fv,fpv,sv,om,-8*np.pi,6.0,10240.,10240.**2/4.8)
        print(f'r={rr:8.3g}  lambda={l:.6g}   lambda*r={l*rr:.6g}')
