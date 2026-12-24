import sys, json, math, numpy as np
sys.path.insert(0, '/home/sprite/w239/notes/black_universe'); sys.path.insert(0, '/home/sprite/w239/notes/wormhole_evolution')
import evolve as ev, evolve_potential as ep
c, h = -1.5, float(sys.argv[1]); X = 50.0; rc = 1.0
mem = ep.Member(c)
dR, dL, info = ev.extract_mode(mem, rc, h, X + 25.0, 2e-4, 6.0)
N = int(round(X / h)); par, st = ev.params(mem), ev.Static(mem, rc, N, h)
S = json.load(open(sys.argv[2]))
Ab = 0.5 * (S['lo'] + S['hi'])
print('Ab', repr(Ab), flush=True)
def rec(A, tend=26.0):
    d = ev.mode_rays(mem, rc, N, h, A, dR, dL)
    r = ev.evolve_dep(d, par, st, Y0=1e9, stop=False, record=True, tend=tend)
    return r['rec']
ts = [6, 8, 10, 12, 14, 15, 16, 17, 18, 20, 22]
for dl in (1e-4, 1e-6, 1e-8, 1e-10, 1e-12, 0.0):
    for s in ((-1, 1) if dl else (1,)):
        R = rec(Ab + s * dl)
        t = R['t']; Y = R['Y']
        row = []
        for tt in ts:
            k = np.nanargmin(np.abs(t - tt)); row.append('%.2e' % Y[k])
        print('d=%+.0e' % (s * dl), ' '.join(row), flush=True)
