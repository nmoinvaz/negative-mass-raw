"""#417 stall: run the next unwritten pair of worker i alone, progress on stderr-style prints, 600 s wall cap with a traceback dump."""
import sys, os, time, json, faulthandler
i = int(sys.argv[1]); cap = int(sys.argv[2]) if len(sys.argv) > 2 else 600
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i417/notes/warp"))
sys.argv = [sys.argv[0]]
import mpmath as mp
import conical_params_starts as ps
ps.set_dps(44)
T0 = time.time()
faulthandler.dump_traceback_later(cap, exit=True)
U = ps.load_universe(); tab = ps.universe_table(U)
fn = os.path.expanduser(f"~/Source/negative-mass-raw/I417-rpi5/results/pairs_{i}of2.jsonl")
done = {(json.loads(l)["fi"], json.loads(l)["C"]) for l in open(fn) if l.startswith("{")}
todo = [t for k, t in enumerate(tab) if k % 2 == i and (float(t["f"]), str(t["C"])) not in done]
t = todo[0]
print(f"worker {i}: {len(done)} done; next pair F {float(t['f'])} C {t['C']} etaR {t['etaR']} Ls {t['Ls']}", flush=True)
def stamp(): return f"[{time.time() - T0:7.1f}s]"
orig_integrate = ps.integrate
def integrate(f, t0, y0, t1, tol, kmax=ps.KMAX, H0=mp.mpf("0.5"), Hmax=mp.mpf(3), log=None):
    log = log if log is not None else ps.IntLog()
    tt, y = mp.mpf(t0), list(y0); t1 = mp.mpf(t1)
    if t1 == tt: return y, log
    sgn = 1 if t1 > tt else -1
    H = H0; last = time.time(); n0 = log.steps
    print(f"{stamp()}   integrate t {float(tt):.4f} -> {float(t1):.4f}", flush=True)
    while sgn * (t1 - tt) > 0:
        Hs = H if H < sgn * (t1 - tt) else sgn * (t1 - tt)
        while True:
            ynew, err = ps.gbs_step(f, tt, y, sgn * Hs, kmax, log)
            if err <= tol: break
            Hs /= 2; log.rejected += 1
            if Hs < mp.mpf(10) ** -10: raise RuntimeError("step size underflow")
        log.steps += 1; log.maxerr = max(log.maxerr, err)
        tt, y = tt + sgn * Hs, ynew
        fac = mp.mpf("0.8") * (tol / err) ** (mp.mpf(1) / (2 * kmax - 1)) if err > 0 else 2
        H = min(Hmax, Hs * min(mp.mpf(2), max(mp.mpf("0.5"), fac)))
        if time.time() - last > 15:
            last = time.time()
            print(f"{stamp()}     steps {log.steps} rejected {log.rejected} t {float(tt):.6f} / {float(t1):.4f} step {float(Hs):.3e} err {mp.nstr(err, 3)} y {[mp.nstr(v, 8) for v in y]}", flush=True)
    return y, log
ps.integrate = integrate
for name in ("phi_mp", "germ", "sweep"):
    g = getattr(ps, name)
    def wrap(*a, _g=g, _n=name, **k):
        print(f"{stamp()} {_n} start", flush=True); r = _g(*a, **k); print(f"{stamp()} {_n} done", flush=True); return r
    setattr(ps, name, wrap)
gn = ps.cp.newton_solve
def ns(*a, **k):
    print(f"{stamp()} float64 newton_solve start {a[:3]}", flush=True); r = gn(*a, **k); print(f"{stamp()} float64 newton_solve done iters {r[1]}", flush=True); return r
ps.cp.newton_solve = ns
r = ps.process_pair(t)
print(f"{stamp()} process_pair done secs {r['secs']} steps {r['steps']} rejected {r['rejected']} inward_error {r['inward_error']}", flush=True)
for p in r["points"]: print("   ", p["L"], p["cls"], [round(x, 4) for x in p["r"]], flush=True)
