import numpy as np, time, sys
import scipy.sparse as sps
from scipy.optimize import linprog
from p1 import A_nu, grad_A, graded

def build(x, q):
    K = len(x) - 1; h = np.diff(x)
    # variables: g_1..g_{K-1} (K-1), m_0..m_{K-1} (K)
    n = (K - 1) + K
    def gi(i): return i - 1 if 1 <= i <= K - 1 else None   # g_0 = g_K = 0
    def mi(i): return (K - 1) + i
    gx, gw = np.polynomial.legendre.leggauss(q)
    rows = {k: ([], [], []) for k in ('g0', 'g1', 'g2')}
    rn = []; wn = []
    for i in range(K):
        xi = (gx + 1) / 2
        for jq in range(q):
            row = i * q + jq; xx = xi[jq]
            c_gi = (1 - xx) * (1 - 2 * xx); c_m = 4 * xx * (1 - xx); c_gj = xx * (2 * xx - 1)
            d_gi = (-3 + 4 * xx) / h[i]; d_m = 4 * (1 - 2 * xx) / h[i]; d_gj = (4 * xx - 1) / h[i]
            s_gi = 4 / h[i]**2; s_m = -8 / h[i]**2; s_gj = 4 / h[i]**2
            for key, (cg, cm, cj) in (('g0', (c_gi, c_m, c_gj)), ('g1', (d_gi, d_m, d_gj)), ('g2', (s_gi, s_m, s_gj))):
                R, C, V = rows[key]
                for var, val in ((gi(i), cg), (mi(i), cm), (gi(i + 1), cj)):
                    if var is not None:
                        R.append(row); C.append(var); V.append(val)
            rn.append(h[i] / 2 * gx[jq] + (x[i] + x[i + 1]) / 2); wn.append(h[i] / 2 * gw[jq])
    N = K * q
    M = {k: sps.csr_matrix((V, (R, C)), shape=(N, n)) for k, (R, C, V) in rows.items()}
    rn = np.array(rn); wn = np.array(wn)
    Ga = 8 * M['g0'] + 2 * sps.diags(rn) @ M['g1']
    Gb = 4 * M['g0'] + 6 * sps.diags(rn) @ M['g1'] + sps.diags(rn**2) @ M['g2']
    # one-sided slopes at the knots: right slope at x_i (cell i) and left slope at x_{i+1} (cell i)
    SR = sps.lil_matrix((K, n)); SL = sps.lil_matrix((K, n))
    for i in range(K):
        for var, vr, vl in ((gi(i), -3, 1), (mi(i), 4, -4), (gi(i + 1), -1, 3)):
            if var is not None:
                SR[i, var] += vr / h[i]; SL[i, var] += vl / h[i]
    SR = SR.tocsr(); SL = SL.tocsr()
    # jump at knot k = right slope (cell k) - left slope (cell k-1); outside slope 0
    Jm = sps.lil_matrix((K + 1, n))
    for k in range(K + 1):
        if k < K: Jm[k, :] += SR[k, :]
        if k >= 1: Jm[k, :] -= SL[k - 1, :]
    Jm = Jm.tocsr()
    # Bernstein mid coefficient 2 m_i - (g_i+g_{i+1})/2
    Bm = sps.lil_matrix((K, n))
    for i in range(K):
        Bm[i, mi(i)] = 2
        if gi(i) is not None: Bm[i, gi(i)] = -0.5
        if gi(i + 1) is not None: Bm[i, gi(i + 1)] = -0.5
    Bm = Bm.tocsr()
    # integral of g: sum over cells h (g_i + 4 m_i + g_{i+1})/6
    wint = np.zeros(n)
    for i in range(K):
        wint[mi(i)] += 4 * h[i] / 6
        if gi(i) is not None: wint[gi(i)] += h[i] / 6
        if gi(i + 1) is not None: wint[gi(i + 1)] += h[i] / 6
    return dict(K=K, n=n, N=N, Ga=Ga, Gb=Gb, Jm=Jm, Bm=Bm, wint=wint, rn=rn, wn=wn, x=x, M=M, gi=gi, mi=mi)

