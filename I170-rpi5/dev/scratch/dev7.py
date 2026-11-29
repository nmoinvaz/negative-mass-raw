import sys, time
sys.path.insert(0, '.')
from core import *
from dev2 import build
eps = 0.05
c = np.linspace(6.75, 8.75, 41); tg = (c + 2)/R2
H, J = build(eps)
res = Lprime(H, J, tg, 48)['Lp']
# deconvolution: dH piecewise-constant on a grid in p; response 2 int dH(p) G(c-p) dp, G = J' (full J incl. both lobes; only q in [0,1] matters here)
for (pa, pb, n) in ((5.0, 9.5, 90), (3.0, 11.0, 160), (4.5, 10.0, 110)):
    edges = np.linspace(pa, pb, n+1); pm = (edges[:-1]+edges[1:])/2
    sub, wsub = gl_nodes(0, 1, 1, 6)
    B = np.zeros((len(c), n))
    for j in range(n):
        pts = edges[j] + sub*(edges[j+1]-edges[j]); ww = wsub*(edges[j+1]-edges[j])
        for i, ci in enumerate(c):
            B[i, j] = 2*(ww*J.d(ci-pts)).sum()
    U, sv, Vt = np.linalg.svd(B, full_matrices=False)
    print('grid', pa, pb, n, 'singular values (first, 10th, 20th, 30th, 41st):', sv[[0, 9, 19, 29, 40]])
    coef = U.T@(-res)
    for lam_rel in (1e-2, 1e-4, 1e-6, 1e-8, 1e-10, 1e-12):
        lam = lam_rel*sv[0]
        f = sv/(sv**2+lam**2)
        x = Vt.T@(f*coef)
        rem = res + B@x
        print('   lam/s0 %.0e residual max %.3e (= %.3e eps^4) max|dH|/eps %.3f' % (lam_rel, np.abs(rem).max(), np.abs(rem).max()/eps**4, np.abs(x).max()/eps))
