import numpy as np, time, sys
import scipy.sparse as sps
from scipy.optimize import linprog

NU = 96
U, WU = np.polynomial.legendre.leggauss(NU)
S2 = 1 - U**2
def A_nu(a, b):
    a = np.asarray(a, float)[..., None]; b = np.asarray(b, float)[..., None]
    return np.sum(WU * np.sqrt(a**2 * U**2 + b**2 * S2), axis=-1)
def grad_A(a, b):
    a = np.asarray(a, float)[..., None]; b = np.asarray(b, float)[..., None]
    s = np.sqrt(a**2 * U**2 + b**2 * S2); s = np.where(s == 0, 1.0, s)
    return np.sum(WU * a * U**2 / s, axis=-1), np.sum(WU * b * S2 / s, axis=-1)

def graded(R1, R2, K, p):
    h = (R2 - R1) / K
    x = list(np.linspace(R1, R2, K + 1))
    for j in range(1, p + 1):
        x += [R1 + h / 2**j, R2 - h / 2**j]
    return np.array(sorted(set(x)))

def solve(x, q=8, mono=True, drop=0.5, tol=1e-8, maxit=80, M0=6, pin=None, tvonly=False, verbose=False):
    K = len(x) - 1; n = K - 1       # interior nodal values g_1..g_{K-1}
    h = np.diff(x)
    # slopes s_i on cell i (0..K-1): (g_{i+1}-g_i)/h_i, g_0=g_K=0
    # variables: g (n), t (K+1 jumps), e (K*q nodes)
    Dm = sps.lil_matrix((K, n))
    for i in range(K):
        if i + 1 <= n: Dm[i, i] = 1.0 / h[i]   # +g_{i+1}/h_i  -> variable index i (g_{i+1})
        if i >= 1: Dm[i, i - 1] = -1.0 / h[i]
    Dm = Dm.tocsr()   # s = Dm @ g
    # jumps at knots 0..K: j_k = s_k - s_{k-1} (s_{-1}=0, s_K=0)
    Jm = sps.lil_matrix((K + 1, K))
    for k in range(K + 1):
        if k < K: Jm[k, k] = 1
        if k >= 1: Jm[k, k - 1] = -1
    Jm = (Jm.tocsr() @ Dm).tocsr()
    gx, gw = np.polynomial.legendre.leggauss(q)
    # node radii
    rn = ((h / 2)[:, None] * gx[None, :] + ((x[1:] + x[:-1]) / 2)[:, None]).ravel()
    wn = ((h / 2)[:, None] * gw[None, :]).ravel()
    cell = np.repeat(np.arange(K), q)
    # g at node: g_i + s_i (r - x_i)  with g_i = G@g
    Gl = sps.lil_matrix((K, n)); 
    for i in range(K):
        if i >= 1: Gl[i, i - 1] = 1.0
    Gl = Gl.tocsr()
    P = sps.csr_matrix((np.ones(K * q), (np.arange(K * q), cell)), shape=(K * q, K))
    gnode = P @ Gl + sps.diags(rn - x[:-1][cell]) @ (P @ Dm)
    snode = P @ Dm
    Ga = 8 * gnode + 2 * sps.diags(rn) @ snode
    Gb = 4 * gnode + 6 * sps.diags(rn) @ snode
    N = K * q
    nv = n + (K + 1) + N
    c = np.concatenate([np.zeros(n), (np.pi / 32) * x**3, wn * rn / 16])
    if tvonly:
        c = np.concatenate([np.zeros(n), np.ones(K + 1), np.zeros(N)])
    # jump epigraph: +-Jm g <= t
    Ij = sps.identity(K + 1, format='csr')
    Aj = sps.vstack([sps.hstack([Jm, -Ij, sps.csr_matrix((K + 1, N))]), sps.hstack([-Jm, -Ij, sps.csr_matrix((K + 1, N))])]).tocsr()
    # drop: -int g = -(drop):  int g = sum_i g_i (h_{i-1}+h_i)/2
    wg = np.array([(h[i - 1] + h[i]) / 2 for i in range(1, K)])
    A_eq = [np.concatenate([wg, np.zeros(K + 1 + N)])]; b_eq = [-drop]
    if pin is not None:
        r0, val = pin
        # pin: int_{R1}^{r0} g = val; r0 must be a knot
        m = int(np.argmin(abs(x - r0))); assert abs(x[m] - r0) < 1e-12
        w2 = np.zeros(n)
        for i in range(1, K):
            wi = 0.0
            if x[i - 1] < r0 - 1e-15: wi += (min(x[i], r0) - x[i - 1]) / 2 if x[i] <= r0 else 0
            if x[i] < r0 - 1e-15: wi += (min(x[i + 1], r0) - x[i]) / 2 if x[i + 1] <= r0 else 0
            w2[i - 1] = wi
        A_eq.append(np.concatenate([w2, np.zeros(K + 1 + N)])); b_eq.append(val)
    bounds = [(None, 0) if mono else (None, None)] * n + [(0, None)] * (K + 1) + [(None, None)] * N
    if tvonly:
        res = linprog(c, A_ub=Aj, b_ub=np.zeros(2 * (K + 1)), A_eq=sps.csr_matrix(np.array(A_eq)), b_eq=np.array(b_eq), bounds=bounds, method='highs')
        return res.fun, res
    psi = np.linspace(0, np.pi / 2, M0)
    z1 = np.cos(psi); z2 = np.sin(psi)
    g1, g2 = grad_A(z1, z2)
    rows = []
    # initial cuts
    def cuts(idx, c1, c2, s1, s2):
        Acut = sps.diags(s1 * c1) @ sps.hstack([Ga[idx], sps.csr_matrix((len(idx), K + 1))]) if False else None
    cutI = []; cutC1 = []; cutC2 = []
    for s1 in (1, -1):
        for s2 in (1, -1):
            for k in range(M0):
                cutI.append(np.arange(N)); cutC1.append(np.full(N, s1 * g1[k])); cutC2.append(np.full(N, s2 * g2[k]))
    I_all = np.concatenate(cutI); C1 = np.concatenate(cutC1); C2 = np.concatenate(cutC2)
    t0 = time.time()
    for it in range(maxit):
        Acut = sps.diags(C1) @ Ga[I_all] + sps.diags(C2) @ Gb[I_all]
        T = sps.csr_matrix((-np.ones(len(I_all)), (np.arange(len(I_all)), I_all)), shape=(len(I_all), N))
        A_ub = sps.vstack([Aj, sps.hstack([Acut, sps.csr_matrix((len(I_all), K + 1)), T])]).tocsr()
        # reorder columns: variables are (g, t, e): build properly
        A_ub = sps.vstack([Aj, sps.hstack([Acut, sps.csr_matrix((len(I_all), K + 1)), T])]).tocsr()
        res = linprog(c, A_ub=A_ub, b_ub=np.zeros(A_ub.shape[0]), A_eq=sps.csr_matrix(np.array(A_eq)), b_eq=np.array(b_eq), bounds=bounds, method='highs')
        if res.status != 0:
            print('status', res.status, res.message); return None
        g = res.x[:n]; e = res.x[n + K + 1:]
        a = Ga @ g; b = Gb @ g
        Aex = A_nu(a, b)
        tj = np.abs(Jm @ g)
        UB = np.sum(wn * rn / 16 * Aex) + np.sum((np.pi / 32) * x**3 * tj)
        LB = res.fun
        gap = (UB - LB) / UB
        if verbose: print(f'  it {it} rows {len(I_all)} LB {LB:.10g} UB {UB:.10g} gap {gap:.2e}')
        if gap < tol: break
        sel = np.where(Aex - e > 1e-4 * tol * np.maximum(Aex, 1e-300))[0]
        sel = sel[(abs(a[sel]) + abs(b[sel])) > 0]
        gg1, gg2 = grad_A(a[sel], b[sel])
        I_all = np.concatenate([I_all, sel])
        C1 = np.concatenate([C1, gg1]); C2 = np.concatenate([C2, gg2])
        # sign: for a==0 sign 0 ok since gg1 -> 0
    return dict(g=g, x=x, LB=LB, UB=UB, gap=gap, it=it, rows=len(I_all), t=time.time() - t0)

if __name__ == '__main__':
    for K in ():
        v, _ = solve(np.linspace(0, 1, K + 1), tvonly=True)
        print(K, v, v / 8 - 1)
    print('pinned (needs knot at 0.5): exact 32 mono, lower w/o')
    for K in ():
        x = np.linspace(0, 1, K + 1)
        v, _ = solve(x, tvonly=True, pin=(0.5, 0.0))
        v2, _ = solve(x, tvonly=True, pin=(0.5, 0.0), mono=False)
        print(K, v, v2)
    print('real objective')
    for Delta in (1.8, 0.1):
        for K, p in [(16, 6), (32, 6), (64, 6), (128, 6)]:
            x = graded(1 - Delta / 2, 1 + Delta / 2, K, p)
            out = solve(x)
            print(f'Delta {Delta} K {K} p {p} cells {len(x)-1} L {out["UB"]:.8f} LB {out["LB"]:.8f} gap {out["gap"]:.1e} it {out["it"]} rows {out["rows"]} t {out["t"]:.1f}s', flush=True)
