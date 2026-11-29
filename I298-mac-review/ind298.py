#!/usr/bin/env python3
"""Independent reading of #298's stored runs (README.md): own departure from the stored pair locus, own plateau from the chain series,
own quadratic fit. Imports nothing from the repository; shares the stored arrays only."""
import json, os, sys
import numpy as np
RAW = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS = os.path.join(RAW, "I298-dh610", "runs")
MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
EPS = 1e-3
REC = {}   # #298's printed table (settled_mass_delta_d56_output.txt): (D, k, e) -> (t_dep, r_th, M)
for ln in open(sys.argv[1]):
    pass
fails = []


def member(D, k, e):
    L = np.load(f"{RUNS}/D{D}_G_k{k}/e{e}/member/locus.npz")
    sa, sb = L["s_a"], L["s_b"]
    common, ia, ib = np.intersect1d(sa, sb, return_indices=True)
    t = L["t_a"][ia]
    r = 0.5 * (L["r_a"][ia] + L["r_b"][ib])
    q = 0.5 * np.abs(L["r_a"][ia] - L["r_b"][ib]) / r
    if MUT == "eps10":
        q = q / 10.0
    k0 = next(j for j in range(len(t)) if t[j] >= 6.0 and q[j] >= EPS)
    f = (EPS - q[k0 - 1]) / (q[k0] - q[k0 - 1])
    return t[k0 - 1] + f * (t[k0] - t[k0 - 1]), r[k0 - 1] + f * (r[k0] - r[k0 - 1])


def plateau(D, k, e):
    S = np.load(f"{RUNS}/D{D}_G_k{k}/e{e}/chain/series.npz")
    v, M = S["xp"], S["M"]
    return float(M[v > v[-1] - 1.0].mean())


txt = open(sys.argv[1]).read().split("\n")
for D in (5, 6):
    blk = txt[[i for i, l in enumerate(txt) if l.startswith(f"== D = {D}:")][0] + 2:]
    for l in blk[:18]:
        p = l.split()
        REC[(D, int(p[1]), int(p[0]))] = (float(p[2]), float(p[3]), float(p[8]))
for D in (5, 6):
    n = D - 2
    X, Y, dM = [], [], []
    print(f"D = {D}")
    print("   e  k  t_dep own  rec      r_th own   rec        M own      rec        |dr|      |dM|")
    for k in (1, 2):
        for e in range(6, 12):
            td, rt = member(D, k, e)
            M = plateau(D, k, e)
            rtd, rrt, rM = REC[(D, k, e)]
            X.append(rt ** (n - 1)); Y.append(M)
            print(f"  {e:2d}  {k}  {td:8.3f} {rtd:8.3f}  {rt:9.6f} {rrt:9.6f}  {M:9.6f} {rM:9.6f}  {abs(rt - rrt):.1e}  {abs(M - rM):.1e}")
            if abs(td - rtd) > 2e-3 or abs(rt - rrt) > 2e-6 or abs(M - rM) > 2e-6:
                fails.append(f"READ D{D} k{k} e{e}")
    for e in range(6, 12):
        dM.append(abs(plateau(D, 1, e) - plateau(D, 2, e)))
    X, Y = np.array(X), np.array(Y)
    c = np.polyfit(X, Y, 2)
    res = float(np.max(np.abs(np.polyval(c, X) - Y)))
    bar = 2 * max(dM)
    ratio = Y / X
    print(f"  quadratic in r_th^{n - 1} over both h: max residual {res:.3e}, bar 2 x max h-difference of M = {bar:.3e}: {'within' if res <= bar else 'beyond'}; "
          f"c = ({c[2]:.5f}, {c[1]:.5f}, {c[0]:.5f}); M / r_th^{n - 1} spread {(ratio.max() - ratio.min()) / ratio.mean():.2e}")
print(f"IND: {len(fails)} reading disagreements (bars t_dep 2e-3, r_th 2e-6, M 2e-6) {fails}; mutation {MUT}")
sys.exit(1 if fails else 0)
