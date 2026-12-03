import pickle, sympy as sp
E=pickle.load(open('sep1.pkl','rb'))
r=sp.Symbol('r')
sy=lambda n: sp.Symbol(n)
H0,H1,K,p,q=[sy(n+'_0') for n in ('H0','H1','K','p','q')]
H0p,H1p,Kp,pp,qp=[sy(n+'_1') for n in ('H0','H1','K','p','q')]
H2=sy('H2_0'); H2p=sy('H2_1')
for k in ('tx','tr','rx'):
    v=sp.expand(E[k].subs({H2:H0,H2p:H0p}))
    print('===',k)
    for j in [H0,H0p,H1,H1p,K,Kp,p,pp,q,qp]:
        c=sp.factor(sp.cancel(v.coeff(j)))
        if c!=0: print('  ',j,':',c)
