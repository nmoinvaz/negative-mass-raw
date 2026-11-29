import sys
sys.path.insert(0, '/home/nathan/Source/negative-mass-i170/notes/warp')
import numpy as np
import planar_equal_limits as pel
eps = 0.1
H, J = pel.live_data(eps)
c = np.linspace(5.5, 10.0, 91)
def conv(H, J, c, panels):
    a, b = H.hull(); p, w = pel.gl_nodes(a, b, panels)
    hp = H.d(p); out = []; ab = []
    for ci in c:
        g = J.d(ci-p); out.append((w*hp*g).sum()); ab.append((w*np.abs(hp)*np.abs(g)).sum())
    return np.array(out), np.array(ab)
for pan in (64, 128, 256, 512):
    v, ab = conv(H, J, c, pan)
    m = (c >= 6.75) & (c <= 8.75)
    print('panels', pan, 'max|F*G| window %.3e  max ab %.3e rel %.2e ; min ab window %.3e' % (np.abs(v[m]).max(), ab.max(), np.abs(v[m]).max()/ab.max(), ab[m].min()))
v, ab = conv(H, J, c, 256)
for ci, a_, v_ in zip(c[::6], ab[::6], v[::6]): print('c %.2f  ab/eps^2 %.4f  conv/eps^2 %.2e' % (ci, a_/eps**2, v_/eps**2))
