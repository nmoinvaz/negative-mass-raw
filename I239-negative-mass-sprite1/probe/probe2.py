import sys, json, math, numpy as np
sys.path.insert(0, '/home/sprite/w239/notes/black_universe'); sys.path.insert(0, '/home/sprite/w239/notes/wormhole_evolution')
import evolve as ev, evolve_potential as ep
c, h = -1.5, float(sys.argv[1]); X = 50.0; rc = 1.0
mem = ep.Member(c)
dR, dL, info = ev.extract_mode(mem, rc, h, X + 25.0, 2e-4, 6.0)
N = int(round(X / h)); par, st = ev.params(mem), ev.Static(mem, rc, N, h)
Ab = float(sys.argv[2])
d = ev.mode_rays(mem, rc, N, h, Ab, dR, dL)
want = [8, 11, 13, 14, 15, 16, 17, 18, 19]
done = set()
SQ2 = math.sqrt(2)
for j, old, new, dold, dnew in ev.rows_iter(d, par):
    tj = (2*j+1.0)*h/SQ2
    for w in want:
        if w not in done and tj >= w:
            done.add(w)
            c_, up, um = ev.cell_arrays(old, new, h)
            k = np.arange(0, N)   # cell i in row j: static index i-j+N
            ks = k - j + N
            ok = (ks >= 0) & (ks <= 2*N)
            Y = (c_[0] - st.R[ks]) - st.Q[ks]*(c_[2] - st.P[ks])
            dR_ = c_[0]-st.R[ks]; dP = c_[2]-st.P[ks]
            l = (k - j) * h / SQ2
            m = (np.abs(l) <= 22) & (k <= N-1)
            idx = np.where(m)[0]
            im = idx[np.argmax(np.abs(Y[idx]))]
            print('t=%5.2f diag Y=%.2e | max|Y| %.2e at l=%.2f | max|dphi| %.2e at l=%.2f | max|dr| %.2e at l=%.2f' % (tj, Y[j], abs(Y[im]), l[im], np.abs(dP[idx]).max(), l[idx[np.argmax(np.abs(dP[idx]))]], np.abs(dR_[idx]).max(), l[idx[np.argmax(np.abs(dR_[idx]))]]))
            ls = [-12,-9,-6,-4,-2,0,2,4,6,9,12]
            print('   Y(l):', ' '.join('%+.1e' % Y[np.argmin(np.abs(l - x))] for x in ls))
    if len(done) == len(want): break
