import sys, numpy as np, time
sys.path.insert(0, '/Users/nathan/Source/negative-mass-i6/phase2/nonradial')
sys.path.insert(0, '/Users/nathan/Source/negative-mass-raw/I6-mac/pilot'); import compact_polar_v1 as CP
import phantom_follow as PF
import verify_polar as V
snap = sys.argv[1]
for a0 in (1.10, 1.20, 1.30):
    guess, ac = PF.load_checkpoint(CP.snap_path(snap, a0))
    st0 = PF.solve_lapse(ac, -1, guess, guess.R)
    for tol in (1e-10, 1e-11):
        t = time.time()
        try:
            st = PF.solve_lapse(ac, -1, st0, guess.R, tol=tol)
        except Exception as e:
            print(a0, tol, 'FAIL', str(e)[:100]); continue
        row = CP.star_row(st, ac)
        print(f"a0={a0} tol={tol:.0e}: w={st.w:.12f} (tol1e-8 {st0.w:.12f}, d={st.w-st0.w:+.1e}) M={st.M:+.9f} (d={st.M-st0.M:+.1e}) nmesh={st.nmesh} rms={st.max_res:.1e} {time.time()-t:.0f}s")
        for tag, radii in (('A', [0.3, 1.5, 3.0, 6.0]), ('B', [0.5*row['r_half'], row['r_half']-4, row['r_half'], row['r_half']+4, row['rs']])):
            for l in (2, 3):
                rng = np.random.default_rng(0)
                res = V.check(st, l, [0.05, 0.7, 5.0], radii, rng)
                good = np.array([x[3] for x in res if not x[2]])
                print(f"    set{tag} l={l}: true max {good.max():.1e}", flush=True)
