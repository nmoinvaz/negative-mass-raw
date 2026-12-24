import sys, math
exec(open("/tmp/claude-1000/s/843924826223/scratchpad/dev2/common.py").read().split("own = es.delta")[0])
ev, ep, SQ2 = es.ev, es.ep, es.SQ2
import glob, os
for c in (-1.5, -1.0):
    mem = ep.Member(c)
    d = {h: es.delta(c, h, own=True) for h in (0.02, 0.01, 0.005) if h > 0.005 or c == -1.5}
    for side, name in ((0, "outgoing"), (1, "ingoing")):
        x = np.array([0.0, 2.0, 5.0, 10.0, 20.0, 35.0, 50.0])
        rows = {}
        sign = 1.0 if side == 0 else -1.0
        rho = ev.tortoise_rho(mem, es.RC, sign * x / SQ2)[0]
        for h, pair in d.items():
            a = pair[side]
            k = np.clip(np.round(x / h).astype(int), 0, a.shape[1] - 1)
            R = mem.R(rho)
            Y = a[0, k] - rho * R / SQ2 * a[2, k]
            rows[h] = (a[:, k], Y)
        print(f"c = {c:g}, {name}: x = {x.tolist()}")
        for h, (a, Y) in rows.items():
            print(f"   h = {h:g}: Y/Y(h=0.01) - 1 = " + " ".join(f"{v:+.1e}" for v in Y / rows[0.01][1] - 1)
                  + "    dphi = " + " ".join(f"{v:.3f}" for v in a[2]))
        for h in d:
            if h != 0.01:
                dr, dphi = rows[h][0][0] - rows[0.01][0][0], rows[h][0][2] - rows[0.01][0][2]
                print(f"   diff h = {h:g}: dphi = " + " ".join(f"{v:+.3f}" for v in dphi) + "   dr - rho R/sqrt2 dphi = "
                      + " ".join(f"{v:+.1e}" for v in dr - rho * mem.R(rho) / SQ2 * dphi))
