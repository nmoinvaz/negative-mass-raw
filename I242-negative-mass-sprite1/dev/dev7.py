import sys
sys.path.insert(0,'/home/sprite/w242/notes/black_universe')
import numpy as np, polar as P, polar_complex as C
for c in (-0.3,-1.5):
    pr=C.Prob(2,c,'R1'); fam=pr.fam; kap=fam.A1/2
    print('c',c,'kappa',kap,'A1',fam.A1)
    Ws=np.sort(np.concatenate([np.linspace(0.9*kap,1.1*kap,21),[kap*(1-1e-6),kap*(1+1e-6)]]))
    for W in Ws:
        info={}
        try: d=pr(W,info)
        except Exception as e: print("  W/kappa %.6f"%(W/kap), e); continue
        print('  W/kappa %.6f D %+.6e incons %.1e'%(W/kap,d.real,info['incons']))
