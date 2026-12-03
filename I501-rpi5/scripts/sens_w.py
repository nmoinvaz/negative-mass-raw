import sys, os, time
sys.path.insert(0, '/home/nathan/Source/negative-mass-i501/phase2/nonradial')
import numpy as np
import indep_polar501 as I
for dw in (-5e-7, 0.0, 5e-7):
    bg = I.bgm.own_star(0.853087 + dw, 8 * np.pi, 0.0, 0.0, R=60.0)
    bg.save(os.environ['SP'] + f'/run/minibs_dw{dw:+.0e}.npz')
    P = I.Problem(bg, 2, 281, 40.0, 2000.0, None, (3, 5, 1))
    s, z, h = P.solve(-5.357e-5 + 0.1195205j, verbose=False)
    print(f"dw={dw:+.1e} M={bg.par['Mext']:.9f} s = {s.real:.9e} {s.imag:+.9f}i  cres={P.constraint_residual(s, z):.1e}", flush=True)
