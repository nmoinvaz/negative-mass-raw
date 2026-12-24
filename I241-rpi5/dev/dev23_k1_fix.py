"""Experiment, not the script's method: my run rays also solved to RAY_END. K1's comparison, data and every row, and the same with `shift`."""
import math, sys
sys.argv = ["x", "--raw=/tmp/claude-1000/s/843924826223/scratchpad/dev2/raw"]
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import numpy as np
import evolve_endstate as es

ev = es.ev
for c in es.MEMBERS:
    for h in (0.02, 0.01):
        ev.tortoise_rho = es.fixed_end
        data = es.case_data(c, h, 1e-4)
        ev.tortoise_rho = es._tortoise
        mem = data.mem
        ref = es.rays217(mem, c, h, data.amp)          # #217's side, unwrapped
        n = int(round(25.0 / h)) + 1
        for label, rho_t in (("fixed end", mem.rh), ("fixed end, shift", mem.rh - 1e-12)):
            R0, L, k = data.rays(rho_t)
            nd = int((R0[:, :n] != ref.Sp[:, :n]).sum() + (L[:, :n] != ref.Sm[:, :n]).sum())
            bad, big = 0, np.zeros(3)
            for (j, row, new, dead, dnew, icut), (j7, o7, new7, do7, dnew7) in zip(es.sweep(R0[:, :n], L, h, es.params(mem)), ev.rows_iter(ref, ev.params(mem))):
                live = (dnew[:n] == 0) & (dnew7[:n] == 0)
                bad += int((new[:, live] != new7[:, :n][:, live]).sum() + (dnew[:n] != dnew7[:n]).sum())
                big = np.maximum(big, np.abs(new[:, live] - new7[:, :n][:, live]).max(axis=1))
            print(f"c = {c:g}, h = {h:g}, {label}: data {nd} values differ, rows {bad} differ (max r, f, phi {big[0]:.1e}, {big[1]:.1e}, {big[2]:.1e}), "
                  f"last row x- = {j * h:g}", flush=True)
