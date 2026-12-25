import sys, json, time, os
sys.dont_write_bytecode = True
os.environ["CLD_CLONE"] = os.path.expanduser("~/cld360")
sys.path.insert(0, os.path.expanduser("~/w360/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes7 as M7
M=7; bgf=sys.argv[1]; R=float(sys.argv[2]); rtol=float(sys.argv[3]); k=int(sys.argv[4]); n=int(sys.argv[5]); sfd=float(sys.argv[6]); mu=float(sys.argv[7])
x = np.array(json.load(open(bgf))["x"]); x[k] += n*np.spacing(abs(x[k]))
def mk(xx):
    st = M7.Comb(M, list(xx), "test", "odd", [], None); st.mpad = 16
    return st, M7.Schur(st, {1:R,3:R,5:R,7:R}, True, rtol)
st, S = mk(x)
# K_HH from bg-only FD (levels 5,7)
r0 = st.bg_residual([R], rtol)[R][4:8]
K = np.zeros((4,4))
for j,kk in enumerate([4,5,6,7]):
    xp = x.copy(); h = 1e-12*abs(x[kk]); xp[kk]+=h; h = xp[kk]-x[kk]
    K[:,j] = (mk(xp)[0].bg_residual([R], rtol)[R][4:8]-r0)/h
f0, info0 = S.evaluate_raw(mu)
bgT = st.last_bg[R].copy()
rin = st.bg_rows(bgT, R)[4:8]
print("in-situ r_H", rin, " bg-only r_H", r0, " same call bg equal to T call:", np.array_equal(bgT, st.last_bg[R]))
delta = np.linalg.solve(K, rin)
ul = np.abs(delta/np.spacing(np.abs(x[4:8]))).max()
s = sfd/ul
xs = x.copy(); xs[4:8] = x[4:8] + s*delta
st2, S2 = mk(xs)
f1, info1 = S2.evaluate_raw(mu)
Sg = info0["Sigma"] - (info1["Sigma"]-info0["Sigma"])/s
fc = S.scalar(Sg)
print(f"k {k} n {n:+d} mu {mu}: f_raw {f0:+.4e} f_corr {fc:+.4e} delta ulps {np.round(delta/np.spacing(np.abs(x[4:8])),1)} s {s:.1f}", flush=True)
