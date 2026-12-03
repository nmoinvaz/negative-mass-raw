"""Diagnose the LU-phase noise of det M(s): at K contour points of a logged count (csv), the phase of det M from
the identity-order LU and from NP random row/column permutations, with and without a positive real row and column
equilibration (which leaves the phase unchanged). usage: diag_lucheck.py <case> <N> <L> <csv> <K> <NP>"""
import sys, os, numpy as np
sys.path.insert(0, os.path.expanduser('~/Source/negative-mass-i528/phase2/nonradial'))
import indep_polar501 as ip
import indep_polar501_count as cc

case, N, L, csv, K, NP = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4], int(sys.argv[5]), int(sys.argv[6])
rows = [l.strip().split(',') for l in open(csv)][1:]
pts = [complex(float(r[1]), float(r[2])) for r in rows]
rng = np.random.default_rng(3)
pick = rng.choice(len(pts), size=min(K, len(pts)), replace=False)
bg = ip.load_bg(case)
P = ip.Problem(bg, ell=2, N=N, L=L, rfar=2000.0, mutate=None, drop=(3, 5, 1))

def equil(M):
    r = np.abs(M).max(axis=1); r[r == 0] = 1.0
    M1 = M / r[:, None]
    c = np.abs(M1).max(axis=0); c[c == 0] = 1.0
    return M1 / c[None, :], r, c

rp = np.random.default_rng(11)
for i in pick:
    s = pts[i]
    M = P.assemble(s)
    n = M.shape[0]
    ref, _ = cc.det_phasor(M.copy())
    out = {}
    for tag, MM in (('raw', M), ('eq', equil(M)[0])):
        ref_t, _ = cc.det_phasor(MM.copy())
        d = []
        for k in range(NP):
            p, q = rp.permutation(n), rp.permutation(n)
            sg = cc.perm_parity(p) * cc.perm_parity(q)
            ph, _ = cc.det_phasor(MM[p][:, q].copy())
            d.append(abs(cc.dphi(ref_t, sg * ph)))
        out[tag] = (max(d), cc.dphi(ref, ref_t))
    r = np.abs(M).max(axis=1); c = np.abs(M).max(axis=0)
    print(f"s={s.real:+.4e}{s.imag:+.6f}i  raw: max perm dev {out['raw'][0]:.2e}  eq: max perm dev {out['eq'][0]:.2e}  "
          f"phase(eq)-phase(raw) {out['eq'][1]:+.2e}  row-norm ratio {r.max()/r.min():.1e} col {c.max()/c.min():.1e}", flush=True)
