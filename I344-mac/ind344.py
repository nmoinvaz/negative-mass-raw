#!/usr/bin/env python3
"""ind344: the settled-mass refit at departure eps below 1e-3, over the fifteen and the fourteen, read by code that shares nothing with the repository.

    python3 ind344.py OUTPUT --eps=E1,E2,... [--mutate=no-sub|one-eps]

OUTPUT is the analyze output of settled_mass_eps_below.py (its REF-V3 rows are compared). The reader is that of I323-mac-review/ind323.py (the coordinator's, from I317-mac-review/ind317.py),
unchanged: linear interpolation of |odd|/r for the departure, rows interpolated linearly, the speed from a quadratic fit of the pair's mean r against tau in a +-0.5 window, B0's reading subtracted (V3).
Imports nothing from the repository. Exit 1 when a check fails.
"""
import json
import math
import os
import re
import sys

import numpy as np

MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
EPSL = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--eps=")), None)
OUT = [a for a in sys.argv[1:] if not a.startswith("--")][0]
RAW = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M0 = 0.223086
BAR = 5e-6                                   # declared in the raw README (the readers agreed to <= 9.5e-7 at eps = 1e-3 .. 1e-2, printed to three digits)
RESULTS = []


def check(name, ok, detail):
    RESULTS.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}", flush=True)


def pair(loc):
    sa, sb = loc["s_a"].tolist(), loc["s_b"].tolist()
    ia, ib = {s: i for i, s in enumerate(sa)}, {s: i for i, s in enumerate(sb)}
    com = sorted(set(sa) & set(sb))
    A = np.array([ia[s] for s in com]); B = np.array([ib[s] for s in com])
    t = 0.5 * (loc["t_a"][A] + loc["t_b"][B])
    tau = 0.5 * (loc["tau_a"][A] + loc["tau_b"][B])
    r = 0.5 * (loc["r_a"][A] + loc["r_b"][B])
    q = np.abs(loc["r_b"][B] - loc["r_a"][A]) / (loc["r_a"][A] + loc["r_b"][B])
    return t, tau, r, q


def read(d, eps):
    loc = np.load(os.path.join(d, "member", "locus.npz"))
    rows = json.load(open(os.path.join(d, "member", "member.json")))["rows"]
    t, tau, r, q = pair(loc)
    td = float("nan")
    for k in range(len(t)):
        if t[k] >= 6.0 and q[k] >= eps:
            td = float(t[k]) if (k == 0 or t[k - 1] < 6.0) else float(t[k - 1] + (eps - q[k - 1]) / (q[k] - q[k - 1]) * (t[k] - t[k - 1]))
            break
    for r0, r1 in zip(rows, rows[1:]):
        if r0["t"] <= td <= r1["t"]:
            w = (td - r0["t"]) / (r1["t"] - r0["t"])
            rth = r0["r_th"] + w * (r1["r_th"] - r0["r_th"])
            s = r0["s_m"] + w * (r1["s_m"] - r0["s_m"])
            break
    else:
        raise RuntimeError(f"{d}: departure {td} outside the rows")
    g1 = s / math.sqrt(1 - s * s)
    tau_d = float(np.interp(td, t, tau))
    sel = np.abs(tau - tau_d) <= 0.5
    c2, c1, _ = np.polyfit(tau[sel] - tau_d, r[sel], 2)
    z = np.load(os.path.join(d, "chain", "series.npz"))
    M = float(z["M"][z["xp"] >= z["xp"].max() - 1.0].mean())
    return dict(g1=g1, rth=rth, rdot=float(c1), M=M, td=td)


P = lambda *a: os.path.join(RAW, *a)  # noqa: E731
TRAIN = {f"B{B:g}": P("I266-mac", "runs", f"G_B{B:g}", "h0.005") for B in (0.025, 0.05, 0.1, 0.125)}
TRAIN.update({f"e{e}": P("I267-mac", "runs", "G_B0.1", "h0.005", f"e{e}") for e in (7, 9, 10, 11, 12)})
TRAIN.update({k: P("I283-mac", "runs", f, "h0.005") for k, f in {"W1": "R_B0.07905_xc3_w1", "W2": "R_B0.1543_xc3_w1", "W3": "R_B0.1909_xc3_w1",
              "C1": "R_B0.0393_xc4_w0.5", "C2": "R_B0.07726_xc4_w0.5", "C3": "R_B0.09576_xc4_w0.5"}.items()})
