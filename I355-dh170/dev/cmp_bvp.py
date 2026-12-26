import os, sys, numpy as np
d = np.load(os.path.expanduser('~/Source/negative-mass-raw/I6-mac/stars/snap/star_a1.3000.npz'))
x, y = d['x'], d['y']
for r in [30,38,40,42,44,46,48,50,52,54,56,58,60]:
    print(r, np.exp(np.interp(r, x, y[0])), np.interp(r, x, y[1]), np.interp(r, x, y[2]))
