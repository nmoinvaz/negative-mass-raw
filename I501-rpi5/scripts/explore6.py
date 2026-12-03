import pickle, sympy as sp, time, random
E=pickle.load(open('sep1.pkl','rb'))
t0=time.time()
r,s,w,Q,LL,LAM,MU=sp.symbols('r s omega Q LL Lambda mu')
sy=sp.Symbol
A,B,f,fp=sy('A_0'),sy('B_0'),sy('f_0'),sy('f_1')
H0,H1,K,p,q=[sy(n+'_0') for n in ('H0','H1','K','p','q')]
H0p,H1p,Kp,pp,qp=[sy(n+'_1') for n in ('H0','H1','K','p','q')]
H0pp,H1pp,Kpp,ppp,qpp=[sy(n+'_2') for n in ('H0','H1','K','p','q')]
H2,H2p=sy('H2_0'),sy('H2_1')
P,Qq=sp.symbols('P Qq')   # p', q'
def pre(v): return sp.expand(v.subs({sy('H2_2'):H0pp, H2p:H0p, H2:H0}))
Ed={k:pre(v) for k,v in E.items()}
# background derivative rules (for differentiating coefficients): f'' etc. appear only through d/dr of coefficients
V=lambda z: z/2-LAM*z**2/4+MU*z**3/6
dV2=lambda z: 1-LAM*z+MU*z**2
kin=(w**2*f**2/A+fp**2/B)/2
rho=kin+V(f**2); pr=kin-V(f**2)
Ap=A*((B-1)/r+Q*r*B*pr); Bp=B*((1-B)/r+Q*r*B*rho)
fpp=-(2/r+Ap/(2*A)-Bp/(2*B))*fp+B*(dV2(f**2)-w**2/A)*f
def Dr(z):
    # total r-derivative of an expression in (r,A,B,f,fp) and the jets y=(H0,H1,K,P..)
    return z  # placeholder
# first-order solutions
sol_Kp=sp.solve(Ed['tr'].subs({pp:P,qp:Qq}),Kp)[0]
sol_H0p=sp.solve(Ed['rx'].subs(Kp,sol_Kp),H0p)[0]
sol_H1p=sp.solve(Ed['tx'],H1p)[0]
print('first-order solved %.1f'%(time.time()-t0),flush=True)
# derivative operator on expressions in jets (H0,H1,K,p,P,q,Qq)+(r,A,B,f,fp)
jets=[H0,H1,K,p,P,q,Qq]
def ddr(z, kg):
    """d/dr: chain rule through jets (first-order system incl. KG for P',Qq') and background."""
    out=sp.diff(z,r)+sp.diff(z,A)*Ap+sp.diff(z,B)*Bp+sp.diff(z,f)*fp+sp.diff(z,fp)*fpp
    out+=sp.diff(z,H0)*sol_H0p_full+sp.diff(z,H1)*sol_H1p_full+sp.diff(z,K)*sol_Kp_full
    out+=sp.diff(z,p)*P+sp.diff(z,q)*Qq+sp.diff(z,P)*kg['P']+sp.diff(z,Qq)*kg['Q']
    return out
# full first order rhs (in jets)
sol_Kp_full=sol_Kp
sol_H0p_full=sol_H0p
sol_H1p_full=sol_H1p
# KG: solve for p'' and q'' with H0', H1', K' substituted
kgp=Ed['KGp'].subs({H0pp:0,H1pp:0})  # no 2nd derivatives of metric present
sub1={H0p:sol_H0p_full,H1p:sol_H1p_full,Kp:sol_Kp_full,pp:P,qp:Qq}
kgP=sp.solve(Ed['KGp'].subs(sub1).subs(ppp,sy('PP')),sy('PP'))[0]
kgQ=sp.solve(Ed['KGq'].subs(sub1).subs(qpp,sy('QQ')),sy('QQ'))[0]
print('KG solved %.1f'%(time.time()-t0),flush=True)
kg={'P':kgP,'Q':kgQ}
# second derivative substitutions
H0pp_e=ddr(sol_H0p_full,kg); H1pp_e=ddr(sol_H1p_full,kg); Kpp_e=ddr(sol_Kp_full,kg)
print('second derivs %.1f'%(time.time()-t0),flush=True)
sub2={H0pp:H0pp_e,H1pp:H1pp_e,Kpp:Kpp_e}
cons={}
for k in ('rr','tt','trace'):
    z=Ed[k].subs(sub2).subs(sub1)
    z=sp.expand(z)
    cons[k]=z
    print(k,'substituted: terms',len(z.args),' %.1f'%(time.time()-t0),flush=True)
pickle.dump({'cons':cons,'sol':(sol_H0p_full,sol_H1p_full,sol_Kp_full),'kg':kg},open('red0.pkl','wb'))
# rank test at random numeric values
random.seed(1)
vals={r:1.3,A:1.2,B:1.5,f:0.3,fp:-0.2,s:0.7+0.1j,w:0.43,Q:-8*sp.pi.evalf(),LL:6.0,LAM:10240.,MU:10240.**2/4.8}
import numpy as np
rows=[]
for k in ('rr','tt','trace'):
    z=cons[k]
    row=[complex(sp.N(z.coeff(j).subs(vals))) for j in jets]
    rows.append(row)
M=np.array(rows)
print('constraint rows (rr,tt,trace) singular values:',np.linalg.svd(M,compute_uv=False))
