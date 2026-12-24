import sys, math, numpy as np
sys.argv = ["x", "--raw=/home/nathan/Source/negative-mass-raw/I241-rpi5"]
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import evolve_endstate as es
ep = es.ep
for c in (-1.5, -1.0):
    mem = ep.Member(c)
    for h in (0.01, 0.005):
        rec = es.planted_rec(mem, h, es.shift_of(c), es.a_star(c, h), es.delta(c, h))
        out = rec((6.0, 7.0, 8.0))
        print(f"c = {c:g}, h = {h:g}: rho_h = {mem.rh:.6f}, shift = {es.shift_of(c):.6g}, A* = {es.a_star(c, h):.6g}")
        for col in es.columns(out, (6.0, 7.0, 8.0)):
            ref = es.m_b(mem, col.r, col.side, 1.0)
            d = np.abs(col.M / ref - 1)
            j = int(np.argmax(d))
            print(f"  x+ {col.want:g}: x- to {col.xm[-1]:.2f}, inner {col.inner}, min r {col.r_min:.6f} at x- {col.x_min:.2f}, r end {col.r[-1]:.6f}; "
                  f"max d {d[j]:.2e} at x- {col.xm[j]:.2f} (r {col.r[j]:.4f}, side {col.side[j]:+.0f}, M {col.M[j]:.5f}, member {ref[j]:.5f})")
            for xm in (2, 5, 8, 10, 12, 15, 20, 24):
                i = int(np.searchsorted(col.xm, xm))
                if i < len(col.xm):
                    print(f"      x- {col.xm[i]:5.2f}: r {col.r[i]:.6f} phi {col.phi[i]:+.5f} M {col.M[i]:.6f} d {d[i]:.2e} r+ {col.rp[i]:+.3e} r- {col.rm[i]:+.3e}")
