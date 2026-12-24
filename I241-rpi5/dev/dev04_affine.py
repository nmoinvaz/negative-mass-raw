import sys, time, math
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import numpy as np
import evolve as ev, evolve_potential as ep, dn

c, hmode, h, dA, X = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
tol = float(sys.argv[6]) if len(sys.argv) > 6 else 0.02
Astar = {0.01: -7.04113e-7, 0.005: -1.77257e-7}[hmode]
A = Astar + dA
mem = ep.Member(c)
rc = 1.0
Ac = float(mem.A(rc))
m = np.load(f"mode_c{c:g}_h{hmode:g}.npz")
dL, dR = m["dL"], m["dR"]
s = np.arange(dL.shape[1]) * hmode
rho_s, _, _ = ev.tortoise_rho(mem, rc, -s / ev.SQ2)
# continuation: linear in rho below rho_fit, fitted where the mode is clean
sel = (rho_s - mem.rh > 3e-4) & (rho_s - mem.rh < 3e-2)
coef = [np.polyfit(rho_s[sel] - mem.rh, dL[q, sel], 2) for q in range(3)]
zfit = 3e-3

def dhat(rho):
    z = rho - mem.rh
    if z > zfit:
        return np.array([np.interp(rho, rho_s[::-1], dL[q, ::-1]) for q in range(3)])
    return np.array([np.polyval(coef[q], z) for q in range(3)])

def left(U):
    rho = rc - Ac / ev.SQ2 * U
    v = np.array([mem.R(rho), -math.log(Ac), mem.phi(rho)], float)
    return v + A * dhat(rho), rho

N = int(round(X / h))
ds = ev.member_rays(mem, rc, N, h)
row = ds.Sp + A * np.array([np.interp(np.arange(N + 1) * h, np.arange(dR.shape[1]) * hmode, dR[q]) for q in range(3)])
par = ev.params(mem)
eps = np.array([-1.0])
dead = np.zeros(N + 1, np.bool_)
new = np.empty_like(row)
dnew = np.zeros(N + 1, np.bool_)
U, hm, j = 0.0, h, 0
RCTRL = 30.0
RMAX = 60.0
t0 = time.time()
out = []
nextp = 0.0
plast = N
while True:
    v, rho = left(U + hm)
    new[:, 0] = v
    dnew[0] = False
    ev.row_step(row, new, dead, dnew, h, hm, par, eps, 0.05, 1e300, True)
    big = np.where(~dnew & (new[0] > RMAX))[0]
    if len(big):
        dnew[big[0]:] = True
    ok = ~(dead | dnew) & (row[0] < RCTRL) & (new[0] < RCTRL)
    d = max(np.abs(new[q] - row[q])[ok].max() for q in range(3))
    if d > tol and hm > 1e-13:
        hm *= 0.5
        continue
    j += 1
    U += hm
    row, new = new, row
    dead, dnew = dnew, dead
    alive = np.where(~dead)[0]
    last = int(alive.max()) if len(alive) else 0
    r = row[0]
    cut = last < N
    why = ""
    if cut:
        k = last + 1
        why = f"CUT r={row[0,last]:.3f} e^-f={math.exp(-row[1,last]):.3g} phi={row[2,last]:.4f} rmin={row[0,:last+1].min():.4f}"
    if U >= nextp or (abs(last - plast) > 0.08 * N + 5):
        nextp = U + float(sys.argv[8])
        cen = lambda i: (0.25 * (new[:, i] + new[:, i + 1] + row[:, i] + row[:, i + 1]), (new[:, i + 1] + row[:, i + 1] - new[:, i] - row[:, i]) / (2 * h), (row[:, i] + row[:, i + 1] - new[:, i] - new[:, i + 1]) / (2 * hm))
        def M(i):
            cc, up, um = cen(i)
            return cc[0], 0.5 * cc[0] * (1 + 2 * math.exp(cc[1]) * up[0] * um[0])
        ii = [int(x / h) for x in (5, 10, 20, 30, X - 0.05)]
        print(f"j={j:6d} U={U:.9f} rho0={rho:.6f} hm={hm:.1e} x+={last*h:6.2f} " +
              " ".join(f"r{int(i*h)}={M(i)[0]:.3f},M={M(i)[1]:.4f}" for i in ii if i < last) + " " + why, flush=True)
        plast = last
    if d < 0.25 * tol and hm < h:
        hm = min(h, 2 * hm)
    if rho < mem.rh - float(sys.argv[7] if len(sys.argv) > 7 else 1.5) or j > 400000 or time.time() - t0 > 500 or (hm <= 2e-13 and d > tol):
        break
print("end", j, U, rc - Ac / ev.SQ2 * U, mem.rh, time.time() - t0)