def solve(x, q=8, mono=True, drop=0.5, tol=1e-8, maxit=80, M0=6, tvonly=False, pin=None, verbose=False):
    B = build(x, q); K, n, N = B['K'], B['n'], B['N']; rn, wn = B['rn'], B['wn']
    Ga, Gb, Jm = B['Ga'], B['Gb'], B['Jm']
    if tvonly:
        # planted TV: min sum jumps + a.c. TV  -> use only |g''| a.c. part  (weights wn*|g2|)
        pass
    nvar = n + (K + 1) + N
    c = np.concatenate([np.zeros(n), (np.pi / 32) * x**3, wn * rn / 16])
    Ij = sps.identity(K + 1, format='csr')
    Aj = sps.vstack([sps.hstack([Jm, -Ij, sps.csr_matrix((K + 1, N))]), sps.hstack([-Jm, -Ij, sps.csr_matrix((K + 1, N))])]).tocsr()
    Bn = sps.hstack([B['Bm'], sps.csr_matrix((K, K + 1 + N))]).tocsr() if mono else None
    A_eq = np.concatenate([B['wint'], np.zeros(K + 1 + N)])[None, :]; b_eq = [-drop]
    bounds = [(None, None)] * n + [(0, None)] * (K + 1) + [(None, None)] * N
    if mono:
        # g_i<=0 and Bernstein mid <= 0
        bounds = [(None, 0)] * (K - 1) + [(None, None)] * K + [(0, None)] * (K + 1) + [(None, None)] * N
    psi = np.linspace(0, np.pi / 2, M0); g1, g2 = grad_A(np.cos(psi), np.sin(psi))
    I_all = []; C1 = []; C2 = []
    for s1 in (1, -1):
        for s2 in (1, -1):
            for k in range(M0):
                I_all.append(np.arange(N)); C1.append(np.full(N, s1 * g1[k])); C2.append(np.full(N, s2 * g2[k]))
    I_all = np.concatenate(I_all); C1 = np.concatenate(C1); C2 = np.concatenate(C2)
    t0 = time.time()
    for it in range(maxit):
        Acut = sps.diags(C1) @ Ga[I_all] + sps.diags(C2) @ Gb[I_all]
        T = sps.csr_matrix((-np.ones(len(I_all)), (np.arange(len(I_all)), I_all)), shape=(len(I_all), N))
        blocks = [Aj, sps.hstack([Acut, sps.csr_matrix((len(I_all), K + 1)), T])]
        if mono: blocks.append(Bn)
        A_ub = sps.vstack(blocks).tocsr()
        res = linprog(c, A_ub=A_ub, b_ub=np.zeros(A_ub.shape[0]), A_eq=sps.csr_matrix(A_eq), b_eq=np.array(b_eq), bounds=bounds, method='highs')
        if res.status != 0:
            print('status', res.status, res.message); return None
        z = res.x[:n]; e = res.x[n + K + 1:]
        a = Ga @ z; b = Gb @ z
        Aex = A_nu(a, b)
        tj = np.abs(Jm @ z)
        UB = np.sum(wn * rn / 16 * Aex) + np.sum((np.pi / 32) * x**3 * tj)
        LB = res.fun
        gap = (UB - LB) / UB
        if verbose: print(f'  it {it} rows {len(I_all)} LB {LB:.10g} UB {UB:.10g} gap {gap:.2e}')
        if gap < tol: break
        sel = np.where(Aex - e > 1e-4 * tol * np.maximum(Aex, 1e-300))[0]
        sel = sel[(abs(a[sel]) + abs(b[sel])) > 0]
        gg1, gg2 = grad_A(a[sel], b[sel])
        I_all = np.concatenate([I_all, sel]); C1 = np.concatenate([C1, gg1]); C2 = np.concatenate([C2, gg2])
    return dict(z=z, x=x, LB=LB, UB=UB, gap=gap, it=it, rows=len(I_all), t=time.time() - t0, B=B)

if __name__ == '__main__':
    for Delta in (1.8, 0.1):
        for K, p in [(16, 6), (32, 6), (64, 6), (128, 6)]:
            x = graded(1 - Delta / 2, 1 + Delta / 2, K, p)
            out = solve(x)
            print(f'Delta {Delta} K {K} p {p} cells {len(x)-1} L {out["UB"]:.8f} LB {out["LB"]:.8f} gap {out["gap"]:.1e} it {out["it"]} rows {out["rows"]} t {out["t"]:.1f}s', flush=True)
