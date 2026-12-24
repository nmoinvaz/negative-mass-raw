import sys, math, time
exec(open("dev05_eh.py").read().split("lo, hi = mem.rh")[0])
shift = float(sys.argv[7]); MUT = sys.argv[8] if len(sys.argv) > 8 else ""
A = {0.02: -2.85416e-6, 0.01: -7.04113e-7}[h] + dA
ds_ = ds; R0 = ds.Sp + A * np.array([np.interp(np.arange(Np + 1) * h, np.arange(dR.shape[1]) * hmode, dR[q]) for q in range(3)])
XE = [5.0, 10.0, 20.0]
EV = [(xp, xm) for xp in XE for xm in XE]

def cc(row, new, i):
    r = 0.25 * (row[0, i - 1] + row[0, i] + new[0, i - 1] + new[0, i])
    f = 0.25 * (row[1, i - 1] + row[1, i] + new[1, i - 1] + new[1, i])
    ph = 0.25 * (row[2, i - 1] + row[2, i] + new[2, i - 1] + new[2, i])
    rp = (row[0, i] - row[0, i - 1] + new[0, i] - new[0, i - 1]) / (2 * h)
    rm = (new[0, i] - row[0, i] + new[0, i - 1] - row[0, i - 1]) / (2 * h)
    return r, ph, 0.5 * r * (1 + 2 * math.exp(f) * rp * rm)

# 217's own path: tortoise gauge (k = 1), evolve.mode_rays and evolve.rows_iter
N7 = int(round(25 / h))
d7 = ev.mode_rays(mem, rc, N7, h, A, np.array([np.interp(np.arange(N7 + 1) * h, np.arange(dR.shape[1]) * hmode, dR[q]) for q in range(3)]),
                  np.array([np.interp(np.arange(N7 + 1) * h, np.arange(dL.shape[1]) * hmode, dL[q]) for q in range(3)]))
ref = {}
for j, old, new, dold, dnew in ev.rows_iter(d7, par):
    for xp, xm in EV:
        if j == int(round(xm / h)):
            ref[(xp, xm)] = cc(old, new, int(round(xp / h)) + 1)
# ours
xfine = np.linspace(0, 30, 600001)
zfine = ev.tortoise_rho(mem, rc, -xfine / ev.SQ2)[0] - mem.rh
L, k, rho = left(mem.rh + shift)
row = R0.copy(); row[1] -= math.log(k)
if MUT == "nolnk":
    row[1] += math.log(k); L[1] += math.log(k)
new = np.empty_like(row); dead = np.zeros(Np + 1, np.bool_); dnew = np.zeros(Np + 1, np.bool_)
want = {}
for xp, xm in EV:
    xmc = xm + 0.5 * h
    z7 = float(np.interp(xmc, xfine, np.log(zfine)))
    z7 = math.exp(z7)
    zo = (z7 - shift) / k
    Xo = float(np.interp(-math.log(zo), -np.log(zfine), xfine))
    m0 = int(math.floor(Xo / h - 0.5))
    want[(xp, xm)] = (Xo, m0)
got = {key: {} for key in EV}
for j in range(1, Nm + 1):
    new[:, 0] = L[:, j]; dnew[0] = False
    ev.row_step(row, new, dead, dnew, h, h, par, eps, 0.05, 1e300, True)
    cut(new, dnew, 1e5)
    for key, (Xo, m0) in want.items():
        m = j - 1
        if m0 - 1 <= m <= m0 + 2:
            got[key][m] = cc(row, new, int(round(key[0] / h)) + 1)
    row, new = new, row; dead, dnew = dnew, dead
worst = 0
for key, (Xo, m0) in want.items():
    xs = (np.arange(m0 - 1, m0 + 3) + 0.5) * h
    V = np.array([got[key][m] for m in range(m0 - 1, m0 + 3)])
    val = []
    for q in range(3):
        c_ = np.polyfit(xs - Xo, V[:, q], 3); val.append(c_[-1])
    a, b = np.array(val), np.array(ref[key])
    d = np.abs(a - b) / np.maximum(np.abs(b), [1, 1, 1e-30])
    worst = max(worst, d.max())
    print(f"x+={key[0]:4} x-={key[1]:4} X-={Xo:8.4f} | r {b[0]:9.5f} phi {b[1]:+.5f} M {b[2]:.6f} | rel diff r {d[0]:.2e} phi {d[1]:.2e} M {d[2]:.2e}")
print("h", h, "worst", worst)
