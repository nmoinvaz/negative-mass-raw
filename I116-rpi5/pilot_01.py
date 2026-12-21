"""pilot 1 of #116: wall time of the crate's complex lane (dserve, rsfix) per D at several outer radii R_s and points s, campaign star, f64 (dd at one point).
usage: python pilot_01.py   (from phase2/nonradial)"""
import sys, time, os, json
sys.path.insert(0, os.getcwd())
import taylor_polar as TP
st = TP.star_data()
print("# star", {k: st[k] for k in ("pc", "zc")}, "rm", TP.R_M["base"], flush=True)
pts = [0.01 + 0.3j, 0.01 + 1.0j, 0.01 + 2.5j, 0.01 + 6.0j]
for lane, rss in (("f64", [1000.0, 3800.0, 10000.0, 33000.0]), ("dd", [3800.0])):
    for rs in rss:
        srv = TP.Server("dserve", None, lane=lane, l=2, rsfix=repr(rs), rm=repr(TP.R_M["base"]), omega=repr(TP.OMEGA), eps=repr(TP.EPS), lam=repr(TP.LAM), mu=repr(TP.MU), pc=st["pc"], zc=st["zc"])
        for s in pts:
            t = time.time(); o = srv.eval(s); w = time.time() - t
            print(f"lane {lane} R_s {rs:g} l 2 s {s}: wall (crate) {o['wall']:.3f} s, wall (round trip) {w:.3f} s, d_f64 {o['d_f64']}", flush=True)
        srv.close()
