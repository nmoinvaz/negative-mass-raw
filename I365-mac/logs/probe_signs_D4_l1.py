# l = 1, D = 4: shape of the signed sigma through the real sign changes found at mu <= -2.35 (development)
import sys
sys.path.insert(0, "/Users/nathan/Source/negative-mass-i365/notes/wormhole_next")
import numpy as np
import ghost_indep as gi
from ghost_indep_check import STATES
bg = gi.Background(STATES[4.0]); G = gi.Ghost(bg, 1, kf=63)
kw = dict(xm=0.5, u0=0.1, K=40, x0=1e-6)
for z in (-2.347139668190, -2.518108353484):
    print("root %.12f" % z, flush=True)
    for d in (-1e-3, -1e-4, -1e-5, -1e-6, -1e-7, 0.0, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3):
        ld, dd = G.logdet(z + d, detail=True, **kw)
        sv = dd["sv"]
        print("  d %+.0e  signed sigma % .4e   sv[-1] %.3e sv[-2] %.3e  Re ld %.4f  Im ld/pi %.6f  lpole %.3f" %
              (d, G.signed_sigma(z + d, **kw), sv[-1], sv[-2], ld.real, ld.imag / np.pi, dd["lpole"].real), flush=True)
