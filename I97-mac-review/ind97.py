#!/usr/bin/env python3
"""The coordinator's independent check of #97 (criteria in README.md, declared before any run).

    python3 ind97.py --raw=<raw root> [--mutate=step|lip20|offset]

Imports only the assembly (assemble, profile, disc) from notes/warp/zero_modes_sectors.py.
"""
import glob, json, os, sys
import numpy as np

o = dict(a.lstrip("-").split("=", 1) for a in sys.argv[1:] if "=" in a)
MUT = o.get("mutate")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.expanduser("~"), "Source", "negative-mass", "notes", "warp"))
argv, sys.argv = sys.argv, sys.argv[:1]
from zero_modes_sectors import assemble, profile, disc    # noqa: E402
sys.argv = argv
TARGET = 1e-3
ok = True


def check(cid, cond, detail):
    global ok
    ok &= bool(cond)
    print(f"{cid} {'PASS' if cond else 'FAIL'}: {detail}", flush=True)


scans = {os.path.basename(f): json.load(open(f)) for f in sorted(glob.glob(os.path.join(o["raw"], "I97-win", "runs", "scan_*.json")))}
key = "scan_s2_m0.5_e-1.json"
if MUT == "step":                                          # lengthen one step 1 % beyond its cone
    r = scans[key]
    t0, s0 = r["rows"][5][0], r["rows"][5][1]
    r["rows"][6][0] = t0 + 1.01 * (s0 - TARGET) / r["lip"] / r["vc"]

bad = []
for name, r in scans.items():
    rows = r["rows"]
    if rows[0][0] != 0.0 or abs(rows[-1][0] - 40.0) > 1e-9:
        bad.append(f"{name}: spans {rows[0][0]} to {rows[-1][0]}")
    if min(x[1] for x in rows) <= TARGET:
        bad.append(f"{name}: s at or below 1e-3")
    for (t0, s0, _), (t1, s1, _) in zip(rows[:-1], rows[1:]):
        if (t1 - t0) * r["vc"] > (s0 - TARGET) / r["lip"] * (1 + 1e-12):
            bad.append(f"{name}: step at v/vc {t0:.4f} outside its cone")
            break
    if abs(min(x[1] for x in rows) - r["smin_min"]) > 0:
        bad.append(f"{name}: least s differs from smin_min")
check("K1", not bad, "; ".join(bad) or f"{len(scans)} scans: 0 to 40 v_c, s > 1e-3, every step inside its cone, least s = smin_min")


def Q_of(sR, m, sgn, t, cache={}):
    if (sR, m) not in cache:
        fp, vc = profile(sR)
        br, nth = disc({}, sR)
        C, Gt = assemble(lambda R, c: -fp(R) * c, m, br, nth)
        cache[(sR, m)] = (C + C.T, Gt, vc)
    A, Gt, vc = cache[(sR, m)]
    v = sgn * t * vc
    return np.eye(A.shape[0]) - v * A + v * v * Gt


def s_dense(sR, m, sgn, t):
    return float(np.sqrt(max(np.linalg.eigvalsh(Q_of(sR, m, sgn, t))[0], 0.0)))


r = scans[key]
rows, vc = r["rows"], r["vc"]
L = r["lip"] / 20 if MUT == "lip20" else r["lip"]
rng = np.random.default_rng(7)
ks = list(rng.choice(np.arange(0, 10), 4, replace=False)) + list(rng.choice(np.arange(10, len(rows) - 1), 4, replace=False))
lines, bad = [], []
for k in sorted(int(x) for x in ks):
    t0, s0, t1 = rows[k][0], rows[k][1], rows[k + 1][0]
    t = t0 + rng.uniform() * (t1 - t0)
    s = s_dense(2.0, 0.5, -1, t)
    bound = s0 - L * (t - t0) * vc
    lines.append(f"v/vc {t:.4f}: s {s:.6f}, bound {bound:.6f}")
    if s < bound - 1e-12 or s <= TARGET:
        bad.append(f"v/vc {t:.4f}")
check("K2", not bad, ("fails at " + ", ".join(bad) + "; " if bad else "") + "; ".join(lines) + (" (mutation lip20)" if MUT == "lip20" else ""))

lines, good = [], True
for name, sR in (("scan_s2_m0.5_e-1.json", 2.0), ("scan_s4_m0.5_e-1.json", 4.0)):
    stored = scans[name]["rows"][-1][1] + (1e-8 if MUT == "offset" else 0.0)
    s = s_dense(sR, 0.5, -1, 40.0)
    good &= abs(s - stored) <= 1e-9
    lines.append(f"sigma R {sR:g}: Mac {s:.12f}, stored {stored:.12f}, diff {s - stored:.1e}")
check("K3", good, "; ".join(lines))
print(f"ind97: {'PASS' if ok else 'FAIL'}" + (f" (mutation {MUT})" if MUT else ""))
sys.exit(0 if ok else 1)
