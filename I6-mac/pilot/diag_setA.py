import sys, numpy as np
sys.path.insert(0, '/Users/nathan/Source/negative-mass-i6/phase2/nonradial')
sys.path.insert(0, '/Users/nathan/Source/negative-mass-raw/I6-mac/pilot'); import compact_polar_v1 as CP
import verify_polar as V
snap = sys.argv[1]
for a0 in (1.10, 1.20, 1.30):
    st, ac = CP.load_star(snap, a0); row = CP.star_row(st, ac)
    iv = CP.IVPStar(st, row['rs'] + 3.0)
    for name, star in (('bvp', st), ('ivp', iv)):
        for tag, radii in (('A', [0.3, 1.5, 3.0, 6.0]), ('B', [0.5*row['r_half'], row['r_half']-4, row['r_half'], row['r_half']+4, row['rs']])):
            for l in (2, 3):
                rng = np.random.default_rng(0)
                res = V.check(star, l, [0.05, 0.7, 5.0], radii, rng)
                good = np.array([x[3] for x in res if not x[2]]); bad = np.array([x[3] for x in res if x[2]])
                print(f"a0={a0} {name} set{tag} l={l}: true max {good.max():.1e} (tt {good[:,0].max():.1e}); ctrl min tt/rr/ang/KGR/KGI {bad[:,0].min():.1e} {bad[:,2].min():.1e} {bad[:,5].min():.1e} {bad[:,6].min():.1e} {bad[:,7].min():.1e}", flush=True)
