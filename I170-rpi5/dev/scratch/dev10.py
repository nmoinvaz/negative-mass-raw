import sys
sys.path.insert(0, '/home/nathan/Source/negative-mass-i170/notes/warp')
import numpy as np
import planar_equal_limits as pel
eps = 0.05
d = np.load('r0.npz'); cf, cv, rf, rv = d['cf'], d['cv'], d['rf'], d['rv']
H, J = pel.live_data(eps)
def Bmat(c, centers, hw):
    B = np.zeros((len(c), len(centers)))
    for j, a in enumerate(centers):
        phi = pel.Prof([("bump", 1.0, a, hw, 0)])
        p, w = pel.gl_nodes(a, a+hw, 6, 8)
        hp = phi(p)
        for i, ci in enumerate(c):
            B[i, j] = 2*(w*hp*J.d(ci-p)).sum()
    return B
for (hw, M, lo, hi) in [(0.9, 25, 5.0, 9.5), (0.45, 12, 5.0, 9.5), (0.45, 24, 5.0, 9.5), (0.3, 16, 5.0, 9.5), (0.3, 30, 5.0, 9.5), (0.2, 22, 5.0, 9.5), (0.2, 44, 5.0, 9.5), (0.15, 30, 5.0, 9.5)]:
    cen = np.linspace(lo, hi-hw, M)
    Bf = Bmat(cf, cen, hw); Bv = Bmat(cv, cen, hw)
    U, sv, Vt = np.linalg.svd(Bf, full_matrices=False)
    out = []
    for lr in (1e-3, 1e-5, 1e-7, 1e-9):
        lam = lr*sv[0]; x = Vt.T@((sv/(sv**2+lam**2))*(U.T@(-rf)))
        resf = np.abs(rf+Bf@x).max(); resv = np.abs(rv+Bv@x).max()
        out.append('lam %.0e: amp %.3f eps, fit %.2e, fresh %.2e' % (lr, np.abs(x).max()*0, resf, resv))
    print('hw', hw, 'M', M, 'sv0 %.2e sv[-1] %.2e' % (sv[0], sv[-1]))
    for lr in (1e-3, 1e-5, 1e-7, 1e-9):
        lam = lr*sv[0]; x = Vt.T@((sv/(sv**2+lam**2))*(U.T@(-rf)))
        print('    lam_rel %.0e  max|dH| = %.3e (= %.3f eps)  fit resid %.2e  fresh resid %.2e' % (lr, np.abs(x).max(), np.abs(x).max()/eps, np.abs(rf+Bf@x).max(), np.abs(rv+Bv@x).max()))
