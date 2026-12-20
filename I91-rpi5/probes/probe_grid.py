import sys, importlib.util, contextlib, io, math, time
import numpy as np
spec = importlib.util.spec_from_file_location("irr", "/home/nathan/Source/negative-mass-i91/notes/warp/irrotational.py")
I = importlib.util.module_from_spec(spec)
sys.argv = ["x", "--part=none"]
try:
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(I)
except SystemExit:
    pass
sig, L, a = float(sys.argv[1]) if False else 4.0, 6.0, 0.5
drv = I.Drive(sig, cut=(L/2, 0.9*L))
k1 = I.kappa_cut(drv); v = a / k1
print("v", v, flush=True)
for N in (48, 64, 80, 96, 128, 160):
    t0 = time.time()
    xg = -L + 2*L/N*(np.arange(N)+0.5)
    X = np.stack(np.meshgrid(xg, xg, xg, indexing="ij"))
    K, mu, J = I.id_fields(drv, v)(X)
    dV = (2*L/N)**3
    trK = K[0,0]+K[1,1]+K[2,2]
    print(f"N {N} h {2*L/N:.4f}: int mu/int|mu| {np.sum(mu)/np.sum(np.abs(mu)):+.3e}  mean trK*V/ int|trK| {np.sum(trK)/np.sum(np.abs(trK)):+.3e}  int|mu| {np.sum(np.abs(mu))*dV:.6e}  int(-mu)+ {np.sum(np.maximum(-mu,0))*dV:.8e}  {time.time()-t0:.0f}s", flush=True)
    del X, K, mu, J
