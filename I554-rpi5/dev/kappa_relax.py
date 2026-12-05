"""Does the scalar Robin sign (mutation kappa) change S, and does it at a small rfar? One star (alpha_0 = 1.30), two frequencies.
Run from phase2/nonradial: python kappa_relax.py (development, not of record)."""
import sys
sys.path.insert(0, '.')
import numpy as np
import realaxis554_star as rs
snap = '/home/nathan/Source/negative-mass-raw/I6-mac/stars/snap/star_a1.3000.npz'
for rfar in (110.0, 40.0, 30.0, 24.0):
    for sig in (0.5126371315, 0.5126371315 + 1e-4):
        v = [rs.Star(snap, mut=m, rm=20.0, rfar=rfar).scatter(sig)['S'] for m in (None, 'kappa')]
        print('rfar %5.1f sigma %.10f |S_kappa - S| = %.3e' % (rfar, sig, abs(v[1] - v[0])), flush=True)