HELD = {k: P("I295-mac", "runs", f, "h0.005") for k, f in {"N1": "R_B0.05648_xc3.5_w0.75", "N2": "R_B0.1101_xc3.5_w0.75", "N3": "R_B0.136_xc3.5_w0.75"}.items()}
HELD.update({k: P("I305-mac", "runs", f, "h0.005") for k, f in {"X1": "R_B0.09112_xc4_w1.5", "X2": "R_B0.1695_xc4_w1.5", "X3": "R_B0.2044_xc4_w1.5"}.items()})
HELD.update({k: P("I313-mac", "runs", f, "h0.005") for k, f in {"Y1": "R_B0.0394_xc5_w0.7", "Y2": "R_B0.0768_xc5_w0.7", "Y3": "R_B0.09431_xc5_w0.7"}.items()})
ORDER = ["N1", "N2", "N3", "X1", "X2", "X3", "Y1", "Y2", "Y3"]

# my output's REF-V3 rows: eps -> fit -> dict(name -> residual), e12 under the fourteen
MINE = {}
for ln in open(OUT):
    if "|" not in ln:
        continue
    parts = ln.split("|")
    head = parts[0].split()
    if len(head) == 8 and head[1] in ("15", "14") and head[2] == "REF-V3":
        try:
            eps = float(head[0])
        except ValueError:
            continue
        vals = [float(x) for p_ in parts[1:4] for x in p_.split()]
        MINE.setdefault(eps, {})[head[1]] = dict(zip(ORDER, vals), e12=float(parts[4].split()[0]))


def run(eps, keys):
    ee = 1e-3 if MUT == "one-eps" else eps
    ref = read(P("I266-mac", "runs", "G_B0", "h0.005"), ee)
    dr, dv = (0.0, 0.0) if MUT == "no-sub" else (ref["rth"] - 1.0, ref["rdot"])
    R = {k: read(d, ee) for k, d in {**{k: TRAIN[k] for k in set(keys) | {"e12"}}, **HELD}.items()}
    for v in R.values():
        v["rth"] -= dr; v["rdot"] -= dv
    X = np.array([[R[k]["g1"], R[k]["g1"] ** 2, R[k]["rdot"]] for k in keys])
    Y = np.array([R[k]["M"] / R[k]["rth"] - M0 for k in keys])
    co = np.linalg.lstsq(X, Y, rcond=None)[0]
    f = lambda k: R[k]["M"] - R[k]["rth"] * (M0 + co[0] * R[k]["g1"] + co[1] * R[k]["g1"] ** 2 + co[2] * R[k]["rdot"])  # noqa: E731
    out = {k: f(k) for k in HELD}
    out["e12"] = f("e12")
    return out, ref["td"]


k15 = list(TRAIN)
k14 = [k for k in TRAIN if k != "e12"]
epsl = [float(x) for x in EPSL.split(",")]
worst = {"15": 0.0, "14": 0.0}
worst_e12 = 0.0
for e in epsl:
    key = min(MINE, key=lambda x: abs(x - e))
    assert abs(key - e) <= 1e-9 * e + 1e-12, f"eps {e} not in {OUT}"
    for fk, ks in (("15", k15), ("14", k14)):
        rr, td = run(e, ks)
        d = max(abs(rr[k] - MINE[key][fk][k]) for k in ORDER)
        worst[fk] = max(worst[fk], d)
        if fk == "14":
            de = abs(rr["e12"] - MINE[key]["14"]["e12"])
            worst_e12 = max(worst_e12, de)
        print(f"  eps {e:g} (B0 t_dep {td:.3f}) fit {fk}: N " + ", ".join(f"{rr[k]:+.2e}" for k in ORDER[:3]) + "; X " + ", ".join(f"{rr[k]:+.2e}" for k in ORDER[3:6]) + "; Y " + ", ".join(f"{rr[k]:+.2e}" for k in ORDER[6:])
              + f"; e12 {rr['e12']:+.2e}; max |ind - mine| {d:.2e}")
check("K1", worst["15"] <= BAR, f"fifteen, V3: N1-N3, X1-X3, Y1-Y3 against the REF-V3 rows of the output at eps {epsl}, worst {worst['15']:.2e} (bar {BAR:g})")
check("K2", worst["14"] <= BAR, f"fourteen, V3: the nine against the REF-V3 rows of the output, worst {worst['14']:.2e} (bar {BAR:g})")
check("K3", worst_e12 <= BAR, f"fourteen, V3: e12's residual against the output's, worst {worst_e12:.2e} (bar {BAR:g})")
bad = [nm for nm, ok in RESULTS if not ok]
print(f"\n{len(RESULTS)} criteria, {len(RESULTS) - len(bad)} pass; failed: {bad}; mutation {MUT}", flush=True)
sys.exit(1 if bad else 0)
