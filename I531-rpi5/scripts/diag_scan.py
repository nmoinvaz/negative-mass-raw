"""
#531 development diagnostic: the smallest two singular values of the equilibrated M(s) along lines through a reference
zero, at one (L, N), l = 3, mini star.  If sigma_min(s) ~ slope * |s - s*| with slope far below sigma_(n-1), the zero is
flat in s and a Newton solve of the bordered system cannot place it better than (noise floor of sigma_min) / slope.

usage: python diag_scan.py --N 631 --L 70 [--ell 3] [--s RE,IM] [--im "-1e-2,-1e-3,..."] [--re "-1e-3,1e-3"]
Prints one line per point: SCAN dir delta  sigma_n/sigma_1  sigma_(n-1)/sigma_1  sigma_n  sigma_n/|delta|
"""
import argparse, sys, os, time
import numpy as np
import scipy.linalg as sla
sys.path.insert(0, os.path.expanduser('~/Source/negative-mass-i531/phase2/nonradial'))
import indep_polar501 as ip

ap = argparse.ArgumentParser()
ap.add_argument('--case', default='mini'); ap.add_argument('--ell', type=int, default=3)
ap.add_argument('--N', type=int, default=631); ap.add_argument('--L', type=float, default=70.0)
ap.add_argument('--s', default='-1.062289865e-07,0.133217383804')
ap.add_argument('--im', default='-1e-2,-1e-3,-1e-4,-1e-5,0,1e-5,1e-4,1e-3,1e-2')
ap.add_argument('--re', default='-1e-3,1e-3')
a = ap.parse_args()
s0 = complex(*(float(v) for v in a.s.split(',')))
P = ip.Problem(ip.load_bg(a.case), ell=a.ell, N=a.N, L=a.L, rfar=2000.0)
pts = [('im', float(v), s0 + 1j * float(v)) for v in a.im.split(',')] + [('re', float(v), s0 + float(v)) for v in a.re.split(',')]
print(f"SCAN case={a.case} ell={a.ell} N={a.N} L={a.L} s* = {s0}", flush=True)
for d, v, s in pts:
    t0 = time.time()
    M = P.assemble(s)
    rs, cs = ip.equilibration(M)
    sv = sla.svdvals((rs[:, None] * M) * cs[None, :])
    print(f"SCAN {d} {v:+.0e}  s = {s.real:.9e} {s.imag:+.9e}i  smin/s1 = {sv[-1] / sv[0]:.3e}  s(n-1)/s1 = {sv[-2] / sv[0]:.3e}  "
          f"smin = {sv[-1]:.3e}  smin/|delta| = {(sv[-1] / abs(v)) if v else float('nan'):.3e}  [{time.time() - t0:.0f}s]", flush=True)
print("done")
