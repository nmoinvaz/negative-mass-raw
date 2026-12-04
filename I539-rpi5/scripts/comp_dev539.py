# #539 addendum 3: development of the composite integrator on six strip-1.0125 nodes (breakpoints m, points n and n2), not an acceptance check.  Env as scripts/env539.sh; log dev/comp_dev539.log
import sys, os, time, numpy as np
sys.path.insert(0, os.environ["NR"])
import compact_polar_moment539 as M5

def comp(f, Rc, Rs, n, m):
    t, w = np.polynomial.legendre.leggauss(n)
    t, w = 0.5 * (t + 1), 0.5 * w
    br = [0.0] + [2.0 ** -k for k in range(m, -1, -1)]
    tot, mx = 0j, 0.0
    for a, b in zip(br[:-1], br[1:]):
        u = a + t * (b - a)
        Rp = Rc + u * (Rs - Rc)
        v = np.array([f(R) for R in Rp])
        tot += (Rs - Rc) * (b - a) * complex(w @ v)
    return -tot

name, al, x0, x1, y0, y1 = M5.box_geom("strip:1.0125")
z, D, Rs, lg = M5.load_rec(name, x0, x1, y0, y1)
g = M5.Gfac(al); P, w_ = g.P, g.w
kp, km = np.sqrt(1 + (z - 1j * w_) ** 2), np.sqrt(1 + (z + 1j * w_) ** 2)
km = np.where(z.real < 0, -km, km)
idx = [0, 1, 40, 80, len(z) // 2, len(z) - 5]
for m in (6, 8, 10):
    for (n1, n2) in ((8, 12), (12, 16), (16, 24)):
        t0 = time.time(); worst = 0
        for i in idx:
            f = lambda R: g.f_int(z[i], R, kp[i], km[i])
            a, b = comp(f, P.Rc, Rs[i], n1, m), comp(f, P.Rc, Rs[i], n2, m)
            worst = max(worst, abs(a - b) / abs(a))
        ref = [comp(lambda R: g.f_int(z[i], R, kp[i], km[i]), P.Rc, Rs[i], 40, 12) for i in idx]
        e = max(abs(comp(lambda R, i=i: g.f_int(z[i], R, kp[i], km[i]), P.Rc, Rs[i], n2, m) - r) / abs(r) for i, r in zip(idx, ref))
        print(f"m {m:2d} n {n1}/{n2}: worst |n1 - n2|/|I| {worst:.2e}  error of n2 vs (m 12, n 40) {e:.2e}  ({(time.time()-t0)/len(idx):.2f} s per node)")
