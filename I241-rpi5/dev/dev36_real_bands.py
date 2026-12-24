import sys, math, numpy as np
sys.argv = ["x", "--raw=/home/nathan/Source/negative-mass-raw/I241-rpi5"]
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import evolve_endstate as es
from scipy.interpolate import PchipInterpolator
BANDS = (0, 2, 5, 10, 20, 50, 100, 1e3, 1e9)

def by_band(a, p, q, t):
    """max |M_a/M_b - 1| per radius band and side, b linear in x+ between columns p and q, at equal r - min r"""
    out = []
    for lo, up in zip(BANDS, BANDS[1:]):
        for s, tag in ((1.0, "+"), (-1.0, "-")):
            sel = (a.side == s) & (a.r >= lo) & (a.r < up) & (a.r > a.r_min)
            if not sel.any():
                continue
            u = np.log(a.r[sel] - a.r_min)
            vals = []
            for col in (p, q):
                sc = (col.side == s) & (col.r > col.r_min)
                uu, k = np.unique(np.log(col.r[sc] - col.r_min), return_index=True)
                inside = (u >= uu[0]) & (u <= uu[-1])
                v = np.full(len(u), np.nan)
                v[inside] = PchipInterpolator(uu, np.log(col.M[sc][k]))(u[inside])
                vals.append(v)
            d = np.abs(a.M[sel] / np.exp((1 - t) * vals[0] + t * vals[1]) - 1)
            if np.isfinite(d).any():
                out.append(f"[{lo:g},{up:g}){tag} {np.nanmax(d):.1e}")
    return "; ".join(out)

for c in (-1.5, -1.0):
    a_out = es.case(c, 0.02, 1e-4)
    b_out = es.case(c, 0.01, 1e-4)
    a = es.columns(a_out, es.SLICES)
    for col in es.columns(b_out, es.SLICES):
        print(f"c {c:g} h 0.01 x+ {col.want:g}: min r {col.r_min:.3f} at x- {col.x_min:.2f}; r max ahead {col.r[col.side > 0].max():.4g}, behind {col.r[col.side < 0].max():.4g}; x- to {col.xm[-1]:.2f}; M <= 0 cells {int((col.M <= 0).sum())}")
    rec = es.recorder(c, 0.01, 1e-4)
    ms = es.match(a, rec, es.XP)
    for col, m in zip(a, ms):
        print("  " + es.match_text(m), flush=True)
        if m["x"] is None:
            continue
        g = round(m["x"] / 0.02) * 0.02
        xs = tuple(round(g + 0.02 * k, 2) for k in range(-5, 6) if 0 < g + 0.02 * k <= es.XP)
        cs = es.columns(rec(xs), xs)
        for p, q in zip(cs, cs[1:]):
            if (p.r_min - col.r_min) * (q.r_min - col.r_min) <= 0 and p.r_min != q.r_min:
                t = (col.r_min - p.r_min) / (q.r_min - p.r_min)
                print(f"    h 0.02 against 0.01 by r: " + by_band(col, p, q, t), flush=True)
                break
