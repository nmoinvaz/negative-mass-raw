import sys, time, os
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i372/notes/warp"))
sys.argv = [sys.argv[0], "--sercache=/tmp/claude-1000/-home-nathan-Source-negative-mass-i375/b0ab973f-1b44-4a95-95bc-dd827f13f4f8/scratchpad/ser13.txt"]
import mpmath as mp, sympy as sp
import conical_actual_ind as ca
mp.mp.dps = 40
pr = ca.PAIRS[0]
co = ca.coeffs(pr[0], pr[1], 13)
G, p, q = ca.start_jets(co, 1000)
print("G", G, "p", p, "q", q)
nu = mp.mpf(1)/1000
t0 = time.time()
for _ in range(20): qr = ca.REAL.q_root(G, p, nu)
print("q root", qr, "vs series q", q, "reld", abs(qr-q)/abs(q), "time per", (time.time()-t0)/20)
# P1 integrator
t0 = mp.log(1000); t1 = mp.log(100)
def f(t, y): return [y[1], (y[0] - t*t)*(mp.cos(t)**2 - mp.sin(t)) + 2]
def exact(t): s = mp.sin(t); return [mp.exp(s) + t*t, mp.cos(t)*mp.exp(s) + 2*t]
for kmax, H0 in ((10, "0.25"), (8, "0.25"), (10, "0.5")):
    log = ca.IntLog()
    s = time.time()
    y, log = ca.integrate(f, t0, exact(t0), t1, kmax=kmax, H0=mp.mpf(H0), log=log)
    ex = exact(t1)
    print(kmax, H0, "steps", log.steps, "rej", log.rejected, "evals", log.evals, "maxerr", mp.nstr(log.maxerr, 3), "err", [mp.nstr(abs(y[i]-ex[i])/abs(ex[i]), 3) for i in range(2)], time.time()-s, flush=True)
