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
NS = [int(x) for x in ARGS[3:]]
sig, a, L = float(ARGS[0]), float(ARGS[1]), float(ARGS[2])
drv = I.Drive(sig, cut=(L/2, 0.9*L))
v = a / I.kappa_cut(drv)
g0, g = NAT.gammas()
rq, wq = I.nodes_drive(drv, npan=80, nper=24)
q = I.energy_quad(I.drive_fields_ru(drv, v), rq, wq, 96)
print("quad absmu", q["absmu"], "E_minus", q["E_minus"], flush=True)
for N in NS:
    t0 = time.time()
    o = NAT.solve_spinor(I.id_fields(drv, v), L, N, [NAT.E1], shift=0.5)[0]
    print(f"N {N}: it {o['it']} res {o['res']:.2e} G {o['G']:.6e} intT {o['intT']:.6e} |G+T|/G {abs(o['G']+o['intT'])/o['G']:.2e} "
          f"abs miss {abs(o['G']+o['intT']):.3e} Eeul/absmu {o['E_eul']/q['absmu']:+.2e} Em {o['E_minus']:.6e} {time.time()-t0:.0f}s", flush=True)
