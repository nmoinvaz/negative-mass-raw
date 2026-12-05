"""dev pilot 1: off-centre compass at 1.30 (I505 star) then secant at rtol 1e-12"""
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
import compact_polar_track502_fine as F
import compact_polar_zero366 as Z
import compact_polar_follow518_compass as K
sys.argv = argv
C03 = complex(3.053868421787564e-08, 0.3877696008367554)
al = float(sys.argv[1]); center = complex(sys.argv[2]) if len(sys.argv) > 2 else C03
r1 = float(sys.argv[3]) if len(sys.argv) > 3 else 1e-3
spec = f"a{al:.4f}"
st, ac = CP.make_star(spec, 1e-10)
Pc = CP.problem(st, 3, rtol=1e-10, phi_cut=CP.PHICUT)
t0 = time.time()
ring = []
for r in (r1, r1 / 10):
    pts = K.ring(center, r, 8)
    ds = []
    for p in pts:
        ds.append(Pc.D(p))
    print(f"ring r={r:g} winding {K.winding(ds):+.0f}  |D| {min(abs(d) for d in ds):.2e}..{max(abs(d) for d in ds):.2e}  ({time.time()-t0:.0f} s)", flush=True)
    ring.append((pts, ds))
pts = np.concatenate([np.array(x[0]) for x in ring]); ds = np.concatenate([np.array(x[1]) for x in ring])
f = K.fit(pts, ds, center, 1, scale=r1 / 10)
zc = f['z']
print(f"compass: z = {zc.real:+.12e} {zc.imag:+.14e}i  |z-center| {abs(zc-center):.3e} rms {math.degrees(f['rms']):.4f}deg |c| {abs(f['c']):.1f} phi0 {math.degrees(f['phi0']):.2f} err {f['err']:.1e}", flush=True)
# check ring at zc
pts2 = K.ring(zc, 1e-8, 8)
ds2 = [Pc.D(p) for p in pts2]
f0 = K.fit(pts2, ds2, zc, 0)
print(f"check ring 1e-8 about zc: winding {K.winding(ds2):+.0f}  order-0 fit moves z by {abs(f0['z']-zc):.2e} rms {math.degrees(f0['rms']):.4f}deg |D| {min(abs(d) for d in ds2):.2e}..{max(abs(d) for d in ds2):.2e}  ({time.time()-t0:.0f} s)", flush=True)
Pr = CP.problem(st, 3, rtol=1e-12, phi_cut=CP.PHICUT)
W = T.Logged(Pr)
z, r = Z.secant(W, zc)
print(f"secant 1e-12 from zc: z = {z.real:+.12e} {z.imag:+.14e}i |D| {r:.2e} evals {len(W.log)} last {abs(W.log[-1][0]-W.log[-2][0]):.1e}  |z-zc| {abs(z-zc):.2e}  |z-C03| {abs(z-C03):.2e}  ({time.time()-t0:.0f} s)", flush=True)
