import sys, numpy as np
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em
for c,rb,m,Ts in ((0.5,-6.0,1024,(1.0,2.0,3.0,4.0,5.0,6.0,7.0,8.0)),(0.0,-6.0,1024,(3.0,5.0,7.0))):
    for T in Ts:
        dC,Y=em.constraint_ratio(c,rb,m,T)
        print(f'c={c} T={T}: dC={dC:+.3e}  Y={Y:+.3e}  dC/Y={dC/Y:+.3f}',flush=True)
