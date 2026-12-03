import pickle, sympy as sp, time, numpy as np
d=pickle.load(open('red0.pkl','rb')); cons=d['cons']; sH0p,sH1p,sKp=d['sol']; kg=d['kg']
r,s,w,Q,LL,LAM,MU=sp.symbols('r s omega Q LL Lambda mu')
sy=sp.Symbol
A,B,f,fp=sy('A_0'),sy('B_0'),sy('f_0'),sy('f_1')
H0,H1,K,p,q=[sy(n+'_0') for n in ('H0','H1','K','p','q')]
P,Qq=sp.symbols('P Qq')
jets=[H0,H1,K,p,P,q,Qq]
C=cons['rr']
print('constraint coefficients:')
for j in jets:
    c=sp.factor(sp.cancel(C.coeff(j)))
    print('  ',j,':',str(c)[:420])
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
# test dC = lam * C on random points: dC/C ratio independent of y?
rng=np.random.default_rng(3)
base={r:1.3,A:1.2,B:1.5,f:0.3,fp:-0.2,s:0.7+0.1j,w:0.43,Q:-8*np.pi,LL:6.0,LAM:10240.,MU:10240.**2/4.8}
fC=sp.lambdify([r,A,B,f,fp,s,w,Q,LL,LAM,MU]+jets,C,'numpy')
fdC=sp.lambdify([r,A,B,f,fp,s,w,Q,LL,LAM,MU]+jets,dC,'numpy')
a=[base[k] for k in (r,A,B,f,fp,s,w,Q,LL,LAM,MU)]
for i in range(4):
    y=list(rng.normal(size=7)+1j*rng.normal(size=7))
    print('dC/C =',fdC(*a,*y)/fC(*a,*y))
