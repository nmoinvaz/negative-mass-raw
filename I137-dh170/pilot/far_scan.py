import sys
sys.path.insert(0, "/home/nathan/Source/negative-mass-i137/notes/warp")
import mpmath as mp
import he_type3_speeds as S
H = S.H
S.set_dps(50)
from fractions import Fraction as Fr
wl = S.make_wall("Le", Fr(1, 500), Fr(1, 4), Fr(5120))
mp.mp.dps = 50
zs = [mp.mpf(40) * mp.mpf(2) ** (mp.mpf(k) / 8) for k in range(0, 8 * 7 + 1)]
prev = None
for z in zs:
    p = S.tanh_P(wl, z)
    y = S.tanh_y(wl, z)
    s = 1 if p > 0 else -1
    sy = 1 if y > 0 else -1
    flag = "" if prev is None or prev == (s, sy) else "  <-- change"
    print("z=%9.2f  signP=%+d signY=%+d  P=%s%s" % (z, s, sy, mp.nstr(p, 5), flag))
    prev = (s, sy)
