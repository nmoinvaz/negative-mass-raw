# pilot: noise of #34's det S in the even class, by truncation (kmax) and (r1, rtol); not a run of record
import sys, json, os, time
sys.path.insert(0, os.path.expanduser("~/w362/notes/wormhole_next"))
import numpy as np
import mu_inf_stokes as S
M = int(sys.argv[1]); kmax = int(sys.argv[2])
x = json.load(open(os.path.expanduser(f"~/raw362/r/I34-mac/bg_M{M}_run01.json")))["x"]
st = S.Stokes(M, x, "test", "even")
st.tmask = (np.abs(st.bg.k) <= kmax) & (st.bg.k % 2 == 0)
st.tk = st.bg.k[st.tmask]; st.nt = len(st.tk); st.ti = np.nonzero(st.tmask)[0]
print("M", M, "kmax", kmax, "harmonics", list(map(int, st.tk)), flush=True)
for r1, rtol in ((0.2, 1e-12), (0.18, 1e-12), (0.22, 1e-13)):
    for mu in (-1.0, -0.5):
        t = time.time(); v, off, sv, info = st.det(mu, r1, rtol)
        print(f"  r1 {r1} rtol {rtol:g} mu {mu}: val {v:+.4e} other {off:+.2e} ratio {abs(off/v):.1e} [{time.time()-t:.1f}s]", flush=True)
