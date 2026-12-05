import json, sys, math, cmath, random
sys.path.insert(0, '.')
import numpy as np
import compact_polar_follow518_compass as K
C03 = complex(3.053868421787564e-08, 0.3877696008367554)
rows = [json.loads(l) for l in open('/home/nathan/Source/negative-mass-raw/I518-rpi5/dev/rings_c03.jsonl')]
pts = np.array([complex(*r['s']) for r in rows]); ds = np.array([complex(*r['D']) for r in rows])
radii = [1e-8, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3]
rng = random.Random(1)
for i, r in enumerate(radii):
    p, d = pts[8*i:8*i+8], ds[8*i:8*i+8]
    print(f"ring r={r:g}: |p-C03| {np.abs(p-C03).min():.3e}..{np.abs(p-C03).max():.3e} winding {K.winding(d):+.0f}")
    for order in (0, 1):
        out = []
        for off in (0.0, 0.5, 2.0):
            ang = rng.uniform(0, 6.28)
            z0 = C03 + off * r * cmath.exp(1j*ang)
            f = K.fit(p, d, z0, order)
            out.append(f)
        print(f"   order {order}: " + "  ".join(f"|z-C03| {abs(f['z']-C03):.2e} (err {f['err']:.1e} rms {math.degrees(f['rms']):.3f}deg phi0 {math.degrees(f['phi0']):.2f})" for f in out))
