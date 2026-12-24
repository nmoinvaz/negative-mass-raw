import sys,time
sys.path.insert(0,'/home/sprite/w242/notes/black_universe')
import numpy as np, polar as P, polar_complex as C, stability as st
for ell in (2,1):
  for c in (-0.3,-1.5,0.0):
    pr=C.Prob(ell,c,'R1'); fam=pr.fam
    print('ell',ell,'c',c,'lin_err',pr.hz.lin_err if pr.hz else None)
    rat=[]
    for W in (0.05,0.3,1.0,3.0,8.0):
        t=time.time(); d=pr(W); t1=time.time()-t
        d0=P.D_l2(W,fam,P.RES['R1']) if ell==2 else P.D_l1(W,fam,P.RES['R1'])
        rat.append(d/d0)
        print('  W',W,d,d0,'ratio',d/d0,'t',round(t1,2),flush=True)
