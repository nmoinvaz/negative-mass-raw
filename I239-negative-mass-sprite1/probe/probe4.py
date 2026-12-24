import sys, json, math, numpy as np
sys.path.insert(0, '/home/sprite/w239/notes/black_universe'); sys.path.insert(0, '/home/sprite/w239/notes/wormhole_evolution')
import evolve as ev, evolve_potential as ep
c, h = -1.5, 0.01; X = 50.0; rc = 1.0
mem = ep.Member(c)
dR, dL, info = ev.extract_mode(mem, rc, h, X + 25.0, 2e-4, 6.0)
N = int(round(X / h)); par, st = ev.params(mem), ev.Static(mem, rc, N, h)
Ab = -7.041130244033411e-07
def diag(A, tend=26.0):
    d = ev.mode_rays(mem, rc, N, h, A, dR, dL)
    r = ev.evolve_dep(d, par, st, Y0=1e9, stop=False, record=True, tend=tend)['rec']
    return r['t'], r['Y']
ts = [6, 9, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22]
def row(lbl, t, Y):
    print('%-14s' % lbl, ' '.join('%+.2e' % Y[np.nanargmin(np.abs(t - x))] for x in ts), flush=True)
print('t             ', ' '.join('%9d' % x for x in ts))
for a in (0.0, 1e-8, 2.3e-8, 3e-8, 5e-8, 1e-7, -1e-8, -5e-8, -1e-7):
    t, Y = diag(Ab + a); row('Ab%+.1e' % a, t, Y)
