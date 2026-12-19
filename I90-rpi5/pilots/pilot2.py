import numpy as np, time, sys
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import scipy.sparse as sps

def mesh(R1, R2, K, p):
    tau = np.linspace(R1, R2, K + 1)
    h = (R2 - R1) / K
    lo = [R1 + h / 2**j for j in range(p, 0, -1)]  # h/2^p ... h/2
    hi = [R2 - h / 2**j for j in range(1, p + 1)]
    return np.array(sorted(set([R1] + lo + list(tau[1:-1]) + hi + [R2])))

def make_space(tau, q, deg=2):
    K = len(tau) - 1
    t = np.concatenate([[tau[0]] * deg, tau, [tau[-1]] * deg])
    nb = K + deg
    x, w = np.polynomial.legendre.leggauss(q)
    lo, hi = tau[:-1], tau[1:]
    r = ((hi - lo)[:, None] / 2 * x[None, :] + ((hi + lo) / 2)[:, None]).ravel()
    wr = ((hi - lo)[:, None] / 2 * w[None, :]).ravel()
    S = BSpline(t, np.eye(nb), deg)
    return dict(tau=tau, t=t, K=K, nb=nb, r=r, wr=wr, G0=S(r), G1=S.derivative(1)(r), G2=S.derivative(2)(r), free=np.arange(2, K), S=S)

def planted_tv(sp, pin=None, mono=True, drop=0.5):
    free = sp['free']; nf = len(free); N = len(sp['r'])
    G0, G2, wr = sp['G0'][:, free], sp['G2'][:, free], sp['wr']
    c = np.concatenate([np.zeros(nf), wr])
    Ad = sps.csr_matrix(G2); I = sps.identity(N, format='csr')
    A_ub = sps.vstack([sps.hstack([Ad, -I]), sps.hstack([-Ad, -I])]).tocsr()
    Bint = (wr[:, None] * G0).sum(0)
    A_eq = [np.concatenate([Bint, np.zeros(N)])]; b_eq = [-drop]
    if pin is not None:
        r0, val = pin
        ints = np.array([BSpline(sp['t'], np.eye(sp['nb'])[i], 2).integrate(sp['tau'][0], r0) for i in range(sp['nb'])])[free]
        A_eq.append(np.concatenate([ints, np.zeros(N)])); b_eq.append(val)
    bounds = [(None, 0) if mono else (None, None)] * nf + [(0, None)] * N
    return linprog(c, A_ub=A_ub, b_ub=np.zeros(2 * N), A_eq=np.array(A_eq), b_eq=np.array(b_eq), bounds=bounds, method='highs')

if __name__ == '__main__':
    print('base planted, exact 8')
    for K, p in [(8, 0), (8, 6), (8, 10), (16, 6), (16, 10), (16, 14), (32, 10), (32, 14), (64, 14), (7, 10), (15, 12), (31, 12), (63, 14)]:
        sp = make_space(mesh(0, 1, K, p), 4)
        res = planted_tv(sp)
        print(K, p, sp['K'], res.fun, res.fun / 8 - 1, res.status)
