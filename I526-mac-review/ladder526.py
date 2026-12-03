#!/usr/bin/env python3
"""θ and h ladder of s_min for σR = 2, m = 1/2, -v at v/v_c = 10, 40 (criteria in README.md).  python3 ladder526.py [--mutate=offset]"""
import json, os, sys, time
import numpy as np, scipy.linalg as sla
from scipy.sparse.linalg import eigsh
MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass/notes/warp"))
argv, sys.argv = sys.argv, sys.argv[:1]
from zero_modes_sectors import assemble, profile, disc    # noqa: E402
sys.argv = argv
STORED = {(0.1, 24): 0.12011257398, (0.1, 32): None}
raw = os.path.expanduser("~/Source/negative-mass-raw/I526-win")
for sub, key in (("runs100", (0.1, 24)), ("res_nth", (0.1, 32))):
    r = json.load(open(os.path.join(raw, sub, "scan_s2_m0.5_e-1.json")))
    STORED[key] = next(s for t, s, _ in r["rows"] if abs(t - 40.0) < 1e-9)
fp, vc = profile(2.0)
rng = np.random.default_rng(526)
out, ok = [], True
J = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ladder526.json")
if MUT and os.path.exists(J):                                # the mutation reads the plain run's values
    out = json.load(open(J))
for h, nth in (() if out else ((0.1, 24), (0.1, 32), (0.1, 48), (0.05, 32))):
    br, nth_ = disc({"h": h, "nth": nth}, 2.0)
    t0 = time.time()
    C, Gt = assemble(lambda R, c: -fp(R) * c, 0.5, br, nth_)
    A, n = C + C.T, C.shape[0]
    for t in (10.0, 40.0):
        v = -t * vc
        Q = np.eye(n) - v * A + v * v * Gt
        w = eigsh(Q, k=3, which="SA", v0=rng.standard_normal(n), tol=1e-12, maxiter=50000, return_eigenvectors=False)
        s = float(np.sqrt(max(min(w), 0.0)))
        d = float(np.sqrt(max(sla.eigvalsh(Q, subset_by_index=[0, 0])[0], 0.0))) if n <= 7000 else None
        out.append(dict(h=h, nth=nth, n=n, t=t, s=s, dense=d))
        print(f"h {h:g} nth {nth} n {n} v/vc {t:g}: s {s:.9f}" + (f"  dense {d:.9f} (|diff| {abs(s - d):.1e})" if d is not None else "") + f"  ({time.time() - t0:.0f} s)", flush=True)
if not MUT:
    json.dump(out, open(J, "w"), indent=1)
get = {(r["h"], r["nth"], r["t"]): r["s"] for r in out}
for key, ref in STORED.items():
    ref2 = ref + (1e-8 if MUT == "offset" else 0.0)
    got = get[(key[0], key[1], 40.0)]
    good = abs(got - ref2) <= 1e-9
    ok &= good
    print(f"RC1 (h {key[0]:g}, nth {key[1]}) at 40 v_c: Mac {got:.12f} laptop {ref2:.12f} |diff| {abs(got - ref2):.1e}: {'PASS' if good else 'FAIL'}")
for t in (10.0, 40.0):
    a, b, c = get[(0.1, 24, t)], get[(0.1, 32, t)], get[(0.1, 48, t)]
    print(f"READ v/vc {t:g}: nth 24 {a:.6f}, 32 {b:.6f}, 48 {c:.6f}; |32-24| {abs(b - a):.2e}, |48-32| {abs(c - b):.2e}; h 0.05 at nth 32 {get[(0.05, 32, t)]:.6f} ({get[(0.05, 32, t)] - b:+.2e})")
print(f"ladder526: {'PASS' if ok else 'FAIL'}" + (f" (mutation {MUT})" if MUT else ""))
sys.exit(0 if ok else 1)
