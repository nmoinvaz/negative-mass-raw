"""exploratory (no declared rule): M = 5, r1 0.2, rtol 1e-12. det S'_ll and mu_1 on a grid of mu around the zero;
a straight-line fit of det gives a less noisy mu_0, and mu_1 is read there. argv: background (cld or i34)"""
import sys, os, json
sys.path.insert(0, os.path.expanduser("~/w361/notes/wormhole_next"))
import numpy as np, mu_first_order as m
bg = sys.argv[1]
M = 5
c = m.Ctx(M, m.load_bg(M, bg), 0.2, 1e-12)
c.refine()
o = c.omega1()
print(json.dumps(dict(bg=bg, omega1=o["omega1"])), flush=True)
mus = [-1.0026 + 2e-4 * i for i in range(0, 13)]
rows = []
for mu in mus:
    S, dS, a = c.smatrix(mu, True)
    sh = c.shift(mu, S, a, True, o["dx"])
    d = float(np.linalg.det(S[:2, :2]))
    rows.append((mu, d, float(sh["lam1"])))
    print(json.dumps(dict(bg=bg, mu=mu, det=d, mu1=float(sh["lam1"]), sv=sh["sv"])), flush=True)
r = np.array(rows)
p = np.polyfit(r[:, 0], r[:, 1], 1)
mz = -p[1] / p[0]
q = np.polyfit(r[:, 0], r[:, 2], 2)
print(json.dumps(dict(bg=bg, fit_zero=mz, det_slope=p[0], mu1_at_fit_zero=float(np.polyval(q, mz)),
                      det_resid_rms=float(np.std(r[:, 1] - np.polyval(p, r[:, 0]))))), flush=True)
