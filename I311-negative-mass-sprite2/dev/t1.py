import sys, time, os
sys.path.insert(0, os.path.expanduser('~/w311/notes/black_universe'))
sys.argv = sys.argv[:1]
import numpy as np
import horizon_sector as hs
import full_slice as fs
t=time.time()
kc = hs.kchart(-1.5)
print('chart', time.time()-t, kc.kappa, flush=True)
for h in (0.005, 0.0025):
    t=time.time()
    su = hs.KSetup(-1.5, h, *hs.RECT, hs.CLASSES['A0'], kc=kc)
    U = su.run()
    print(h, 'wall', su.wall, 'tot', time.time()-t, U.shape, flush=True)
    V = su.V0 + h*np.arange(su.Nv+1)
    print(hs.horizon_fit(U[0,:,su.ih], V), flush=True)
