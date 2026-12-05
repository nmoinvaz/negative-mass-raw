import os, sys, time, numpy as np
RAW = os.path.expanduser('~/Source/negative-mass-raw/I560-rpi5/needle')
os.environ['R512'] = RAW
os.environ['CP_SNAP'] = RAW + '/stars/snap'
sys.path.insert(0, '/home/nathan/Source/negative-mass-i560/phase2/nonradial')
argv, sys.argv = sys.argv, sys.argv[:1]
import compact_polar as CP, compact_polar_track502 as T
sys.argv = argv
spec, rtol, re0, im0, step = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
CP.RTOL = rtol
P, st, v = T.new_problem(spec, 2)
z0 = complex(re0, im0); z1 = z0 + step
t0 = time.time()
f0, f1 = P.D(z0), P.D(z1)
for k in range(30):
    z2 = z1 - f1 * (z1 - z0) / (f1 - f0)
    z0, f0, z1 = z1, f1, z2
    f1 = P.D(z1)
    print('it %2d z = %.12e %.14f  |D| %.3e  step %.2e  (%.0fs)' % (k, z1.real, z1.imag, abs(f1), abs(z1 - z0), time.time() - t0), flush=True)
    if abs(z1 - z0) < 1e-14: break
