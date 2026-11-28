#!/usr/bin/env python3
"""ind343: the coordinator's refits of #343's 24 REF readings (criteria in README.md beside this file).

    python3 ind343.py lsq|minimax OUTPUT [--mutate=nor|m0]

OUTPUT is settled_mass_refit24_output.txt of wip/i343-refit-24. The readings are taken from its printed member table; nothing is
imported from the repository. K1: least squares, in-sample, leave-one-out and predicted residuals of the 16 REF fits. K2: the
minimax by Lawson's iteratively reweighted least squares. Exit 1 when a check fails.
"""
import re
import sys

import numpy as np

MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
CMD, OUT = ARGS[0], ARGS[1]
M0 = 0.2231 if MUT == "m0" else 0.223086
ROUTES = dict(B=["B0.025", "B0.05", "B0.1", "B0.125"], delta=["e7", "e9", "e10", "e11", "e12"], W=["W1", "W2", "W3"],
              C=["C1", "C2", "C3"], N=["N1", "N2", "N3"], X=["X1", "X2", "X3"], Y=["Y1", "Y2", "Y3"])
ALL = [n for r in ROUTES.values() for n in r]
RESULTS = []
txt = open(OUT).read()


def check(name, ok, detail):
    RESULTS.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}", flush=True)


blk = txt.split("== the members at eps = 1e-3, reference reading")[1].split("\n\n")[0]
R = {}
for ln in blk.splitlines()[1:]:
    p = ln.split()
    R[p[0]] = tuple(float(x) for x in p[1:5])                       # gamma_1, r_th, rdot_th, M
assert len(R) == 24, len(R)


def arrays(names):
    g = np.array([R[n][0] for n in names])
    r = np.array([R[n][1] for n in names])
    v = np.array([R[n][2] for n in names])
    M = np.array([R[n][3] for n in names])
    return np.column_stack([g, g * g, v]), r, M


def mres(co, names):
    X, r, M = arrays(names)
    pred = (M0 + X @ co) if MUT == "nor" else r * (M0 + X @ co)
    return (M / r if MUT == "nor" else M) - pred


def lsq(names):
    X, r, M = arrays(names)
    y = M / r - M0
    co = np.linalg.lstsq(X, y, rcond=None)[0]
    loo = []
    for k in range(len(names)):
        idx = [j for j in range(len(names)) if j != k]
        ck = np.linalg.lstsq(X[idx], y[idx], rcond=None)[0]
        loo.append(mres(ck, [names[k]])[0])
    return co, np.max(np.abs(mres(co, names))), np.max(np.abs(loo))


def lawson(names, iters=None):
    """Chebyshev (minimax) fit of the M-space residual by Lawson's algorithm: weighted least squares, weights multiplied by |residual|."""
    X, r, M = arrays(names)
    Aw, yw = (X, M / r - M0) if MUT == "nor" else (r[:, None] * X, r * (M / r - M0))
    w = np.full(len(names), 1.0 / len(names))
    best = np.inf
    for _ in range(iters or (1 if MUT == "iters1" else 20000)):
        sw = np.sqrt(w)
        co = np.linalg.lstsq(Aw * sw[:, None], yw * sw, rcond=None)[0]
        e = np.abs(yw - Aw @ co)
        best = min(best, float(e.max()))
        w = w * e
        s = w.sum()
        if s == 0:
            break
        w = w / s
    return best, co


def printed_fit(label):
    m = re.search(rf"^[ \t]+{re.escape(label)}[ \t]+\d+[ \t]+(\S+) (\S+) (\S+)[ \t]+\S+[ \t]+(\S+)[ \t]+(\S+)[ \t]*(.*)$", txt.split("== reading REF:")[1].split("== reading WJ")[0], re.M)
    co = [float(x) for x in m.group(1, 2, 3)]
    pred = dict(re.findall(r"(\w[\w.]*) ([+-][0-9.e+-]+)(?:;|$| )", m.group(6).split("[")[0]))
    return co, float(m.group(4)), float(m.group(5)), {k: float(v) for k, v in pred.items()}


