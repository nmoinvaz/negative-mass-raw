import numpy as np, time, sys
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import scipy.sparse as sps

def make_space(R1, R2, K, q):
    tau = np.linspace(R1, R2, K + 1)
    t = np.concatenate([[R1] * 2, tau, [R2] * 2])  # degree 2 clamped: knots length K+1+4
    nb = K + 2
    x, w = np.polynomial.legendre.leggauss(q)
    lo, hi = tau[:-1], tau[1:]
    r = ((hi - lo)[:, None] / 2 * x[None, :] + ((hi + lo) / 2)[:, None]).ravel()
    wr = ((hi - lo)[:, None] / 2 * w[None, :]).ravel()
    E = np.eye(nb)
    S = BSpline(t, E, 2)
    G0, G1, G2 = S(r), S.derivative(1)(r), S.derivative(2)(r)
    return dict(R1=R1, R2=R2, K=K, tau=tau, t=t, nb=nb, r=r, wr=wr, G0=G0, G1=G1, G2=G2, free=np.arange(2, K))

def planted_tv(sp, pin=None, mono=True, drop=0.5):
    """min int |g''| dr  s.t. int g = -drop, d<=0 (mono), g, g' = 0 at ends. pin: (r0, value of int_R1^r0 g)"""
    free = sp['free']; nf = len(free); N = len(sp['r'])
    G0, G2, wr = sp['G0'][:, free], sp['G2'][:, free], sp['wr']
    # vars: d (nf), t (N)
    c = np.concatenate([np.zeros(nf), wr])
    # t >= +-g''
    Ad = sps.csr_matrix(G2)
    I = sps.identity(N, format='csr')
    A_ub = sps.vstack([sps.hstack([Ad, -I]), sps.hstack([-Ad, -I])]).tocsr()
    b_ub = np.zeros(2 * N)
    Bint = (sp['wr'][:, None] * sp['G0'][:, free]).sum(0)
    A_eq = [np.concatenate([Bint, np.zeros(N)])]
    b_eq = [-drop]
    if pin is not None:
        r0, val = pin
        # int_R1^r0 g: use exact integral of B-splines via antiderivative
        from scipy.interpolate import BSpline
        S = BSpline(sp['t'], np.eye(sp['nb']), 2)
        ints = np.array([BSpline(sp['t'], np.eye(sp['nb'])[i], 2).integrate(sp['R1'], r0) for i in range(sp['nb'])])[free]
        A_eq.append(np.concatenate([ints, np.zeros(N)])); b_eq.append(val)
    bounds = [(None, 0) if mono else (None, None)] * nf + [(0, None)] * N
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=np.array(A_eq), b_eq=np.array(b_eq), bounds=bounds, method='highs')
    return res

if __name__ == '__main__':
    for K in (8, 16, 32, 64, 128):
        sp = make_space(0.0, 1.0, K, 4)
        t0 = time.time()
        res = planted_tv(sp)
        print(K, res.fun, res.fun / 8 - 1, time.time() - t0)
    print('pin 1/2, value 0 (mono)')
    for K in (8, 16, 32, 64):
        sp = make_space(0.0, 1.0, K, 4)
        res = planted_tv(sp, pin=(0.5, 0.0))
        res2 = planted_tv(sp, pin=(0.5, 0.0), mono=False)
        print(K, res.fun, res.fun / 32 - 1, '| nomono', res2.fun, res2.fun / 32 - 1)
