import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes7 as M7
M=7; bgf=sys.argv[1]; R=float(sys.argv[2]); rtol=float(sys.argv[3]); k=int(sys.argv[4]); n=int(sys.argv[5]); sfd=float(sys.argv[6])
x = np.array(json.load(open(bgf))["x"])
x[k] += n*np.spacing(abs(x[k]))
st = M7.Comb(M, list(x), "test", "odd", [], None)
S = M7.Schur(st, {1:R,3:R,5:R,7:R}, True, rtol, bgcorr=True, sfd=sfd)
t0=time.time(); f, info = S.evaluate(0.0)
print(f"k {k} n {n:+d} sfd {sfd}: f_raw {info['f_raw']:+.4e} f_corr {f:+.4e} delta_ulps {np.round(info['delta_ulps'],1).tolist()} s {info['s']:.1f} [{time.time()-t0:.0f}s]", flush=True)
