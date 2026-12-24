"""Why R1 fails at the finest h. Reads the stored runs of record; changes nothing in the repository or in cols/.

1. R1's ratios per x- band: the two finest h (every A - A*), and h = 0.02 -> 0.01 (A - A* = 1e-4).
2. The residual's signature per band: median, and the share of adjacent nodes where it changes sign.
3. A second march with E + (W - S) in place of E + W - S (the same arithmetic in exact numbers), patched in memory: R1's medians,
   M at equal r, min r, and M at equal (x+, x-).
4. The Vp_sign mutation on the candidate pairs.

Imports the worktree's evolve_endstate.py by path (commit b66c19a). Writes dev47_r1/reord_*.npz beside this file."""
import inspect
import math
import os
import sys

import numba as nb
import numpy as np

sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import evolve_endstate as es          # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
es.RAW = os.path.dirname(HERE)
ev = es.ev


def stored(c, h, dA):
    return dict(np.load(f"{es.RAW}/cols/{es.case_name(c, h, dA)}.npz"))


def bands(c, h, dA):
    return es.constraint_bands(stored(c, h, dA), es.SLICES)


def nums(v, fmt="{:.2f}"):
    return ", ".join(fmt.format(x) for x in v)


print(f"evolve_endstate.py sha {es.SHA}; x- bands {es.BANDS}\n")
print("1. R1's ratio (coarser residual / finer residual) per band; R1 asks >= 3")
low = 0
for c in es.MEMBERS:
    for dA in es.DAS:
        r = [a / b for a, b in zip(*(bands(c, h, dA) for h in es.FINE[c]))]
        low += sum(v < 3 for v in r)
        print(f"  finest   c = {c:g}, A - A* = {dA:g}, h = {es.FINE[c][0]:g} -> {es.FINE[c][1]:g}: {nums(r)}")
print(f"  {low} of 24 below 3")
for c in es.MEMBERS:
    r = [a / b for a, b in zip(bands(c, 0.02, 1e-4), bands(c, 0.01, 1e-4))]
    print(f"  coarser  c = {c:g}, A - A* = 0.0001, h = 0.02 -> 0.01: {nums(r)}")

print("\n2. median relative residual and share of adjacent nodes with a sign change, per band, A - A* = 1e-05, three slices")
for c, hs in ((-1.5, (0.01, 0.005)), (-1.0, (0.01, 0.005, 0.0025))):
    for h in hs:
        out = stored(c, h, 1e-5)
        by = {round(float(w), 4): n for n, w in enumerate(out["want"])}
        flips = [[] for _ in es.BANDS]
        for w in es.SLICES:
            r, f, p = out["nodes"][by[round(w, 4)]]
            fm, rm, pm = ((a[2:] - a[:-2]) / (2 * h) for a in (f, r, p))
            res = (r[2:] - 2 * r[1:-1] + r[:-2]) / h ** 2 + fm * rm - 0.5 * r[1:-1] * pm ** 2
            xm = np.arange(1, len(r) - 1) * h
            for k, (a, b) in enumerate(es.BANDS):
                s = np.sign(res[(xm >= a) & (xm < b) & np.isfinite(res)])
                flips[k].extend(s[1:] != s[:-1])
        print(f"  c = {c:g}, h = {h:g}: residual {nums(bands(c, h, 1e-5), '{:.1e}')}; sign changes "
              + ", ".join(f"{np.mean(v):.0%}" for v in flips))

print("\n3. two operation orders, A - A* = 1e-05")
source = inspect.getsource(ev.row_step.py_func)
source = source[source.index("def row_step"):]
line = "old[q, i + 1] + new[q, i] - old[q, i] + hh * g[q]"
assert source.count(line) == 2
space = dict(np=np, math=math, _F=ev._F)
exec(source.replace(line, "old[q, i + 1] + (new[q, i] - old[q, i]) + hh * g[q]"), space)
ORIGINAL, REORDERED = ev.row_step, nb.njit(space["row_step"])
os.makedirs(os.path.join(HERE, "dev47_r1"), exist_ok=True)
for c, h in ((-1.5, 0.005), (-1.0, 0.005), (-1.0, 0.0025)):
    name = es.case_name(c, h, 1e-5)
    st = stored(c, h, 1e-5)
    data = es.case_data(c, h, 1e-5)
    runs = []
    for kernel in (ORIGINAL, REORDERED):
        ev.row_step = kernel
        runs.append(es.record(data, float(st["rho_t"]), es.RECORD, es.params(data.mem)))
    ev.row_step = ORIGINAL
    np.savez_compressed(os.path.join(HERE, "dev47_r1", f"reord_{name}.npz"), **runs[1])
    same = all(np.array_equal(runs[0][k], st[k], equal_nan=True) for k in ("nodes", "cols"))
    print(f"  {name}: the original order equals the stored run bit for bit: {same}")
    for tag, out in zip(("original ", "reordered"), runs):
        print(f"    R1 medians, {tag}: {nums(es.constraint_bands(out, es.SLICES), '{:.1e}')}")
    for x, p, q in zip(es.SLICES, es.columns(st, es.SLICES), es.columns(runs[1], es.SLICES)):
        ref = es.ref_equal_r(p, q)
        ok = np.isfinite(ref)
        d = np.abs(p.M[ok] / ref[ok] - 1)
        n = min(len(p.M), len(q.M))
        coord = np.abs(q.M[:n] / p.M[:n] - 1)
        print(f"    x+ = {x:g}: M at equal r max {d.max():.1e}, median {np.median(d):.1e} ({ok.sum()} cells); min r {p.r_min / q.r_min - 1:+.1e}; "
              f"M at equal (x+, x-) max {coord.max():.1e}")
    sys.stdout.flush()

print("\n4. Vp_sign, A - A* = 1e-4: ratio per band (nan: the mutated run has no cells there) and the finer residual")
for c, pair in ((-1.5, (0.02, 0.01)), (-1.0, (0.02, 0.01)), (-1.5, (0.01, 0.005))):
    med = []
    for h in pair:
        data = es.case_data(c, h, 1e-4)
        out = es.record(data, float(stored(c, h, 1e-4)["rho_t"]), es.SLICES, es.params(data.mem, "Vp_sign"))
        med.append(es.constraint_bands(out, es.SLICES))
    print(f"  c = {c:g}, h = {pair[0]:g} -> {pair[1]:g}: ratios {nums([a / b for a, b in zip(*med)])}; finer {nums(med[1], '{:.1e}')}", flush=True)
