import sys, os, time
sys.path.insert(0, '/home/nathan/Source/negative-mass-i501/phase2/nonradial')
sys.path.insert(0, '/home/nathan/Source/negative-mass-i501/phase2')
import numpy as np
import boson_star as bs
bs.LAM = 0.0; bs.MU = 0.0
import background as theirs          # allowed: phase2/nonradial/background.py
import indep_polar501 as I

class Adapter:
    def __init__(self, st, w):
        self.st = st
        self.par = dict(w=w, Q=8 * np.pi, LAM=0.0, MU=0.0, Mext=st.M, R=st.R)
    def arrays(self, r):
        al, a, phi0, u = self.st.bg(r)
        return al**2, a**2, u, phi0**2

for tol in (1e-9, 1e-6):
    t = time.time()
    st = theirs.solve_star(0.853087, +1, tol=tol)
    print(f"tol={tol:.0e}: M={st.M:.9f} phic={st.phic:.9f} mesh={st.nmesh} rms={st.max_res:.1e} [{time.time()-t:.0f}s]", flush=True)
    bg = Adapter(st, 0.853087)
    for N, L in ((221, 40.0), (281, 40.0)):
        P = I.Problem(bg, 2, N, L, 2000.0, None, (3, 5, 1))
        s, z, h = P.solve(-5.357e-5 + 0.1195205j, verbose=False)
        print(f"  N={N} L={L}: s = {s.real:.9e} {s.imag:+.9f}i  cres={P.constraint_residual(s, z):.1e}", flush=True)
