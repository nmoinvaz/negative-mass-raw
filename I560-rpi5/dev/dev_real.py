import sys, time, numpy as np
sys.path.insert(0, '/home/nathan/Source/negative-mass-i560/phase2/nonradial')
import realaxis554_est as est, realaxis554_star as rs
snap = {'1.30': '/home/nathan/Source/negative-mass-raw/I6-mac/stars/snap/star_a1.3000.npz',
        '1.10': '/home/nathan/Source/negative-mass-raw/I6-mac/stars/snap/star_a1.1000.npz'}
al, sg, eg = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
t0 = time.time()
st = rs.Star(snap[al], ell=2)
print('star built %.1fs w=%r' % (time.time() - t0, st.w), flush=True)
cache = {}
def get(s):
    k = float(s)
    if k not in cache: cache[k] = st.scatter(k)
    return cache[k]
ev = lambda sig: np.array([get(s)['S'] for s in sig])
t0 = time.time(); S0 = get(sg)['S']; print('one S %.2fs |S|-1=%.2e' % (time.time() - t0, abs(S0) - 1), flush=True)
r = est.analyze(ev, [], sg, eg)
print('al %s eta %.6e spread %.1e sig0 %.12f sig0_spread %.1e tau %+d valid %s pole %.3e nS %d %.0fs' % (
    al, r['eta'], r['spread'], r['sig0'], r['sig0_spread'], r['delay']['sign'], r['delay']['valid'], r['delay']['pole'], len(cache), time.time() - t0))
