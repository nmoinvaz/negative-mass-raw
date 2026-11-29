import sys
sys.path.insert(0, '/home/nathan/Source/negative-mass-i170/notes/warp')
import numpy as np
import planar_equal_limits as pel
eps = 0.1
for d in (1.0, 1.25, 1.5):
    pel.D_LOBE = d
    H, J = pel.live_data(eps)
    c = np.linspace(5.5, 10.0, 451)
    a, b = H.hull(); p, w = pel.gl_nodes(a, b, 256); hp = H.d(p)
    ab = np.array([(w*np.abs(hp)*np.abs(J.d(ci-p))).sum() for ci in c])/eps**2
    print('d', d, 'hull H', H.hull(), 'J', J.hull())
    for thr in (0.01, 0.05, 0.1, 0.3):
        m = ab >= thr
        # longest run
        idx = np.nonzero(m)[0]; runs = np.split(idx, np.nonzero(np.diff(idx) > 1)[0]+1)
        print('   ab/eps^2 >=', thr, 'runs (c):', [(round(c[r[0]], 2), round(c[r[-1]], 2)) for r in runs if len(r)])
    print('   ab at c-D = 0.5..3.0:', [round(ab[np.argmin(abs(c-(6+x)))], 3) for x in np.arange(0.5, 3.1, 0.25)])
