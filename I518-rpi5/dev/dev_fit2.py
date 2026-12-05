import json, sys, math, cmath, random
sys.path.insert(0, '.')
import numpy as np
import compact_polar_follow518_compass as K
C03 = complex(3.053868421787564e-08, 0.3877696008367554)
rows = [json.loads(l) for l in open('/home/nathan/Source/negative-mass-raw/I518-rpi5/dev/rings_c03.jsonl')]
pts = np.array([complex(*r['s']) for r in rows]); ds = np.array([complex(*r['D']) for r in rows])
radii = [1e-8, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3]
def ringsel(i): return slice(8*i, 8*i+8)
rng = random.Random(2)
for (i, j) in [(5,4),(5,3),(4,3),(4,2),(3,2),(3,1),(2,1),(2,0),(5,2)]:
    p = np.concatenate([pts[ringsel(i)], pts[ringsel(j)]]); d = np.concatenate([ds[ringsel(i)], ds[ringsel(j)]])
    out=[]
    for off in (0.0, 0.5, 2.0):
        z0 = C03 + off*radii[j]*cmath.exp(1j*rng.uniform(0,6.28))
        f = K.fit(p, d, z0, 1, scale=radii[j])
        out.append(f)
    print(f"rings {radii[i]:g}+{radii[j]:g}: " + "  ".join(f"|z-C03| {abs(f['z']-C03):.2e} (err {f['err']:.1e} rms {math.degrees(f['rms']):.4f}deg |c| {abs(f['c']):.1f})" for f in out))
