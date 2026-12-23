import sys, math, time
exec(open("dev05_eh.py").read().split("lo, hi = mem.rh")[0])
shift = float(sys.argv[7])   # rho_t - rho_h
RMAX = 1e5
MUT = sys.argv[8] if len(sys.argv) > 8 else ""
if MUT == "pot101":
    par[6] *= 1.01; par[7] *= 1.01
XS = [6, 8, 9]

def M1(r, side):
    rho = side * np.sqrt(np.maximum(r**2 - 1, 0))
    return 0.5 * r * (1 - mem.A(rho) * rho**2 / (1 + rho**2))

L, k, rho = left(mem.rh + shift)
row = R0.copy(); row[1] -= math.log(k)
if MUT == "nolnk":
    row[1] += math.log(k); L[1] += math.log(k)
new = np.empty_like(row); dead = np.zeros(Np + 1, np.bool_); dnew = np.zeros(Np + 1, np.bool_)
idx = [int(round(x / h)) for x in XS]
cols = np.full((len(XS), 5, Nm + 1), np.nan)
for j in range(1, Nm + 1):
    new[:, 0] = L[:, j]; dnew[0] = False
    ev.row_step(row, new, dead, dnew, h, h, par, eps, 0.05, 1e300, True)
    cut(new, dnew, RMAX)
    for n, i in enumerate(idx):
        if i < Np + 1 and not (dnew[i] or dnew[i - 1] or dead[i] or dead[i - 1]):
            r = 0.25 * (row[0, i - 1] + row[0, i] + new[0, i - 1] + new[0, i])
            f = 0.25 * (row[1, i - 1] + row[1, i] + new[1, i - 1] + new[1, i])
            ph = 0.25 * (row[2, i - 1] + row[2, i] + new[2, i - 1] + new[2, i])
            rp = (row[0, i] - row[0, i - 1] + new[0, i] - new[0, i - 1]) / (2 * h)
            rm = (new[0, i] - row[0, i] + new[0, i - 1] - row[0, i - 1]) / (2 * h)
            cols[n, :, j] = r, f, ph, rp, rm
    row, new = new, row; dead, dnew = dnew, dead
for n, x in enumerate(XS):
    r, f, ph, rp, rm = cols[n]
    ok = np.isfinite(r)
    M = 0.5 * r * (1 + 2 * np.exp(f) * rp * rm)
    jt = int(np.nanargmin(r))
    ext = ok & (np.arange(len(r)) <= jt); inn = ok & (np.arange(len(r)) > jt)
    de = np.abs(M[ext] / M1(r[ext], 1) - 1); di = np.abs(M[inn] / M1(r[inn], -1) - 1) if inn.any() else np.array([0.0])
    e5 = ok & (np.arange(len(r)) * h <= 5)
    print(f"x+={x:3}: throat x-={jt*h:.2f} r={r[jt]:.5f} phi={ph[jt]:+.4f} | ext(x-<=5) {np.abs(M[e5]/M1(r[e5],1)-1).max():.2e} | ext all {de.max():.2e} | int {di.max():.2e} n={inn.sum()} r_end={r[np.where(ok)[0].max()]:.4f}")
