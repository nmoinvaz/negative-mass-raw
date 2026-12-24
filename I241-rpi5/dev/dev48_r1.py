"""The finer run of every R1 pair marched again with E + (W - S) (see dev47_r1.py): how far each band's residual moves, what R1's
ratios are on the bands that move by < 10 %, M at equal r and min r against the stored run, and the same for one Vp_sign run.
A preview of an option put to the coordinator: nothing of record changes. Imports the worktree's evolve_endstate.py (commit b66c19a)."""
import inspect
import math
import os
import sys

import numba as nb
import numpy as np

sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import evolve_endstate as es          # noqa: E402

es.RAW = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ev = es.ev
source = inspect.getsource(ev.row_step.py_func)
source = source[source.index("def row_step"):]
line = "old[q, i + 1] + new[q, i] - old[q, i] + hh * g[q]"
assert source.count(line) == 2
space = dict(np=np, math=math, _F=ev._F)
exec(source.replace(line, "old[q, i + 1] + (new[q, i] - old[q, i]) + hh * g[q]"), space)
ORIGINAL, REORDERED = ev.row_step, nb.njit(space["row_step"])


def stored(c, h, dA):
    return dict(np.load(f"{es.RAW}/cols/{es.case_name(c, h, dA)}.npz"))


def march(kernel, c, h, dA, kernel_mut=None):
    data = es.case_data(c, h, dA)
    ev.row_step = kernel
    out = es.record(data, float(stored(c, h, dA)["rho_t"]), es.SLICES, es.params(data.mem, kernel_mut))
    ev.row_step = ORIGINAL
    return out


def rule(coarse, fine, again):
    moved = [abs(b2 / b - 1) for b, b2 in zip(fine, again)]
    ratios = [a / b if math.isfinite(a) and math.isfinite(b) and m < 0.1 else None for a, b, m in zip(coarse, fine, moved)]
    kept = [r for r in ratios if r is not None]
    return ("moved " + ", ".join(f"{m:.0%}" for m in moved) + "; ratios kept " + ", ".join("-" if r is None else f"{r:.2f}" for r in ratios)
            + f"; {'pass' if len(kept) >= 2 and min(kept) >= 3.0 else 'FAIL'}")


print(f"evolve_endstate.py sha {es.SHA}")
for c in es.MEMBERS:
    for dA in es.DAS:
        coarse, fine = es.FINE[c]
        st = stored(c, fine, dA)
        out = march(REORDERED, c, fine, dA)
        res = [es.constraint_bands(x, es.SLICES) for x in (stored(c, coarse, dA), st, out)]
        print(f"c = {c:g}, A - A* = {dA:g}, h = {fine:g}: {rule(*res)}")
        worst, med, dr = 0.0, 0.0, 0.0
        for p, q in zip(es.columns(st, es.SLICES), es.columns(out, es.SLICES)):
            ref = es.ref_equal_r(p, q)
            ok = np.isfinite(ref)
            d = np.abs(p.M[ok] / ref[ok] - 1)
            worst, med, dr = max(worst, d.max()), max(med, np.median(d)), max(dr, abs(p.r_min / q.r_min - 1))
        print(f"    against the stored run, three slices: M at equal r max {worst:.1e}, median {med:.1e}; min r {dr:.1e}", flush=True)

c, coarse, fine, dA = -1.5, 0.01, 0.005, 1e-4
a, b, b2 = (es.constraint_bands(march(k, c, h, dA, "Vp_sign"), es.SLICES) for k, h in ((ORIGINAL, coarse), (ORIGINAL, fine), (REORDERED, fine)))
print(f"Vp_sign, c = {c:g}, A - A* = {dA:g}: {rule(a, b, b2)}")
