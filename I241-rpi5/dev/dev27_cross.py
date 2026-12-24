import sys, math, time
sys.argv = ["x", "--raw=/tmp/claude-1000/s/843924826223/scratchpad/dev2/raw"]
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import numpy as np
import evolve_endstate as es
ev, ep, SQ2 = es.ev, es.ep, es.SQ2
c, mem = -1.5, ep.Member(-1.5)

def on_grid(a, hs, h, n):
    x = np.arange(n) * h
    xs = np.arange(a.shape[1]) * hs
    assert xs[-1] >= x[-1] - 1e-9
    return np.array([np.interp(x, xs, row) for row in a])

def diag(h, h_data, dA=1e-4):
    t0 = time.time()
    dR, dL = es.delta(c, h_data, own=True)
    N = int(round(50.0 / h))
    A = es.a_star(c, h) + dA
    with es.as217():
        d = ev.mode_rays(mem, es.RC, N, h, A, on_grid(dR, h_data, h, N + 1), on_grid(dL, h_data, h, N + 1))
        r = ev.evolve_dep(d, ev.params(mem), ev.Static(mem, es.RC, N, h), stop=False, record=True, tend=41.0)
    rec = r["rec"]
    out = []
    for t in (10, 20, 30, 40):
        jj = int(t * SQ2 / (2 * h))
        out.append(f"t={t}: r {rec['r'][jj]:.3f} M {rec['M'][jj]:.4f}")
    print(f"grid h = {h:g}, delta-hat from h = {h_data:g}:  " + "; ".join(out) + f"   ({time.time() - t0:.0f} s)", flush=True)

for h, hd in [(0.02, 0.02), (0.01, 0.01), (0.005, 0.005), (0.01, 0.02), (0.02, 0.01), (0.01, 0.005), (0.005, 0.01)]:
    diag(h, hd)
