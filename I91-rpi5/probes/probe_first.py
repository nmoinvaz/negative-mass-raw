import sys, importlib.util, contextlib, io, math, time
import numpy as np
spec = importlib.util.spec_from_file_location("irr", "/home/nathan/Source/negative-mass-i91/notes/warp/irrotational.py")
I = importlib.util.module_from_spec(spec)
ARGS = sys.argv[1:]
sys.argv = ["x", "--part=none"]
try:
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(I)
except SystemExit:
    pass
NAT = I.NAT
sig, L = 4.0, float(sys.argv[1]) if False else float(ARGS[0])
drv = I.Drive(sig, cut=(L/2, 0.9*L))
print("N v ratio-1 iters", flush=True)
for N in [int(x) for x in ARGS[1:]]:
    xg = -L + 2*L/N*(np.arange(N)+0.5)
    Xg = np.stack(np.meshgrid(xg, xg, xg, indexing="ij"))
    for v in (0.02, 0.01, 0.005):
        t0 = time.time()
        o = NAT.solve_spinor(I.id_fields(drv, v), L, N, [NAT.E1], shift=0.5)[0]
        Xn = I.X_numeric(drv, v, Xg)
        rms_x = math.sqrt(np.mean(np.sum(Xn**2, axis=0)))
        ratio = o["dEps"] / (rms_x/4)
        print(f"{N:4d} {v:6.3f} {ratio-1:+.5f} it {o['it']} {time.time()-t0:.0f}s", flush=True)
