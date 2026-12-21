import sys, json, os
sys.path.insert(0, '/home/nathan/Source/negative-mass-i116/phase2/nonradial')
import numpy as np
import taylor_polar as TP
import near_axis_i116 as N
TP.CBIN = N.DEFAULT_BIN
stars = json.load(open(os.path.expanduser('~/Source/negative-mass-raw/I116-rpi5/stars.json')))
bx = next(b for b in N.BOXES if b['name'] == 'mini_z4')
rs = N.box_rs(bx, stars)
F, srv = N.crate_F(bx, stars, 'f64', '/tmp/claude-1000/s/574787235654/scratchpad/mini_zero.jsonl', rs, __import__('time').time())
try:
    xs = float(sys.argv[1]) if len(sys.argv) > 1 else -4e-6
    ys = np.linspace(0.1396, 0.1466, 71)
    for y in ys:
        d = F(complex(xs, y))
        print(f"{y:.5f} |D| {abs(d):.4e} arg {np.angle(d):+.3f}", flush=True)
finally:
    srv.close()
