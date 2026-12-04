# #539 addendum 3: where the 32-against-48-point X0b fails on strip 1.0125 (run 1) and what the nodes look like along the path.  Env as scripts/env539.sh; log logs/x0b_diag539.log
import sys, os, numpy as np
sys.path.insert(0, os.environ["NR"])
import compact_polar_moment539 as M5
X = M5.X
spec = "strip:1.0125"
name, al, x0, x1, y0, y1 = M5.box_geom(spec)
z, D, Rs, lg = M5.load_rec(name, x0, x1, y0, y1)
g = M5.Gfac(al)
P, w = g.P, g.w
kp, km = np.sqrt(1 + (z - 1j * w) ** 2), np.sqrt(1 + (z + 1j * w) ** 2)
km = np.where(z.real < 0, -km, km)
d = []
for i, s in enumerate(z):
    a, _ = g.Itil(s, Rs[i], kp[i], km[i], 48)
    b, _ = g.Itil(s, Rs[i], kp[i], km[i], 32)
    c, _ = g.Itil(s, Rs[i], kp[i], km[i], 96)
    d.append((abs(a - b) / abs(a), abs(a - c) / abs(a), abs(Rs[i]), s))
d.sort(key=lambda t: -t[0])
for t in d[:6]:
    print(f"|32-48|/|I| {t[0]:.2e}  |48-96|/|I| {t[1]:.2e}  |Rs| {t[2]:.1f}  s {t[3]:.3e}")
# along the path for the worst node: f R, and the eigenvalue gap
s = d[0][3]
i = int(np.argmin([abs(s - zz) for zz in z]))
for u in np.linspace(0, 1, 9):
    R = P.Rc + u * (Rs[i] - P.Rc)
    lam = np.linalg.eigvals(P._Jvac(R + 0j, s)[2:, 2:])
    o = np.argsort((P.e * lam).real)
    print(f"u {u:.3f} |R| {abs(R):8.1f}  Re(e lam) sorted " + " ".join(f"{(P.e*lam[j]).real:+.4f}" for j in o) + f"  f R = {((lam[o[:2]].sum()+kp[i]+km[i])*R):.3f}")
