import sys, json, math, numpy as np
sys.path.insert(0, '/home/sprite/w239/notes/black_universe'); sys.path.insert(0, '/home/sprite/w239/notes/wormhole_evolution')
import evolve as ev, evolve_potential as ep
c, h = -1.5, float(sys.argv[1]); X = 50.0; rc = 1.0
mem = ep.Member(c)
dR, dL, info = ev.extract_mode(mem, rc, h, X + 25.0, 2e-4, 6.0)
N = int(round(X / h)); par, st = ev.params(mem), ev.Static(mem, rc, N, h)
Ab = float(sys.argv[2]); SQ2 = math.sqrt(2)
want = [6, 9, 12, 15, 17, 19]
ls = np.array([-12,-9,-6,-4,-2,0,2,4,6,9,12.])
def snaps(A):
    d = ev.mode_rays(mem, rc, N, h, A, dR, dL)
    out = {}
    for j, old, new, dold, dnew in ev.rows_iter(d, par):
        tj = (2*j+1.0)*h/SQ2
        for w in want:
            if w not in out and tj >= w:
                c_, up, um = ev.cell_arrays(old, new, h)
                k = np.arange(0, N); ks = k - j + N; l = (k-j)*h/SQ2
                Y = (c_[0]-st.R[ks]) - st.Q[ks]*(c_[2]-st.P[ks])
                out[w] = np.array([Y[np.argmin(np.abs(l-x))] for x in ls])
        if len(out) == len(want): break
    return out
b = snaps(Ab); p = snaps(Ab + 1e-9); m = snaps(Ab - 1e-9)
for w in want:
    mode = (p[w]-m[w])/2e-9
    print('t=%d mode shape yhat(l)/yhat(0):' % w, ' '.join('%+.2f' % (x/mode[5]) for x in mode), ' yhat(0)=%.3e' % mode[5])
    print('     Y_b(l)/Y_b(0)            :', ' '.join('%+.2f' % (x/b[w][5]) for x in b[w]), ' Y_b(0)=%.3e' % b[w][5])
    # least-squares coefficient of mode in Y_b over l>=-2
    sel = ls >= -2
    a = (mode[sel] @ b[w][sel]) / (mode[sel] @ mode[sel]); res = b[w] - a*mode
    print('     alpha=%.3e (A-equivalent), residual(l):' % a, ' '.join('%+.1e' % x for x in res))
