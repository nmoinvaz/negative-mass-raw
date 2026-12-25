"""The last row (alpha_0 = 4.01790625) re-solved at larger R with phantom_follow.solve_lapse, then evaluated by
axial_compact.star. Run from phase2/nonradial of the negative-mass worktree: python rbox.py ../stars/snap ."""
import os
import sys

sys.path.insert(0, os.getcwd())
import axial_compact as A
import phantom_follow as PF

snap, out = sys.argv[1], sys.argv[2]
row = A.family_rows()[-1]
src = f"{snap}/star_a4.0179.npz"
print(f"{'R':>8s} {'omega':>12s} {'N':>11s} {'M':>12s}  S   {'min B':>10s} {'dip B':>13s} {'dip r':>7s} {'B(R)':>10s}")
guess, ac = PF.load_checkpoint(src)
box = guess.R
for R in (None, 1100.0, 1300.0, 1600.0, 1919.0):
    path = src
    if R:
        try:
            st = PF.solve_lapse(ac, PF.EPS, guess, R)
        except RuntimeError as e:
            print(f"R={R:.0f}: {e}")
            continue
        path = f"{out}/star_a4.0179_R{R:.0f}.npz"
        PF.save_checkpoint(path, st, ac)
        guess, _ = PF.load_checkpoint(path)
    s = A.star(row, path, None)
    sol, y, w, box = A.load(path)
    q = A.stored_quantities(sol, y, w, box)
    print(f"{box:8.1f} {w:12.10f} {q['N']:11.5f} {q['M']:12.5f}  {'ok' if not s['bad'] else 'NO'}  "
          f"{s['minB'][0]:10.3e} {s['dip'][0]:13.10f} {s['dip'][1]:7.2f} {s['B_out']:10.3e}")
