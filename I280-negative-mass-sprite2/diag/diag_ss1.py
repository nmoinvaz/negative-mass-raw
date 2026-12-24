#!/usr/bin/env python3
"""Diagnostic for SS1 (report only, gates nothing): the relative sphere-term deviation max |r^n/(P+ + P-) - 1| on the stored columns of a run,
read with h1_amplitude.py's own column reader (imported unchanged). Usage: diag_ss1.py RUN.npz [RUN.npz ...]"""
import os
import sys
sys.path.insert(0, os.path.expanduser("~/w280/notes/wormhole_evolution"))
paths = sys.argv[1:]
sys.argv = sys.argv[:1]
import h1_amplitude as H     # noqa: E402

for p in paths:
    s = H.summarize_run(p)
    H.finalize(s)
    print(f"{os.path.basename(p):40s} n={s['n']} h={s['h']:.4g} X={s['X']:g} b={s['bb']:+.3f} A^2={s['A_form'] ** 2:.3f} r_end={s['r_end']:.1f}  "
          + "  ".join(f"x+={c['x']:.0f}: {c['e_r']:.2e}" for c in s["cols"]), flush=True)
