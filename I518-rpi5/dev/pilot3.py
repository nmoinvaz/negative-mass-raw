"""dev pilot 3: zoom compass from C03 at a distant star: stages of ring pairs, then verification ring and secant"""
import os, sys, json, math, cmath, time
R518 = os.path.expanduser('~/Source/negative-mass-raw/I518-rpi5')
os.environ['CP_SNAP'] = R518 + '/stars518/snap'
os.environ['OMP_NUM_THREADS'] = os.environ['OPENBLAS_NUM_THREADS'] = '1'
NR = os.path.expanduser('~/Source/negative-mass-i518/phase2/nonradial')
sys.path.insert(0, NR)
argv, sys.argv = sys.argv, sys.argv[:1]
import numpy as np
import compact_polar as CP
import compact_polar_track502 as T
import compact_polar_zero366 as Z
import compact_polar_follow518_compass as K
sys.argv = argv
C03 = complex(3.053868421787564e-08, 0.3877696008367554)
al = float(sys.argv[1]); center = complex(sys.argv[2]); radii = [float(x) for x in sys.argv[3].split(',')]
K8 = int(sys.argv[4]) if len(sys.argv) > 4 else 8
st, ac = CP.make_star(f"a{al:.4f}", 1e-10)
Pc = CP.problem(st, 3, rtol=1e-10, phi_cut=CP.PHICUT)
t0 = time.time()
z = center
for i, r1 in enumerate(radii):
    pts_all, ds_all = [], []
    for r in (r1, r1 / 10):
        pts = K.ring(z, r, K8, 0.1 + 0.37 * i)
        ds = [Pc.D(p) for p in pts]
        print(f"  stage {i} ring r={r:g} winding {K.winding(ds):+.0f}  |D| {min(abs(d) for d in ds):.2e}..{max(abs(d) for d in ds):.2e}  ({time.time()-t0:.0f} s)", flush=True)
        pts_all += pts; ds_all += ds
    f = K.fit(np.array(pts_all), np.array(ds_all), z, 1, scale=r1 / 10)
    print(f"stage {i}: r1 {r1:g}: z = {f['z'].real:+.12e} {f['z'].imag:+.14e}i  shift {abs(f['z']-z):.3e}  rms {math.degrees(f['rms']):.4f}deg |c| {abs(f['c']):.1f} phi0 {math.degrees(f['phi0']):.2f} err {f['err']:.1e}", flush=True)
    z = f['z']
pts2 = K.ring(z, 1e-8, 8)
ds2 = [Pc.D(p) for p in pts2]
f0 = K.fit(pts2, ds2, z, 0)
print(f"verify ring 1e-8: winding {K.winding(ds2):+.0f} order-0 shift {abs(f0['z']-z):.2e} rms {math.degrees(f0['rms']):.4f}deg  ({time.time()-t0:.0f} s)", flush=True)
zf = f0['z']
Pr = CP.problem(st, 3, rtol=1e-12, phi_cut=CP.PHICUT)
W = T.Logged(Pr)
zz, r = Z.secant(W, zf)
print(f"secant 1e-12 from compass: z = {zz.real:+.12e} {zz.imag:+.14e}i |D| {r:.2e} evals {len(W.log)} last {abs(W.log[-1][0]-W.log[-2][0]):.1e}  |z-zfinal| {abs(zz-zf):.2e}  move from C03 {abs(zz-C03):.4e}  ({time.time()-t0:.0f} s)", flush=True)
