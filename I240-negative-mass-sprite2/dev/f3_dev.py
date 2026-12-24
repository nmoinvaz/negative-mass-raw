import sys, time, math
import an_dev as a, numpy as np, evolve as ev, dn
c=-1.5; rc=1.0; h=float(sys.argv[1]); X=24.0; Nn=int(round(X/h))
P = a.Profile(c, X=X)
dR, dL = P.rays(h, Nn)
mem = a.ep.Member(c); st = ev.Static(mem, rc, Nn, h); par = ev.params(mem)
ds = ev.member_rays(mem, rc, Nn, h)
def run(A):
    d = dn.Data(2, [-1.0], Nn, h, ds.Sp + A*dR, ds.Sm + A*dL, name="an")
    r = ev.evolve_dep(d, par, st, Y0=1e9, stop=False, record=True, tend=12.0)
    return r["rec"]
t0=time.time()
A=1e-4
rp, rm = run(A), run(-A)
t = rp["t"]; m = np.isfinite(t) & (t <= 12)
odd = 0.5*(rp["Y"] - rm["Y"])[m]; even = 0.5*(rp["Y"] + rm["Y"])[m]
pred = A*np.exp(P.W*t[m])
for k in range(0, m.sum(), max(1, m.sum()//12)):
    print(f"t={t[m][k]:.2f} odd/pred={odd[k]/pred[k]:.5f} even/pred={even[k]/pred[k]:+.2e}")
print("max |odd/pred - 1| t in [0,10]:", np.max(np.abs(odd/pred-1)[t[m] <= 10]), time.time()-t0)
