import sys, math
exec(open("dev05_eh.py").read().split("lo, hi = mem.rh")[0])
eh = float(sys.argv[7]); RMAX = float(sys.argv[8]); tag = sys.argv[9]
L, k, rho = left(eh)
row = R0.copy(); row[1] -= math.log(k)
new = np.empty_like(row); dead = np.zeros(Np + 1, np.bool_); dnew = np.zeros(Np + 1, np.bool_)
step = max(1, Np // 800)
js = list(range(0, Nm + 1, max(1, Nm // 500)))
S = {q: np.full((len(js), Np // step + 1), np.nan) for q in ("r", "phi", "cls", "M")}
kk = 0
for j in range(1, Nm + 1):
    new[:, 0] = L[:, j]; dnew[0] = False
    ev.row_step(row, new, dead, dnew, h, h, par, eps, 0.05, 1e300, True)
    cut(new, dnew, RMAX)
    if j in js:
        kk = js.index(j)
        r = new[0].copy(); ph = new[2].copy()
        r[dnew] = np.nan; ph[dnew] = np.nan
        rp = np.gradient(r, h); rm = (new[0] - row[0]) / h; rm[dnew | dead] = np.nan
        M = 0.5 * r * (1 + 2 * np.exp(new[1]) * rp * rm)
        S["r"][kk] = r[::step]; S["phi"][kk] = ph[::step]; S["M"][kk] = M[::step]
        S["cls"][kk] = np.where(np.isnan(rp + rm), np.nan, (rp > 0) * 2 + (rm > 0))[::step]
    row, new = new, row; dead, dnew = dnew, dead
np.savez(f"map_{tag}.npz", xm=np.array(js) * h, xp=np.arange(0, Np + 1, step) * h, **S)
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
fig, ax = plt.subplots(2, 2, figsize=(14, 11))
ext = [0, Xp, 0, Xm]
for a, (name, data, kw) in zip(ax.flat, [("log10 r", np.log10(S["r"]), {}), ("phi/(pi/sqrt2)", S["phi"] / (math.pi / math.sqrt(2)), dict(vmin=-1.1, vmax=1.1, cmap="RdBu_r")),
                                         ("signs: 2*(r+>0)+(r->0)", S["cls"], dict(cmap="viridis", vmin=0, vmax=3)), ("log10 |M|", np.log10(np.abs(S["M"])), {})]):
    im = a.imshow(data, origin="lower", aspect="auto", extent=ext, interpolation="nearest", **kw)
    a.set_title(name); a.set_xlabel("x+"); a.set_ylabel("x-"); fig.colorbar(im, ax=a)
fig.tight_layout(); fig.savefig(f"map_{tag}.png", dpi=80)
