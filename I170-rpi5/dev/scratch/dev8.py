import sys, time
sys.path.insert(0, '.')
from core import *
from dev2 import build

def setup(eps, M=25, pa=5.0, pb=9.5, hw=0.9):
    cen = np.linspace(pa+hw/2, pb-hw/2, M)
    return cen, hw

def dataset(eps, a, cen, hw):
    H, J = build(eps)
    H.terms = H.terms + [("bump", eps**3*a[j], cen[j]-hw/2, hw, 0) for j in range(len(cen))]
    return H, J

def linjac(eps, cen, hw, c):
    H, J = build(eps)
    B = np.zeros((len(c), len(cen)))
    for j in range(len(cen)):
        phi = Prof([("bump", eps**3, cen[j]-hw/2, hw, 0)])
        p, w = gl_nodes(cen[j]-hw/2, cen[j]+hw/2, 4)
        hp = phi(p)
        for i, ci in enumerate(c):
            B[i, j] = 2*(w*hp*J.d(ci-p)).sum()
    return B

def run(eps, M, lam_rel, iters=10, win=(6.75, 8.75), pa=5.0, pb=9.5, hw=0.9):
    cen, hw = setup(eps, M, pa, pb, hw)
    cf = np.linspace(*win, 41); tf = (cf+2)/R2
    cv = np.linspace(*win, 103)[1:-1]; tv = (cv+2)/R2
    B = linjac(eps, cen, hw, cf)
    U, sv, Vt = np.linalg.svd(B, full_matrices=False)
    lam = lam_rel*sv[0]; f = sv/(sv**2+lam**2)
    print('eps', eps, 'M', M, 'lam_rel', lam_rel, 'sv', sv[[0, 5, 10, M-1]])
    a = np.zeros(M)
    for it in range(iters+1):
        H, J = dataset(eps, a, cen, hw)
        t0 = time.time()
        rf = Lprime(H, J, tf, 48)['Lp']
        rv48 = Lprime(H, J, tv, 48); rv96 = Lprime(H, J, tv, 96)
        print(' it', it, 'fit-grid max|L\'| %.3e' % np.abs(rf).max(), ' fresh 48p %.3e 96p %.3e spread %.2e' % (np.abs(rv48['Lp']).max(), np.abs(rv96['Lp']).max(), np.abs(rv48['Lp']-rv96['Lp']).max()),
              ' max|a| %.2f' % np.abs(a).max(), 'max|dH|/eps %.4f' % (np.abs(a).max()*eps**2), 'Amin %.4f' % rv96['Amin'], 'live min/eps^2 %.4f' % (rv96['live'].min()/eps**2), 'time %.1f' % (time.time()-t0), flush=True)
        a = a - Vt.T@(f*(U.T@rf))
    return a

if __name__ == '__main__':
    eps = float(sys.argv[1]); M = int(sys.argv[2]); lam = float(sys.argv[3])
    run(eps, M, lam)
