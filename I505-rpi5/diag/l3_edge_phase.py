"""Phase of D along the two vertical edges of the l = 3 box at alpha_0 = 1.30 (cached evaluations of l3_a1.30_N): the largest steps of the unwrapped phase and their Im s.
Usage: l3_edge_phase.py CACHE.pkl   (diagnostic of #505, locates where D winds; not of record)"""
import pickle, sys
import numpy as np
c = pickle.load(open(sys.argv[1], "rb"))
print(f"{len(c)} cached evaluations")
for re in (-1e-3, 1e-3):
    col = sorted((s for s in c if abs(s.real - re) < 1e-12), key=lambda s: s.imag)
    ph = np.unwrap(np.angle([c[s] for s in col]))
    d = np.diff(ph)
    im = np.array([x.imag for x in col])
    slope = np.abs(d) / np.diff(im)          # rad per unit Im s; the adaptive contour refines where this is large
    top = sorted(range(len(d)), key=lambda i: -slope[i])[:4]
    print(f"Re s = {re:+.0e}: {len(col)} points, Im s {col[0].imag:.4f} .. {col[-1].imag:.4f}, total phase change {ph[-1] - ph[0]:+.3f}")
    for i in sorted(top, key=lambda i: col[i].imag):
        print(f"   slope {slope[i]:7.1f} rad per unit Im s (step {d[i]:+.3f} rad) between Im s = {col[i].imag:.5f} and {col[i + 1].imag:.5f}")
