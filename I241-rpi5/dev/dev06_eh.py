import sys, time, math
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import numpy as np, numba as nb
import evolve as ev, evolve_potential as ep, dn

c, hmode, h, dA, Xm, Xp = (float(v) for v in sys.argv[1:7])
Astar = {0.01: -7.04113e-7, 0.005: -1.77257e-7}[hmode]
A = Astar + dA
mem = ep.Member(c)
rc = 1.0
m = np.load(f"mode_c{c:g}_h{hmode:g}.npz")
dL, dR = m["dL"], m["dR"]
s = np.arange(dL.shape[1]) * hmode
rho_s, _, _ = ev.tortoise_rho(mem, rc, -s / ev.SQ2)
sel = (rho_s - mem.rh > 3e-4) & (rho_s - mem.rh < 3e-2)
coef = [np.polyfit(rho_s[sel] - mem.rh, dL[q, sel], 2) for q in range(3)]
zfit = 3e-3
Nm, Np = int(round(Xm / h)), int(round(Xp / h))
ds = ev.member_rays(mem, rc, Np, h)
R0 = ds.Sp + A * np.array([np.interp(np.arange(Np + 1) * h, np.arange(dR.shape[1]) * hmode, dR[q]) for q in range(3)])
rho_t, A_t, f_t = ev.tortoise_rho(mem, rc, -np.arange(Nm + 1) * h / ev.SQ2)

def left(eh):
    k = (rc - eh) / (rc - mem.rh)
    rho = eh + k * (rho_t - mem.rh)
    U = np.array([mem.R(rho), f_t - math.log(k), mem.phi(rho)])
    z = rho - mem.rh
    for q in range(3):
        U[q] += A * np.where(z > zfit, np.interp(rho, rho_s[::-1], dL[q, ::-1]), np.polyval(coef[q], z))
    return U, k, rho

@nb.njit(cache=True)
def cut(new, dnew, rmax):
    for i in range(new.shape[1]):
        if not dnew[i] and new[0, i] > rmax:
            dnew[i:] = True
            return i
    return -1

par = ev.params(mem)
eps = np.array([-1.0])
RMAX = 60.0

def run(eh, record=None):
    L, k, rho = left(eh)
    row = R0.copy()
    row[1] -= math.log(k)
    assert abs(row[1, 0] - L[1, 0]) < 1e-9, (row[:, 0], L[:, 0])
    new = np.empty_like(row)
    dead = np.zeros(Np + 1, np.bool_)
    dnew = np.zeros(Np + 1, np.bool_)
    for j in range(1, Nm + 1):
        new[:, 0] = L[:, j]
        dnew[0] = False
        ev.row_step(row, new, dead, dnew, h, h, par, eps, 0.05, 1e300, True)
        i = cut(new, dnew, RMAX)
        alive = np.where(~dnew)[0]
        last = int(alive[-1])
        if new[2, last] < -1.0:
            return "dS", j, last
        if record is not None:
            record(j, row, new, dead, dnew)
        row, new = new, row
        dead, dnew = dnew, dead
    return "out", Nm, -1

lo, hi = mem.rh - 100 * abs(A), mem.rh + 100 * abs(A)
assert run(lo)[0] == "dS" and run(hi)[0] == "out", (run(lo), run(hi))
t0 = time.time()
for it in range(60):
    mid = 0.5 * (lo + hi)
    if not (lo < mid < hi):
        break
    r = run(mid)
    if r[0] == "dS":
        lo = mid
    else:
        hi = mid
    if it % 5 == 0:
        print(it, mid, mid - mem.rh, r, hi - lo, time.time() - t0, flush=True)
print("EH", hi, hi - mem.rh, hi - lo)

# record along the last rows
recs = {}
def rec(j, row, new, dead, dnew):
    if j % int(round(2.5 / h)) == 0 or j == Nm:
        cc, up, um = ev.cell_arrays(row, new, h)
        r = cc[0]
        M = 0.5 * r * (1 + 2 * np.exp(cc[1]) * up[0] * um[0])
        alive = ~(dnew[:-1] | dnew[1:])
        recs[j] = (r, M, cc[2], up[0], um[0], alive)
run(hi, rec)
xs = [0, 10, 20, 30, 40, 50, 60, 70, 80, 99.9]
for j, (r, M, ph, up, um, alive) in recs.items():
    la = int(np.where(alive)[0][-1])
    print(f"x-={j*h:5.1f} last x+={la*h:5.1f} " + " ".join(f"[{x:g}: r={r[int(x/h)]:.4g} M={M[int(x/h)]:.4g} ph={ph[int(x/h)]:.2f}]" for x in xs if x < Xp and alive[int(x / h)]) + f" end r={r[la]:.4g} ph={ph[la]:.2f}")
