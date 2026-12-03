#!/usr/bin/env python3
"""D8 (README Addendum 5): conditioning of M(s) and finite-difference noise of Newton's dM/ds versus L, l = 3 mini star.
usage: diag_cond.py <log> L1:N1 L2:N2 ...   (log never overwritten; s = 0.1332 i)"""
import sys, os, time, numpy as np, scipy.linalg as sla
sys.path.insert(0, os.path.expanduser('~/Source/negative-mass-i528/phase2/nonradial'))
import indep_polar501 as ip
import indep_polar501_count as cc

log = sys.argv[1]
if os.path.exists(log):
    sys.exit(f"{log} exists, not overwriting")
s = 0.1332j
bg = ip.load_bg('mini')
with open(log, 'w') as out:
    for cell in sys.argv[2:]:
        L, N = (float(v) for v in cell.split(':')); N = int(N)
        t0 = time.time()
        P = ip.Problem(bg, ell=3, N=N, L=L, rfar=2000.0, mutate=None, drop=(3, 5, 1))
        M = P.assemble(s)
        _, sv, Vh = sla.svd(M)
        z = Vh[-1].conj()
        sve = sla.svdvals(cc.equilibrate(M))
        h = 1e-6 * max(abs(s), 1e-3)
        mp = lambda hh: (P.assemble(s + hh) - P.assemble(s - hh)) / (2 * hh)
        a, b = mp(h) @ z, mp(100 * h) @ z
        rd = np.linalg.norm(a - b) / np.linalg.norm(b)
        line = (f"D8 L={L:g} N={N} n={M.shape[0]}: raw sigma_n/sigma_1 {sv[-1] / sv[0]:.2e} sigma_(n-1)/sigma_1 {sv[-2] / sv[0]:.2e} "
                f"| eq sigma_n/sigma_1 {sve[-1] / sve[0]:.2e} sigma_(n-1)/sigma_1 {sve[-2] / sve[0]:.2e} | rd {rd:.2e} [{time.time() - t0:.0f}s]")
        print(line, flush=True); out.write(line + '\n'); out.flush()
