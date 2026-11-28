import sys, numpy as np
sys.path.insert(0, '/Users/nathan/Source/negative-mass-i6/phase2/nonradial')
sys.path.insert(0, '/Users/nathan/Source/negative-mass-raw/I6-mac/pilot'); import compact_polar_v1 as CP
import verify_polar as V
st, ac = CP.load_star(sys.argv[1], 1.30)
row = CP.star_row(st, ac)
rng = np.random.default_rng(0)
for rv in CP.verify_radii(row):
    for l in (2,):
        res = V.check(st, l, [0.05, 0.7, 5.0], [rv], rng)
        good = np.array([x[3] for x in res if not x[2]])
        print(f"r={rv:8.3f} l={l}: tt max by s:", ' '.join(f"{good[i,0]:.1e}" for i in range(len(good))), ' rr:', ' '.join(f"{good[i,2]:.1e}" for i in range(len(good))))
# mesh nodes near radii
x = st.sol.x
for rv in CP.verify_radii(row):
    j = np.argmin(abs(x - rv)); print(f"r={rv:8.3f}: nearest mesh node {x[j]:.5f} (dist {abs(x[j]-rv):.2e}), local spacing {np.diff(x)[min(j, len(x)-2)]:.3e}")
