import sys, math, time
exec(open("dev05_eh.py").read().split("lo, hi = mem.rh")[0])

def ray(eh, rec=False):
    L, k, rho = left(eh)
    row = R0.copy(); row[1] -= math.log(k)
    new = np.empty_like(row); dead = np.zeros(Np + 1, np.bool_); dnew = np.zeros(Np + 1, np.bool_)
    for j in range(1, Nm + 1):
        new[:, 0] = L[:, j]; dnew[0] = False
        ev.row_step(row, new, dead, dnew, h, h, par, eps, 0.05, 1e300, True)
        cut(new, dnew, 1e3)
        if j < Nm:
            row, new = new, row; dead, dnew = dnew, dead
    ph = new[2]
    bad = dnew | (ph < -0.3) | (ph > 1.0)
    i = int(np.argmax(bad)) if bad.any() else Np
    fate = "none" if not bad.any() else ("dS" if (dnew[i] or ph[i] < -0.3) else "out")
    if rec:
        return fate, i * h, row, new
    return fate, i * h

lo, hi = mem.rh - 1e-2, mem.rh + 100 * abs(A)
a, b = ray(lo), ray(hi)
print("ends", a, b)
assert a[0] == "dS" and b[0] == "out"
t0 = time.time()
for it in range(60):
    mid = 0.5 * (lo + hi)
    if not (lo < mid < hi):
        break
    f = ray(mid)
    if f[0] == "dS":
        lo, xl = mid, f[1]
    elif f[0] == "out":
        hi, xh = mid, f[1]
    else:
        print("undecided at", repr(mid)); break
print(f"h={h} eh {hi!r} shift {hi - mem.rh:.9f} it {it} time {time.time() - t0:.1f} leave at x+: dS side {xl} out side {xh}")
for eh in (lo, hi):
    fate, xf, prow, row = ray(eh, rec=True)
    cc, up, um = ev.cell_arrays(prow, row, h)
    F = 1 - (1 + 2 * np.exp(cc[1]) * up[0] * um[0])
    F = -2 * np.exp(cc[1]) * up[0] * um[0]
    print(fate, xf)
    for x in (0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 25, 30, 35, 40, 50, 60):
        if x < Xp and x < xf + 4:
            i = int(x / h)
            print(f"  x+={x:3d} r={row[0, i]:.5f} phi={row[2, i]:.5f} F={F[i]:+.3e} r+={up[0][i]:+.3e} r-={um[0][i]:+.3e}")
