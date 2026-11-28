import sys, numpy as np, time
sys.path.insert(0, '/Users/nathan/Source/negative-mass-i6/phase2/nonradial')
sys.path.insert(0, '/Users/nathan/Source/negative-mass-raw/I6-mac/pilot'); import compact_polar_v1 as CP
import verify_polar as V
a0 = float(sys.argv[2])
st, ac = CP.load_star(sys.argv[1], a0)
row = CP.star_row(st, ac)
t = time.time(); iv = CP.IVPStar(st, row['rs'] + 3.0); print('ivp built', f'{time.time()-t:.1f}s', iv.sol.t.size, 'steps')
# compare ivp vs bvp bg at radii
r = np.array(CP.verify_radii(row))
print('bg diff ivp-bvp rel:', np.abs(np.array(iv.bg(r)) / np.array(st.bg(r)) - 1).max(axis=1))
for name, star in (('bvp', st), ('ivp', iv)):
    out = CP.run_verify(star, row)
    for o in out:
        print(name, 'l', o['l'], 'true', ' '.join(f"{k}={v:.1e}" for k, v in zip(o['keys'], o['true_max'])))
        print(name, 'l', o['l'], 'ctrl', ' '.join(f"{k}={v:.1e}" for k, v in zip(o['keys'], o['ctrl_min'])))
