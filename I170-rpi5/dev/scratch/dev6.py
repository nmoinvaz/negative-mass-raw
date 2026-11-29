import sys, time
sys.path.insert(0, '.')
from core import *
from dev2 import build
eps = 0.05; d = 1.5; D = 6.0
c = np.linspace(6.75, 8.75, 41); tg = (c + 2)/R2
H, J = build(eps)
t0 = time.time(); r = Lprime(H, J, tg, 48); print('base time', round(time.time()-t0, 1))
res = r['Lp']
print('residual c, L\'/eps^4:')
print(np.array2string(res/eps**4, precision=3, max_line_width=140))
# linear response of a correction bump basis through convolution with G = J'
from numpy.polynomial.legendre import leggauss
def resp(Hc):  # delta L'(c) = 2 int dH(p) G(c-p) dp
    lo, hi = Hc.hull(); p, w = gl_nodes(lo, hi, 64)
    return np.array([2*(w*Hc(p)*J.d(ci-p)).sum() for ci in c])
for (C0, CW, label) in ((5.25, 4.0, 'wide[5.25,9.25]'), (6.0, 2.5, 'lobe[6,8.5]'), (5.0, 5.0, 'wider[5,10]')):
    print(label)
    for N in (1, 2, 3, 4, 6, 8, 10, 12):
        Bm = np.array([resp(Prof([("bump", 1.0, C0, CW, k)])) for k in range(N)]).T
        U, sv, Vt = np.linalg.svd(Bm, full_matrices=False)
        # residual r + Bm x (x in units of eps^3): solve lstsq
        x, *_ = np.linalg.lstsq(Bm*eps**3, -res, rcond=None)
        rem = res + (Bm*eps**3)@x
        print('  N', N, 'lin residual max', np.abs(rem).max(), '=%.3e eps^4' % (np.abs(rem).max()/eps**4), 'max|x|', np.abs(x).max(), 'cond', sv[0]/sv[-1])
