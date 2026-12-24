import math, numpy as np, sys
# column statistics: min r, two-column mismatch at equal r, C-- residual, roundoff bound
def load(f):
    d = np.load(f); return d["XS"], d["cols"], float(d["h"]), float(d["c"])
def branches(cols):
    r, f, ph, rp, rm = cols
    ok = np.isfinite(r); r, f, ph, rp, rm = (a[ok] for a in cols)
    M = 0.5 * r * (1 + 2 * np.exp(f) * rp * rm)
    j = int(np.argmin(r))
    return r, f, ph, rp, rm, M, j
for fn in sys.argv[1:]:
    XS, cols, h, c = load(fn)
    print(fn, "h", h, "c", c)
    for n, x in enumerate(XS):
        r, f, ph, rp, rm, M, j = branches(cols[n])
        bound = np.max(r * np.exp(f) * np.abs(rp) * np.spacing(r) / h / np.abs(M))
        # C-- on the column: r_mm + f_m r_m - r/2 phi_m^2
        def d1(a): return (a[2:] - a[:-2]) / (2 * h)
        def d2(a): return (a[2:] - 2 * a[1:-1] + a[:-2]) / h**2
        t1, t2, t3 = d2(r), d1(f) * d1(r), -0.5 * r[1:-1] * d1(ph)**2
        res = np.abs(t1 + t2 + t3) / (np.abs(t1) + np.abs(t2) + np.abs(t3) + 1e-300)
        nn = len(res); xm = np.arange(nn) * h
        med = [float(np.median(res[(xm >= a) & (xm < b)])) for a, b in ((0, 8), (8, 14), (14, 20), (20, 25)) if ((xm >= a) & (xm < b)).any()]
        print(f"  x+={x:6}: rmin={r[j]:.5f} M_rt_bound={bound:.2e} C-- median rel by x- band {['%.1e' % v for v in med]} phi range {ph.min():+.4f} {ph.max():+.4f}")
    # two-column mismatch at equal r, side behind the minimum
    out = []
    for a, b in ((-3, -1), (-2, -1)):
        r1, *_, M1, j1 = branches(cols[a]); r2, *_, M2, j2 = branches(cols[b])
        for side in ("ahead", "behind"):
            s1 = slice(0, j1 + 1) if side == "ahead" else slice(j1, None); s2 = slice(0, j2 + 1) if side == "ahead" else slice(j2, None)
            x1, y1, x2, y2 = r1[s1], M1[s1], r2[s2], M2[s2]
            o1, o2 = np.argsort(x1), np.argsort(x2)
            x1, y1, x2, y2 = x1[o1], y1[o1], x2[o2], y2[o2]
            lo, hi = max(x1[0], x2[0]), min(x1[-1], x2[-1])
            if hi <= lo:
                print(f"  x+ {XS[a]} vs {XS[b]} {side}: no common r"); continue
            w = (x1 >= lo) & (x1 <= hi)
            d = np.abs(np.interp(x1[w], x2, y2) / y1[w] - 1)
            print(f"  x+ {XS[a]} vs {XS[b]} {side}: common r [{lo:.1f}, {hi:.1f}] max |dM/M| {d.max():.3e} median {np.median(d):.3e}")
