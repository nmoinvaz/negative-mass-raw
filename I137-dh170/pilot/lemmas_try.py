import sys, time
sys.path.insert(0, "/home/nathan/Source/negative-mass-i137/notes/warp")
from fractions import Fraction as Fr
import he_type3_count as H
WALLS = {"Le": (8, 1), "Rodal": (4, 5)}
t = time.time()
H.P_table()
print("tables %.1f s" % (time.time() - t), flush=True)
for name in sys.argv[1].split(","):
    sig, Rb = WALLS[name]
    for vs in sys.argv[2].split(","):
        v = Fr(vs)
        out = []
        for zs in (Fr(1, 4), Fr(1, 8), Fr(1, 16), Fr(1, 32)):
            wl = H.Wall("x", sig, Rb, v, zs, 40, [])
            ok, msg = H.small_P_lemma(wl)
            if ok: break
        zt = 40
        m = 0
        while m < 70:
            wl.zt = Fr(40 * 2 ** m)
            ok1, m1 = H.tail_P_lemma(wl)
            ok2, m2 = H.tail_Y_lemma(wl)
            if ok1 and ok2: break
            m += 1
        print("%s v=%s: z_s=%s small=%s | z_t=40*2^%d = %.3g P=%s Y=%s" % (name, vs, zs, ok, m, 40 * 2 ** m, ok1, ok2), flush=True)
