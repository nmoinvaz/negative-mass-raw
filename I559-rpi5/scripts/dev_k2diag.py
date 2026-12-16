"""Development diagnostic, not a result of record: K2's deviation per sigma and per r_far at c04_1.3000 against c03_1.1500."""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.expanduser('~/Source/negative-mass-i559/phase2/nonradial'))
import chain559_lib  # noqa: F401,E402
import gzero558_lib as G  # noqa: E402
import realaxis554_star as rs  # noqa: E402

for k in ('c04_1.3000', 'c03_1.1500'):
    al = G.STARS[k]
    sg0 = G.start_sigma(k)[0]
    sigs = G.K_SIGS + (sg0 - G.K2_SHIFT,)
    path = G.snap_path(al)
    ref = np.array([rs.Star(path, rm=20.0, rfar=110.0).scatter(s)['S'] for s in sigs])
    print(k, 'sigma', np.round(sigs, 4).tolist(), 'S(110)', np.round(ref, 6).tolist(), flush=True)
    for rf in (28.0, 30.0, 34.0, 40.0, 50.0, 70.0, 80.0, 150.0):
        S = np.array([rs.Star(path, rm=20.0, rfar=rf).scatter(s)['S'] for s in sigs])
        print(f'  r_far {rf:6.1f}  dev per sigma', ' '.join(f'{x:.2e}' for x in np.abs(S - ref)), flush=True)
