#!/usr/bin/env python3
"""Own reading of #400's stored corner-2 members and #402's blind test (README.md). Imports nothing from the repository.
t_dep and r_th by an own crossing of |odd| = 1e-3 r in pair.npz; the plateau as the mean of M over the last 1.0 in x+ of series.npz
(#41's definition, own code); gamma_1 and the speed at departure from member.json (#400's reader: shared). The frozen relation of
#267: M = r_th (M0 + a g1 + b g1^2 + c rdot), (a, b, c) = (0.2300, 0.272, 0.78), M0 = 0.223086, as #402 declares it."""
import json, os, sys
import numpy as np
RAW = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "I400-mac", "runs")
MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
A, B_, C, M0 = 0.2300, 0.272, 0.78, 0.223086
PRED = json.load(open(os.path.join(os.path.dirname(RAW), "blind", "prediction.json")))
fails, rows = [], []
for h in (0.01, 0.005):
    for T in (38, 42, 46, 50, 54):
        d = f"{RAW}/h{h:g}/t{T}"
        m = json.load(open(f"{d}/member.json"))
        P = np.load(f"{d}/pair.npz"); S = np.load(f"{d}/series.npz")
        t, r, odd = P["t"], P["r"], np.abs(P["odd"])
        k = int(np.argmax(odd >= 1e-3 * r))
        f = (1e-3 * r[k - 1] - odd[k - 1]) / ((odd[k] - 1e-3 * r[k]) + (1e-3 * r[k - 1] - odd[k - 1]))
        tdep = t[k - 1] + f * (t[k] - t[k - 1]); rth = r[k - 1] + f * (r[k] - r[k - 1])
        v, M = S["xp"], S["M"]
        plat = float(M[v > v[-1] - (0.5 if MUT == "short_window" else 1.0)].mean())
        g1, sp = m["g1"], m["speed"]
        pred = rth * (M0 + A * g1 + B_ * g1 ** 2 + C * sp)
        res = plat - pred
        ok_read = abs(tdep - m["t_dep"]) <= 2e-3 and abs(rth - m["r_th"]) <= 2e-6 and abs(plat - m["plat1"]) <= 1e-9
        rows.append((h, T, tdep, m["t_dep"], rth, m["r_th"], plat, m["plat1"], res))
        print(f"h {h:<6g} t_dep {T}: own {tdep:.4f} (rec {m['t_dep']:.4f}), r_th {rth:.6f} (rec {m['r_th']:.6f}), plateau {plat:.6f} (rec {m['plat1']:.6f}); "
              f"M - relation {res:+.2e} ({'beyond' if abs(res) > 6e-5 else 'within'} 6e-5): READ {'pass' if ok_read else 'FAIL'}")
        fails += [f"READ h{h:g} t{T}"] * (not ok_read)
print(f"failed {fails}; mutation {MUT}")
sys.exit(1 if fails else 0)
