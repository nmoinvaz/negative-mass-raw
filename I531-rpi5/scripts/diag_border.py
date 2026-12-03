"""
#531 development diagnostic: why is the equilibrated bordered Newton matrix still singular to working precision at
(L, N) = (70, 631), l = 3, mini boson star, when #528's D8 gives sigma_(n-1)/sigma_1 = 4.5e-7 for the equilibrated M?

At s (default: #6's s_3a) it prints
  * singular values of the equilibrated M (largest, the four smallest) and the ratios;
  * singular values of the equilibrated bordered matrix B = [[M, Mp z], [c^H, 0]] built as Problem.solve builds it,
    z the smallest right singular vector of M normalized by c^H z = 1;
  * the eigenvalue slope |u^H Me' y| (u, y: unit singular vectors of the scaled M, Me' the scaled central difference)
    against ||Me'||_2 estimated by the norm of Me' y, and the weights of u and y on the three boundary rows / columns;
  * the relative change of the outgoing log-derivative R(s) when the Riccati tolerance is loosened 1e-13 -> 1e-11.
usage: python diag_border.py --N 631 --L 70 [--ell 3] [--s RE,IM]
"""
import argparse, sys, os, time
import numpy as np
import scipy.linalg as sla
sys.path.insert(0, os.path.expanduser('~/Source/negative-mass-i531/phase2/nonradial'))
import indep_polar501 as ip

ap = argparse.ArgumentParser()
ap.add_argument('--case', default='mini'); ap.add_argument('--ell', type=int, default=3)
ap.add_argument('--N', type=int, default=631); ap.add_argument('--L', type=float, default=70.0)
ap.add_argument('--s', default='-1.062289865e-07,0.133217383804')
a = ap.parse_args()
s = complex(*(float(v) for v in a.s.split(',')))
t0 = time.time()
P = ip.Problem(ip.load_bg(a.case), ell=a.ell, N=a.N, L=a.L, rfar=2000.0)
nh = P.nh; n = 7 * nh
M = P.assemble(s)
rs, cs = ip.equilibration(M)
Me = (rs[:, None] * M) * cs[None, :]
U, sv, Vh = sla.svd(Me)
print(f"n = {n}  s = {s}  [{time.time() - t0:.0f}s]")
print("equilibrated M: sigma_1 = %.3e; smallest five: %s" % (sv[0], " ".join(f"{x:.3e}" for x in sv[-5:])))
print("ratios sigma_k / sigma_1 for k = n, n-1, n-2: %.2e %.2e %.2e" % (sv[-1] / sv[0], sv[-2] / sv[0], sv[-3] / sv[0]))
u = U[:, -1]; y = Vh[-1].conj()
z = cs * y
rng = np.random.default_rng(1)
cvec = rng.normal(size=n) + 1j * rng.normal(size=n)
z = z / (cvec.conj() @ z)
h = 1e-6 * max(abs(s), 1e-3)
Mp = (P.assemble(s + h) - P.assemble(s - h)) / (2 * h)
Mpe = (rs[:, None] * Mp) * cs[None, :]
slope = abs(u.conj() @ (Mpe @ y))
print(f"eigenvalue slope |u^H Me' y| = {slope:.3e}; ||Me' y|| = {np.linalg.norm(Mpe @ y):.3e}; ratio {slope / np.linalg.norm(Mpe @ y):.3e}")
d0, d1, d2 = P.drop
bnd_rows = [d0 * nh, d1 * nh, d2 * nh]
print("weight of the left vector u on the three boundary rows: " + " ".join(f"{abs(u[r]):.3e}" for r in bnd_rows) +
      f"  (max |u| {np.abs(u).max():.3e} at row {int(np.abs(u).argmax())} = comp {int(np.abs(u).argmax()) // nh}, node {int(np.abs(u).argmax()) % nh})")
print("weight of the right vector y by component (2-norm): " + " ".join(f"{np.linalg.norm(y[i * nh:(i + 1) * nh]):.3e}" for i in range(7)))
print("weight of the left vector u by component (2-norm):  " + " ".join(f"{np.linalg.norm(u[i * nh:(i + 1) * nh]):.3e}" for i in range(7)))
# bordered matrix as Problem.solve builds it
big = np.zeros((n + 1, n + 1), dtype=complex)
big[:n, :n] = M; big[:n, n] = Mp @ z; big[n, :n] = cvec.conj()
rb, cb = ip.equilibration(big)
Be = (rb[:, None] * big) * cb[None, :]
sb = sla.svdvals(Be)
print("equilibrated bordered B: sigma_1 = %.3e; smallest five: %s" % (sb[0], " ".join(f"{x:.3e}" for x in sb[-5:])))
print("ratio sigma_min / sigma_1 = %.2e   (LAPACK rcond warning in the solve was ~1.6e-16)" % (sb[-1] / sb[0]))
print("scalings of the bordered matrix: row scale min/max %.2e %.2e, col scale min/max %.2e %.2e; border column scale %.2e, border row scale %.2e"
      % (rb.min(), rb.max(), cb.min(), cb.max(), cb[n], rb[n]))
# Riccati tolerance
import scipy.integrate as si
Mx = P.M; R13, _ = ip.zerilli_logderiv(s, Mx, a.ell, a.L, 2000.0)
orig = si.solve_ivp
def loose(*args, **kw):
    kw['rtol'] = 1e-11; kw['atol'] = 1e-16
    return orig(*args, **kw)
ip.solve_ivp = loose
R11, _ = ip.zerilli_logderiv(s, Mx, a.ell, a.L, 2000.0)
ip.solve_ivp = orig
print(f"outgoing log-derivative R(s): {R13}; |R(rtol 1e-11) - R(rtol 1e-13)| / |R| = {abs(R11 - R13) / abs(R13):.2e}")
print(f"done [{time.time() - t0:.0f}s]")
