# pilot: phase of g along a vertical (x fixed) or horizontal (y = hf*omega) line at fixed spacing (not a run of record)
import sys, os
sys.path.insert(0, os.path.expanduser("~/w362/notes/wormhole_next"))
import numpy as np, mu_inf_sectors as T
M = int(sys.argv[1]); par = sys.argv[2]; kmax = None if sys.argv[3] == "-" else int(sys.argv[3]); kind = sys.argv[4]
st = T.CSector(M, T.load_x(M), "test", par, (), kmax)
h = 1.5 * st.w
if kind == "right":
    zs = [complex(1.0, y) for y in np.arange(0, h + 1e-9, 0.1)]
else:
    zs = [complex(x, h) for x in np.arange(1.0, -0.3 - 1e-9, -0.05)]
prev = None; tot = 0.0
for z in zs:
    g = st.g(z); ph, la, pb, lb = st.pair(z)
    d = 0 if prev is None else np.angle(g / prev)
    tot += d; prev = g
    print(f"z {z.real:+.3f}{z.imag:+.3f}i arg g {np.angle(g):+.3f} step {d:+.3f} cum {tot:+.3f} log|f| {la:.2f} mism {st.mismatch(z):.1e}", flush=True)
