import sys, math, time
exec(open("dev05_eh.py").read().split("lo, hi = mem.rh")[0])
RMAX = 1e3

def go(eh, want=None):
    L, k, rho = left(eh)
    row = R0.copy(); row[1] -= math.log(k)
    new = np.empty_like(row); dead = np.zeros(Np + 1, np.bool_); dnew = np.zeros(Np + 1, np.bool_)
    out = {}
    for j in range(1, Nm + 1):
        new[:, 0] = L[:, j]; dnew[0] = False
        ev.row_step(row, new, dead, dnew, h, h, par, eps, 0.05, 1e300, True)
        cut(new, dnew, RMAX)
        if dnew[-1]:
            return "dS", j
        if want and j in want:
            out[j] = (row.copy(), new.copy(), dnew.copy())
        row, new = new, row; dead, dnew = dnew, dead
    return ("out", out)

lo, hi = mem.rh - 1e-2, mem.rh + 100 * abs(A)
assert go(lo)[0] == "dS" and go(hi)[0] == "out"
t0 = time.time()
for it in range(60):
    mid = 0.5 * (lo + hi)
    if not (lo < mid < hi):
        break
    if go(mid)[0] == "dS":
        lo = mid
    else:
        hi = mid
print(f"h={h} separatrix parameter {hi!r} shift {hi - mem.rh:.9f} runs {it} time {time.time() - t0:.1f}")
_, out = go(hi, want={int(round(x / h)) for x in (5, 10, 12.5, 15, 17.5, 20, 25)})
for j, (row, new, dnew) in sorted(out.items()):
    cc, up, um = ev.cell_arrays(row, new, h)
    r = cc[0]; w = 2 * np.exp(cc[1]) * up[0] * um[0]
    print(f"x-={j*h:5.1f} " + " ".join(f"[{x}: r={r[int(x/h)]:.4g} F={1 - 2*(0.5*r[int(x/h)]*(1+w[int(x/h)]))/r[int(x/h)]:.4g} ph={cc[2][int(x/h)]:.3f} s={'+' if up[0][int(x/h)]>0 else '-'}{'+' if um[0][int(x/h)]>0 else '-'}]" for x in (10, 20, 40, 80, 119) if x < Xp))
