import sys, math, time
exec(open("dev05_eh.py").read().split("lo, hi = mem.rh")[0])
RMAX = float(sys.argv[7]); tag = sys.argv[8]
XS = [10, 20, 40, 60, 80, 100, 119.5]

def go(eh, rec=False):
    L, k, rho = left(eh)
    row = R0.copy(); row[1] -= math.log(k)
    new = np.empty_like(row); dead = np.zeros(Np + 1, np.bool_); dnew = np.zeros(Np + 1, np.bool_)
    idx = [int(round(x / h)) for x in XS]
    cols = np.full((len(XS), 5, Nm + 1), np.nan) if rec else None
    for j in range(1, Nm + 1):
        new[:, 0] = L[:, j]; dnew[0] = False
        ev.row_step(row, new, dead, dnew, h, h, par, eps, 0.05, 1e300, True)
        cut(new, dnew, RMAX)
        if dnew[-1] and not rec:
            return "dS"
        if rec:
            for n, i in enumerate(idx):
                if i < Np + 1 and not (dnew[i] or dnew[i - 1] or dead[i] or dead[i - 1]):
                    r = 0.25 * (row[0, i - 1] + row[0, i] + new[0, i - 1] + new[0, i])
                    f = 0.25 * (row[1, i - 1] + row[1, i] + new[1, i - 1] + new[1, i])
                    ph = 0.25 * (row[2, i - 1] + row[2, i] + new[2, i - 1] + new[2, i])
                    rp = (row[0, i] - row[0, i - 1] + new[0, i] - new[0, i - 1]) / (2 * h)
                    rm = (new[0, i] - row[0, i] + new[0, i - 1] - row[0, i - 1]) / (2 * h)
                    cols[n, :, j] = r, f, ph, rp, rm
        row, new = new, row; dead, dnew = dnew, dead
    return cols if rec else "out"

lo, hi = mem.rh - 1e-2, mem.rh + 100 * abs(A)
assert go(lo) == "dS" and go(hi) == "out"
t0 = time.time()
for it in range(60):
    mid = 0.5 * (lo + hi)
    if not (lo < mid < hi):
        break
    if go(mid) == "dS":
        lo = mid
    else:
        hi = mid
print(f"h={h} rho* {hi!r} shift {hi - mem.rh:.9f} it {it} time {time.time() - t0:.1f}")
cols = go(hi, rec=True)
np.savez(f"cols_{tag}.npz", XS=np.array(XS), cols=cols, h=h, eh=hi, c=mem.c, K=mem.K)
