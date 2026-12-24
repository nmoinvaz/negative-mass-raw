import sys, math, json, copy
exec(open("/tmp/claude-1000/s/843924826223/scratchpad/dev2/common.py").read().split("mine = {")[0])
import numpy as np
from scipy.interpolate import PchipInterpolator
ev, ep, SQ2 = es.ev, es.ep, es.SQ2
D = "/tmp/claude-1000/s/843924826223/scratchpad/dev2"
c, h, dA, mem = -1.5, 0.02, 1e-4, ep.Member(-1.5)
name = es.case_name(c, h, dA)

def run(raw, delta_fn, wants):
    es.delta = delta_fn
    data = es.case_data(c, h, dA)
    rho_t = json.load(open(f"{D}/{raw}/rho/{name}.json"))["rho_t"]
    out = es.record(data, rho_t, wants, es.params(data.mem))
    return es.columns(out, wants)

wants = [40.0, 80.0, 119.5]
near = [round(x + k * h, 2) for x in wants for k in range(-14, 9) if x + k * h <= 119.5]
a = run("raw", own, wants + near)            # delta-hat of h = 0.02
b = run("raw_common", common, wants + near)  # delta-hat of h = 0.01
ga = dict(zip(wants + near, a))
gb = dict(zip(wants + near, b))

def keep(col, floor):
    s = copy.copy(col)
    sel = col.r > floor
    s.r, s.M, s.side = col.r[sel], col.M[sel], col.side[sel]
    return s

def by_u(col):
    out = {}
    for s in (1.0, -1.0):
        sel = (col.side == s) & (col.r > col.r_min * (1 + 1e-9))
        u, k = np.unique(np.log(col.r[sel] - col.r_min), return_index=True)
        out[s] = (u, col.M[sel][k])
    return out

print("one grid (h = 0.02), A - A* = 1e-4; delta-hat of h = 0.02 (a) against delta-hat of h = 0.01 (b)")
print("max |M_a/M_b - 1| at equal r over r > (1 + eps) min r, at the same x+ label:")
for w in wants:
    x, y = ga[w], gb[w]
    print(f"   x+ = {w:g}: min r {x.r_min:.5f} / {y.r_min:.5f}; " + "  ".join(
        f"eps {e:g}: {es.at_equal_r(keep(x, max(x.r_min, y.r_min) * (1 + e)), keep(y, max(x.r_min, y.r_min) * (1 + e))):.1e}" for e in (0, 1e-4, 1e-3, 1e-2, 0.05, 0.2)))

print("the same with b read on the column whose min r equals a's (linear in min r between grid columns, M taken at equal r - min r):")
for w in wants:
    x = ga[w]
    cols = sorted((gb[k] for k in near if abs(k - w) < 1), key=lambda col: col.r_min)
    i = int(np.searchsorted([col.r_min for col in cols], x.r_min))
    assert 0 < i < len(cols), (x.r_min, cols[0].r_min, cols[-1].r_min)
    lo, hi = cols[i - 1], cols[i]
    t = (x.r_min - lo.r_min) / (hi.r_min - lo.r_min)
    ul, uh, ux = by_u(lo), by_u(hi), by_u(x)
    line = []
    for e in (0, 1e-4, 1e-3, 1e-2, 0.05, 0.2):
        worst = 0.0
        for s in (1.0, -1.0):
            u, M = ux[s]
            sel = (np.exp(u) > e * x.r_min) & (u >= max(ul[s][0][0], uh[s][0][0])) & (u <= min(ul[s][0][-1], uh[s][0][-1]))
            if not sel.any():
                continue
            ref = (1 - t) * PchipInterpolator(ul[s][0], np.log(ul[s][1]))(u[sel]) + t * PchipInterpolator(uh[s][0], np.log(uh[s][1]))(u[sel])
            worst = max(worst, float(np.max(np.abs(M[sel] / np.exp(ref) - 1))))
        line.append(f"eps {e:g}: {worst:.1e}")
    print(f"   x+ = {w:g}: b at x+ = {(1 - t) * lo.xp + t * hi.xp:.3f};  " + "  ".join(line))
