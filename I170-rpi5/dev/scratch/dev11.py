import sys
sys.path.insert(0, '/home/nathan/Source/negative-mass-i170/notes/warp')
import numpy as np
import planar_equal_limits as pel
H, J = pel.stepsP(pel.RICH_H), pel.stepsP(pel.RICH_J)
lo, hi = pel.band(H, J)
s0 = np.linspace(lo + 0.4, hi - 0.4, 9)
tg = np.array([1.0, 2.0, 3.0, 4.0, 5.0, 6.0])
print('band', lo, hi)
for delta in (0.04, 0.02, 0.01, 0.005, 0.0025):
    G = pel.rich(s0, delta, H, J, tg)
    ps = pel.richardson(G['p'], delta)
    A_fd = -ps * G['w'][:, 2]
    err = np.abs(G['A'][:, 2] - A_fd)
    i = np.unravel_index(err.argmax(), err.shape)
    print('delta %.4f max err %.3e at s0 %.3f t %.1f  A=%.3f A_fd=%.3f' % (delta, err.max(), s0[i[0]], tg[i[1]], G['A'][i[0], 2, i[1]], A_fd[i[0], i[1]]))
# stencil planted check: f(s) = sin(3 s) derivative
for delta in (0.04, 0.02, 0.01):
    s = np.array([0.3]); offs = np.array([-delta, -delta/2, 0, delta/2, delta])
    f = np.sin(3*(s[:, None]+offs[None, :]))[:, :, None]
    print('planted stencil', delta, pel.richardson(f, delta)[0, 0]-3*np.cos(0.9))
