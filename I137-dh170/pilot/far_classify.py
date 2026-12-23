import sys, time, pickle
sys.path.insert(0, "/home/nathan/Source/negative-mass-i137/notes/warp")
import mpmath as mp
import he_type3_speeds as S
H = S.H
from fractions import Fraction as Fr
name, v, pk, idx, dps = sys.argv[1], Fr(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
depth = int(sys.argv[6]) if len(sys.argv) > 6 else 200
S.set_dps(50)
wl50, _ = S.lemmas(name, v)
cells = pickle.load(open(pk, "rb"))
S.set_dps(dps)
mp.mp.dps = max(dps, 60)
wl = S.make_wall(name, v, wl50.zs, wl50.zt)
pr = H.real_prob(wl)
ca, cb = (mp.mpf(x) for x in cells[idx])
print("cell", mp.nstr(ca, 30), mp.nstr(cb - ca, 5), "dps", dps, flush=True)
H.prune.__defaults__ = (depth, 30000)
t0 = time.time()
res = H.classify_cell(pr, ca, cb)
print("took %.1f s: points %d unresolved %d disjoint %s" % (time.time() - t0, len(res["points"]), len(res["unresolved"]), res["disjoint"]))
for p in res["points"]:
    a, b, c, d = p["box"]
    print(" box z [%s] w [%s] width_w %s inw %s tnz %s adm %s" % (mp.nstr(a, 25), mp.nstr(c, 25), mp.nstr(d - c, 3), p["inw"], p["tnz"], p["adm"]))
for u in res["unresolved"][:3]:
    print(" unres", [mp.nstr(x, 20) for x in u], mp.nstr(u[1] - u[0], 3), mp.nstr(u[3] - u[2], 3))
