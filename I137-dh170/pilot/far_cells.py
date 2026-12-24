import sys, time, pickle
sys.path.insert(0, "/home/nathan/Source/negative-mass-i137/notes/warp")
import mpmath as mp
import he_type3_speeds as S
H = S.H
from fractions import Fraction as Fr
name, v = sys.argv[1], Fr(sys.argv[2])
S.set_dps(50)
wl, msg = S.lemmas(name, v)
print("lemmas", wl.zs, wl.zt)
pr = H.real_prob(wl)
got = []
orig = H.classify_cell
def fake(pr_, ca, cb, wlim=(0, 1), diag=H.W_DIAG):
    got.append((ca, cb))
    return dict(points=[], unresolved=[], disjoint=True)
H.classify_cell = fake
t0 = time.time()
c = S.core(pr, H.g_fun(wl), H.yn_fun(wl), S.piece_edges(wl.zs, wl.zt))
print("cover", c["status"], c["why"], round(time.time() - t0, 1), "s; cells", c.get("cells") and [(a, mp.nstr(x, 12), mp.nstr(y, 12)) for a, x, y in c["cells"]])
pickle.dump([(str(a), str(b)) for a, b in got], open(sys.argv[3], "wb"))
