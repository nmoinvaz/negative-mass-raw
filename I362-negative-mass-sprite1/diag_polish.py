# polish zeros by Mueller from given starts: diag_polish.py M parity kmax|- mode re im [re im ...]
import sys, os
sys.path.insert(0, os.path.expanduser("~/w362/notes/wormhole_next"))
import numpy as np, mu_inf_sectors as T
M = int(sys.argv[1]); par = sys.argv[2]; kmax = None if sys.argv[3] == "-" else int(sys.argv[3]); mode = sys.argv[4]
pts = [complex(float(sys.argv[i]), float(sys.argv[i + 1])) for i in range(5, len(sys.argv), 2)]
st = T.CSector(M, T.load_x(M), mode, par, (), kmax); st.set_grid(0.2, 1e-12)
print(f"M {M} {par} kmax {kmax} omega {st.w:.9f}", flush=True)
for k in range(0, len(pts), 3):
    z, it = T.mueller(st.ft, *pts[k:k + 3], tol=1e-10, maxit=40)
    print(f"start {pts[k]}: zero {z.real:+.9f}{z.imag:+.9f}i in {it} its; |f~| {abs(st.ft(z)):.2e}; zero - i w = {z.real:+.3e}{z.imag - st.w:+.3e}i", flush=True)
