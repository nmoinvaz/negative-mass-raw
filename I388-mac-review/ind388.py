#!/usr/bin/env python3
"""Own reading of #388's and #284's stored loci (README.md). Imports nothing from the repository."""
import os, sys
import numpy as np
RAW = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
REC_V = {0.01: (1.5437e-3, 1.5561e-3, 1.5578e-3, 1.5521e-3), 0.005: (1.5439e-3, 1.5564e-3, 1.5580e-3, 1.5542e-3)}
REC_R = {0.005: (1.03434, 1.04192, 1.04953, 1.05714)}
TS = (40.0, 45.0, 50.0, 55.0)
fails = []
for h in (0.01, 0.005):
    L2 = np.load(f"{RAW}/I388-mac/runs/h{h:g}/grid/read/locus.npz")
    L1 = np.load(f"{RAW}/I284-mac/runs/h{h:g}/c0/read_grid/locus.npz")
    t, tau, r, odd = L2["t"], L2["tau"], L2["r"], np.abs(L2["odd"])
    x = t if MUT == "tau_t" else tau
    vs, rs = [], []
    for T in TS:
        w = np.abs(t - T) <= 1.0
        c = np.polyfit(x[w] - np.interp(T, t, x), r[w], 2)
        vs.append(float(c[1])); rs.append(float(np.interp(T, t, r)))
    k = np.argmax(odd >= 3e-4) if (odd >= 3e-4).any() else None
    end = float(t[k]) if k is not None else None
    m = t <= 36.0
    d = float(np.max(np.abs(r[m] - np.interp(t[m], L1["t"], L1["r"]))))
    s1 = all(abs(a - b) <= 2e-6 for a, b in zip(vs, REC_V[h]))
    s2 = all(abs(a - b) <= 1e-5 for a, b in zip(rs, REC_R[h])) if h in REC_R else True
    s3 = d <= 1e-5
    print(f"h = {h:g}: speed " + ", ".join(f"{v:.4e}" for v in vs) + f" (record " + ", ".join(f"{v:.4e}" for v in REC_V[h]) + f"): S1 {'pass' if s1 else 'FAIL'}; "
          f"r_th " + ", ".join(f"{v:.5f}" for v in rs) + f": S2 {'pass' if s2 else 'FAIL'}; max |r2 - r1| on t <= 36: {d:.2e}: S3 {'pass' if s3 else 'FAIL'}; "
          f"|odd| = 3e-4 at t = {end}; last t {t[-1]:.2f}, |odd| there {odd[-1]:.2e}", flush=True)
    fails += [f"S1 {h:g}"] * (not s1) + [f"S2 {h:g}"] * (not s2) + [f"S3 {h:g}"] * (not s3)
print(f"failed {fails}; mutation {MUT}")
sys.exit(1 if fails else 0)
