import sys
sys.path.insert(0,'/home/sprite/w242/notes/black_universe')
import numpy as np, polar as P, polar_complex as C
for ell in (2,1):
  for c in (0.0,-0.3,-1.5):
    pr=C.Prob(ell,c,'R1'); fam=pr.fam
    Ws=np.exp(np.linspace(np.log(0.01),np.log(8),40))
    D=np.array([pr(W) for W in Ws])
    Dp=np.array([P.D_l2(W,fam,P.RES['R1']) if ell==2 else P.D_l1(W,fam,P.RES['R1']) for W in Ws[::4]])
    sg=np.sign(D.real)
    print(ell,c,'max|imag|/|D|',np.max(abs(D.imag)/abs(D)),'sign changes',int(np.sum(sg[1:]!=sg[:-1])),'ratio sign polar',set(np.sign(D.real[::4]/Dp)))
