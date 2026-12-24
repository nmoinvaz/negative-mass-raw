import sys, math
sys.argv = ["x", "--raw=/tmp/claude-1000/s/843924826223/scratchpad/dev2/raw"]
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import numpy as np
import evolve_endstate as es

own = es.delta
def common(c, h, X=es.XDELTA, Y=es.YEXT, own_=False):
    dR, dL = own(c, 0.01, X, Y)
    out = []
    for a in (dR, dL):
        xs = np.arange(a.shape[1]) * 0.01
        x = np.arange(int(round(xs[-1] / h)) + 1) * h
        out.append(np.array([np.interp(x, xs, row) for row in a]))
    return out[0], out[1]

mine = {(h, d): out for c, h, d, out in es.stored_cases() if c == -1.5}
es.delta = common
es.RAW = "/tmp/claude-1000/s/843924826223/scratchpad/dev2/raw_common"
b = es.case(-1.5, 0.02, 1e-4)
a = mine[(0.01, 1e-4)]
for label, o in (("own delta-hat", mine[(0.02, 1e-4)]), ("delta-hat of h = 0.01 on both", b)):
    print(f"h = 0.02 against h = 0.01, {label}:")
    for x, y in zip(es.columns(o, es.SLICES), es.columns(a, es.SLICES)):
        print(f"   x+ = {x.want:6g}: min r rel diff {x.r_min / y.r_min - 1:+.2e}   M at equal r, max rel diff {es.fmt(es.at_equal_r(y, x))}")
