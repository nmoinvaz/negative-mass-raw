import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes7 as M7
M=7; bgf=sys.argv[1]; R=float(sys.argv[2]); rtol=float(sys.argv[3]); mu=float(sys.argv[4]); bc=int(sys.argv[5]); sfd=float(sys.argv[6])
x = json.load(open(bgf))["x"]
st = M7.Comb(M, x, "test", "odd", [], None)
S = M7.Schur(st, {1:R,3:R,5:R,7:R}, True, rtol, bgcorr=bool(bc), sfd=sfd)
t0=time.time(); f, info = S.evaluate(mu)
print(f"r {R} rtol {rtol:g} bgcorr {bc} sfd {sfd} mu {mu:+.4f}: f {f:+.4e} raw {info.get('f_raw', f):+.4e} [{time.time()-t0:.0f}s]", flush=True)
