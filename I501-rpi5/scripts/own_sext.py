# dev run: own re-solve of the T10 parameters (eps = -1, Lam = 10240, mu = Lam^2/4.8, w = 0.4328271212979357)
import sys, time
import numpy as np
sys.path.insert(0, '/home/nathan/Source/negative-mass-i501/phase2/nonradial')
import indep_polar501_bg as bgm
t0 = time.time()
LAM = 10240.0; MU = LAM**2 / 4.8
bg = bgm.own_star(float(sys.argv[2]), 8 * np.pi, LAM, MU, R=60.0, rend=25.0, verbose=True)
print("own sextic eps=+1: M =", bg.par['Mext'], " phi_c =", np.exp(bg.y[0, 0]), " nodes", bg.x.size, " rms", bg.rms, f"[{time.time()-t0:.0f}s]")
bg.save(sys.argv[1])
