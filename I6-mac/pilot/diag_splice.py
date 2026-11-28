import sys, numpy as np
sys.path.insert(0, '/Users/nathan/Source/negative-mass-i6/phase2/nonradial')
sys.path.insert(0, '/Users/nathan/Source/negative-mass-raw/I6-mac/pilot'); import compact_polar_v1 as CP
snap = sys.argv[1]
for a0 in (1.10, 1.20, 1.30):
    st, ac = CP.load_star(snap, a0); row = CP.star_row(st, ac)
    iv = CP.IVPStar(st, row['rs'] + 6.0)
    r = np.linspace(0.5, row['rs'] + 5, 400)
    d = np.abs(np.array(iv.bg(r)) / np.array(st.bg(r)) - 1)   # (al, a, phi, u) rows
    big = lambda tol: r[np.argmax(d.max(axis=0) > tol)]
    print(f"a0={a0}: r_half={row['r_half']:.1f} rs={row['rs']:.1f}; first r where max rel diff > 1e-9: {big(1e-9):.1f}, 1e-8: {big(1e-8):.1f}, 1e-7: {big(1e-7):.1f}, 1e-6: {big(1e-6):.1f}, 1e-5: {big(1e-5):.1f}")
    for rv in (row['r_half'], row['r_half'] + 4, row['rs']):
        j = np.argmin(abs(r - rv)); print(f"   r={r[j]:.1f}: rel diff al,a,phi,u = {d[:, j]}")
