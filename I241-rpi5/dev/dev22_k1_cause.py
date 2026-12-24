"""K1's difference: which ray and which nodes, and whether it goes away when our x- ray ends where #217's does."""
import math, sys
sys.argv = ["x", "--raw=/tmp/claude-1000/s/843924826223/scratchpad/dev2/raw"]
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import numpy as np
import evolve_endstate as es

ev, RC = es.ev, es.RC
for c in es.MEMBERS:
    for h in (0.02, 0.01):
        n = int(round(25.0 / h)) + 1
        ours, own = es.delta(c, h), es.delta(c, h, own=True)
        dd = [float(np.abs(x[:, :n] - y[:, :n]).max()) for x, y in zip(ours, own)]
        data = es.case_data(c, h, 1e-4)
        mem = data.mem
        R0, L, k = data.rays(mem.rh)
        ref = es.rays217(mem, c, h, data.amp)
        print(f"c = {c:g}, h = {h:g}: delta-hat on x <= 25 differs by dR {dd[0]:.1e}, dL {dd[1]:.1e}")
        for name, a, b in (("x+ ray", R0[:, :n], ref.Sp[:, :n]), ("x- ray", L[:, :n], ref.Sm[:, :n])):
            idx = np.where((a != b).any(axis=0))[0]
            comp = [int((a[q] != b[q]).sum()) for q in range(3)]
            print(f"    {name}: nodes that differ {len(idx)} (r, f, phi: {comp})" + (f", x in [{idx[0] * h:.3f}, {idx[-1] * h:.3f}]" if len(idx) else ""))
        # the member's x- ray alone, ending at 25 (ours) against ending at 50 (#217's)
        a = ev.tortoise_rho(mem, RC, -(np.arange(n) * h) / es.SQ2)
        b = ev.tortoise_rho(mem, RC, -(np.arange(int(round(50.0 / h)) + 1) * h) / es.SQ2)
        for name, x, y in zip(("rho", "drho", "f"), a, b):
            idx = np.where(x != y[:n])[0]
            print(f"    member x- ray, {name}: {len(idx)} differ" + (f", x in [{idx[0] * h:.3f}, {idx[-1] * h:.3f}], max {np.abs(x - y[:n]).max():.1e}" if len(idx) else ""))
        # the same data with our x- ray ending at #217's end
        long = es.Data(mem, h, data.Np, int(round(50.0 / h)), data.amp, es.delta(c, h))
        R1, L1, _ = long.rays(mem.rh)
        nd = int((R1[:, :n] != ref.Sp[:, :n]).sum() + (L1[:, :n] != ref.Sm[:, :n]).sum())
        print(f"    with our x- ray ending at 50: {nd} values differ")