def fits():
    out = []
    for e12 in (True, False):
        base = [n for n in ALL if e12 or n != "e12"]
        tag = "with" if e12 else "noe12"
        out.append((f"ALL.{tag}", base, []))
        out.append((f"X21.{tag}", [n for n in base if n not in ROUTES["X"]], ROUTES["X"]))
        for rt, mem in ROUTES.items():
            fit = [n for n in base if n not in mem]
            out.append((f"LO_{rt}.{tag}", fit, [n for n in mem if e12 or n != "e12"] if rt != "delta" else mem))
    return out


if CMD == "lsq":
    worst_c = worst_r = 0.0
    for label, fit, pred in fits():
        co, ins, loo = lsq(fit)
        pc, pins, ploo, ppred = printed_fit(label)
        dc = max(abs(a - b) for a, b in zip(co, pc))
        dr = max(abs(ins - pins), abs(loo - ploo))
        for n, v in ppred.items():
            co_ = np.linalg.lstsq(arrays(fit)[0], arrays(fit)[2] / arrays(fit)[1] - M0, rcond=None)[0]
            dr = max(dr, abs(mres(co_, [n])[0] - v))
        worst_c, worst_r = max(worst_c, dc), max(worst_r, dr)
        print(f"  {label:<15} n {len(fit)}: coefficients {co[0]:+.5f} {co[1]:+.5f} {co[2]:+.5f} (|d| {dc:.1e}); in-sample {ins:.3e} ({pins:.2e}), LOO {loo:.3e} ({ploo:.2e}); worst residual difference {dr:.1e}")
    check("K1", worst_c <= 3e-5 and worst_r <= 1e-6, f"16 fits: coefficients within {worst_c:.1e} (bar 3e-5), maxima and predicted residuals within {worst_r:.1e} (bar 1e-6)")
elif CMD == "rounding":
    rng = np.random.default_rng(343)
    base = dict(R)
    halfs = (5e-7, 5e-7, None, 5e-9)                     # gamma_1, r_th to 6 decimals, M to 8; rdot by its own digits
    cos = []
    for _ in range(200):
        for n, (g, r, v, M) in base.items():
            hv = 0.5 * 10.0 ** (int(np.floor(np.log10(abs(v)))) - 4)
            R[n] = (g + rng.uniform(-1, 1) * halfs[0], r + rng.uniform(-1, 1) * halfs[1], v + rng.uniform(-1, 1) * hv, M + rng.uniform(-1, 1) * halfs[3])
        cos.append(lsq(ALL)[0])
    R.update(base)
    cos = np.array(cos)
    print(f"  POST HOC: ALL.with coefficients over 200 roundings of the printed readings: spread (max - min) a {np.ptp(cos[:, 0]):.1e}, b {np.ptp(cos[:, 1]):.1e}, c {np.ptp(cos[:, 2]):.1e}; sd {cos.std(axis=0)}")
    sys.exit(0)
elif CMD == "minimax":
    want = {("ALL", True): 7.003e-05, ("X21", True): 4.211e-05, ("ALL", False): 5.066e-05, ("X21", False): 3.421e-05}
    worst = 0.0
    for (s, e12), pv in want.items():
        base = [n for n in ALL if e12 or n != "e12"]
        names = base if s == "ALL" else [n for n in base if n not in ROUTES["X"]]
        t, co = lawson(names)
        worst = max(worst, abs(t - pv))
        print(f"  {s} {'with' if e12 else 'noe12'} n {len(names)}: Lawson minimax {t:.4e} at ({co[0]:+.5f}, {co[1]:+.5f}, {co[2]:+.5f}); printed {pv:.3e}; difference {t - pv:+.1e}")
    check("K2", worst <= 1e-6, f"largest difference {worst:.1e} (bar 1e-6)")
bad = [n for n, ok in RESULTS if not ok]
print(f"\n{len(RESULTS)} criteria, {len(RESULTS) - len(bad)} pass; failed: {bad}; mutation {MUT}", flush=True)
sys.exit(1 if bad else 0)
