import numpy as np, time, sys
import scipy.sparse as sps
from scipy.optimize import linprog
sys.path.insert(0, '/tmp/claude-1000/s/005386693662/scratchpad')
from pilot2 import mesh, make_space

NU = 96
U, WU = np.polynomial.legendre.leggauss(NU)
S2 = 1 - U**2

def A_nu(a, b):
    a = np.asarray(a, float)[..., None]; b = np.asarray(b, float)[..., None]
    return np.sum(WU * np.sqrt(a**2 * U**2 + b**2 * S2), axis=-1)

def grad_A(a, b):
    a = np.asarray(a, float)[..., None]; b = np.asarray(b, float)[..., None]
    s = np.sqrt(a**2 * U**2 + b**2 * S2)
    s = np.where(s == 0, 1.0, s)
    return np.sum(WU * a * U**2 / s, axis=-1), np.sum(WU * b * S2 / s, axis=-1)

def build(sp, mono=True):
    r = sp['r']
    Ga = sps.csr_matrix((8 * sp['G0'] + 2 * r[:, None] * sp['G1'])[:, sp['free']])
    Gb = sps.csr_matrix((4 * sp['G0'] + 6 * r[:, None] * sp['G1'] + r[:, None]**2 * sp['G2'])[:, sp['free']])
    return Ga, Gb

def solve(sp, M0=12, tol=1e-8, maxit=60, mono=True, drop=0.5, verbose=False, a_scale=1.0):
    free = sp['free']; nf = len(free); N = len(sp['r']); r = sp['r']
    Ga, Gb = build(sp)
    cobj = np.concatenate([np.zeros(nf), sp['wr'] * r / 16])
    Bint = (sp['wr'][:, None] * sp['G0'][:, free]).sum(0)
    A_eq = sps.csr_matrix(np.concatenate([Bint, np.zeros(N)])[None, :]); b_eq = [-drop]
    bounds = [(None, 0) if mono else (None, None)] * nf + [(0, None)] * N
    psi = np.linspace(0, np.pi / 2, M0)
    J0 = np.repeat(np.arange(N), M0 * 4)
    z1 = np.tile(np.cos(psi), N * 4); z2 = np.tile(np.sin(psi), N * 4)
    s1 = np.tile(np.repeat([1, 1, -1, -1], M0), N); s2 = np.tile(np.repeat([1, -1, 1, -1], M0), N)
    g1, g2 = grad_A(z1, z2)
    rowsJ, G1c, G2c, S1c, S2c = [J0], [g1], [g2], [s1], [s2]
    t0 = time.time()
    for it in range(maxit):
        Jc = np.concatenate(rowsJ); c1 = np.concatenate(G1c); c2 = np.concatenate(G2c); e1 = np.concatenate(S1c); e2 = np.concatenate(S2c)
        Acut = sps.diags(e1 * c1) @ Ga[Jc] + sps.diags(e2 * c2) @ Gb[Jc]
        T = sps.csr_matrix((-np.ones(len(Jc)), (np.arange(len(Jc)), Jc)), shape=(len(Jc), N))
        A_ub = sps.hstack([Acut, T]).tocsr()
        res = linprog(cobj, A_ub=A_ub, b_ub=np.zeros(len(Jc)), A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')
        if res.status != 0:
            print('LP status', res.status, res.message); return None
        d = res.x[:nf]
        a = Ga @ d; b = Gb @ d
        Aex = A_nu(a, b)
        UB = np.sum(sp['wr'] * r / 16 * Aex)
        LB = res.fun
        gap = (UB - LB) / UB
        if verbose:
            print(f'  it {it:2d} rows {len(Jc):7d} LB {LB:.10g} UB {UB:.10g} gap {gap:.2e} t {time.time()-t0:.1f}')
        if gap < tol:
            break
        # add tangent cuts at the current (a, b) where violated
        t = res.x[nf:]
        viol = Aex - t
        sel = np.where(viol > 1e-3 * tol * np.maximum(Aex, 1e-30) + 1e-300)[0]
        sel = sel[(np.abs(a[sel]) + np.abs(b[sel])) > 0]
        gg1, gg2 = grad_A(a[sel], b[sel])
        rowsJ.append(sel); G1c.append(gg1); G2c.append(gg2); S1c.append(np.where(a[sel] >= 0, 1, -1)); S2c.append(np.where(b[sel] >= 0, 1, -1))
        # cut: sigma1*gamma1*a + sigma2*gamma2*b with gamma from |a|,|b|
        G1c[-1] = np.abs(gg1); G2c[-1] = np.abs(gg2)
    return dict(d=d, LB=LB, UB=UB, gap=gap, it=it, a=a, b=b, nrows=len(Jc))

if __name__ == '__main__':
    Delta = float(sys.argv[1]); K = int(sys.argv[2]); p = int(sys.argv[3]); q = int(sys.argv[4])
    sp = make_space(mesh(1 - Delta / 2, 1 + Delta / 2, K, p), q)
    t0 = time.time()
    out = solve(sp, verbose=True)
    print('Delta', Delta, 'K', K, 'p', p, 'q', q, 'L', out['UB'], 'LB', out['LB'], 'thin-wall pi/4/Delta^2', np.pi / 4 / Delta**2, 'ratio', out['UB'] * Delta**2 / (np.pi / 4), 'time', time.time() - t0)
