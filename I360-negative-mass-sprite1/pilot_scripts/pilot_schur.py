import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes7 as M7
np.set_printoptions(linewidth=220, precision=3)
M=int(sys.argv[1]); rtol=float(sys.argv[2]); schur=int(sys.argv[3]); rad=eval(sys.argv[4]); mus=[float(v) for v in sys.argv[5:]]
if M == 7:
    d = json.load(open(M7.ZERO_MP)); x = [float(v) for v in d["zero"]]
else: x = json.load(open(os.path.expanduser(f"~/raw360/r/I34-mac/bg_M{M}_run01.json")))["x"]
st = M7.Comb(M, x, "test", "odd", [], None)
S = M7.Schur(st, rad, bool(schur), rtol)
for mu in mus:
    t0=time.time()
    f, info = S.evaluate(mu)
    Sg=info["Sigma"]
    print(f"mu {mu:+.5f} f {f:+.4e}  det {np.linalg.det(Sg):.3e} |Sigma| {np.abs(Sg).ravel()} hist {['%.1e'%h for h in info.get('hist',[])]} [{time.time()-t0:.1f}s]", flush=True)
