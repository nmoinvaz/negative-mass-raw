import os, sys, time, numpy as np
RAW = os.path.expanduser('~/Source/negative-mass-raw/I560-rpi5/needle')
os.environ['R512'] = RAW
os.environ['CP_SNAP'] = RAW + '/stars/snap'
sys.path.insert(0, '/home/nathan/Source/negative-mass-i560/phase2/nonradial')
argv, sys.argv = sys.argv, sys.argv[:1]
import compact_polar as CP, compact_polar_track502 as T
sys.argv = argv
spec, rtol = sys.argv[1], float(sys.argv[2])
re0, im0 = float(sys.argv[3]), float(sys.argv[4])
CP.RTOL = rtol
t0 = time.time()
P, st, v = T.new_problem(spec, 2)
print('built %.1fs rm=%.3f' % (time.time() - t0, P.rm), flush=True)
z0 = complex(re0, im0)
for d in (0, 1e-10, 1e-9, 1e-8, -1e-8, 1e-7, 1e-6):
    t = time.time(); x = z0 + d; f = P.D(x)
    print('D(z0%+.0e) = %.4e %+.4ei  |D| %.3e  (%.1fs)' % (d, f.real, f.imag, abs(f), time.time() - t), flush=True)
