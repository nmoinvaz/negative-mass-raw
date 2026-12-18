import sys, math, time
import numpy as np
sys.path.insert(0, '/home/nathan/Source/negative-mass-i45/notes/ghost_admixture')
import admix
base = dict(n=2, dx=1e-3, Lg=0.05, rg=3.0, dg=1.0, disp_tmin=7.0)
B = 0.05
# 1. fields at t = 3
p = 0.19
pp = math.sqrt(p * p - B * B)
a = admix.run(p, B, t_end=3.0, **dict(base, disp_tmin=1e9))
b = admix.run(pp, 0.0, t_end=3.0, **dict(base, disp_tmin=1e9))
print('t', a['t'], b['t'], 'nsteps', a['nsteps'], b['nsteps'])
print('max |chi_N(p,B) - (p/pp) chi_N(pp)| =', np.abs(a['chi'][0] - (p / pp) * b['chi'][0]).max(), ' scale', np.abs(a['chi'][0]).max())
print('max |chi_G - (B/p) chi_N| =', np.abs(a['chi'][1] - (B / p) * a['chi'][0]).max())
# 2. classification near p*0
p0 = 0.18536889422684907
for d in (3e-4, 1e-4, 3e-5, 1e-5, 3e-6, 1e-6, 3e-7, 1e-7, 1e-8):
    row = []
    for s in (-1, 1):
        q = p0 * (1 + s * d)
        r0 = admix.run(q, 0.0, **base)
        pB = math.sqrt(q * q + B * B)
        r1 = admix.run(pB, B, **base)
        row.append((s, r0['status'], r1['status'], r0['nsteps'], r1['nsteps'], r0['t'], r1['t']))
    print(f'd {d:.0e}', ' | '.join(f's{s:+d} st {a_} {b_} steps {c} {e} t {f:.4f} {g:.4f}' for s, a_, b_, c, e, f, g in row), flush=True)
