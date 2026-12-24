import sys
sys.path.insert(0,'/home/sprite/w242/notes/black_universe')
import numpy as np, polar as P, polar_complex as C
pr=C.Prob(2,-0.3,'R1'); fam=pr.fam; p=pr.p
W=1.0; lam=W*W; mu=W/fam.A1
Cm=pr.hz.C(lam)
print('imag C0',abs(Cm[0].imag).max(), abs(Cm[1].imag).max())
print(np.linalg.eigvals(Cm[0]), 'mu',mu)
v1,i1,d1=C.frob_c(Cm,1+mu,p['z0'],p['nfrob'],2); print(v1,i1,d1)
v2,i2,d2=C.frob_c(Cm,-1+mu,p['z0'],p['nfrob'],2); print(v2,i2,d2)
Cr=P.taylor_S(P.m4_entries,4,P.S4,fam.c,fam.rh,lam,(6.0,))
vr1,_=P.frob_vec(Cr,1+mu,p['z0'],p['nfrob'],2); vr2,_=P.frob_vec(Cr,-1+mu,p['z0'],p['nfrob'],2); print(vr1,vr2)
print(abs(Cr[0]-Cm[0]).max(),abs(Cr[1]-Cm[1]).max())
