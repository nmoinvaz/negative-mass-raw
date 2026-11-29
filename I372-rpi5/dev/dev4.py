import sys, time, os
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i372/notes/warp"))
sys.argv = [sys.argv[0], "--sercache=/tmp/claude-1000/-home-nathan-Source-negative-mass-i375/b0ab973f-1b44-4a95-95bc-dd827f13f4f8/scratchpad/ser13.txt"]
import mpmath as mp, sympy as sp
import conical_actual_ind as ca
mp.mp.dps = 40
t0 = time.time()
ca.o_series(8); ca.o_series(13)
print("o_series", time.time() - t0, flush=True)
for pr in ca.PAIRS:
    for K in (8, 13):
        co = ca.coeffs(pr[0], pr[1], K)
        G, p, q = ca.start_jets(co, 1000)
        y = [G, p]; t = mp.log(1000)
        s = time.time()
        for eta in (200, 100):
            y, log = ca.integrate(ca.REAL.rhs, t, y, mp.log(eta))
            t = mp.log(eta)
            e, G_, F1, F2, F3 = ca.REAL.state_jets(t, y)
            Op, Om = ca.o_numeric(G_, F1, F2, F3, e)
            s8 = ca.ser_o(8, pr, eta); s13 = ca.ser_o(13, pr, eta)
            print(pr, "K", K, "eta", eta, "steps", log.steps, "evals", log.evals, "maxerr", mp.nstr(log.maxerr, 3),
                  "O+", mp.nstr(Op, 10), "O-", mp.nstr(Om, 10),
                  "rel(K8 ser)", mp.nstr(abs(Op - s8[0])/abs(s8[0]), 3), mp.nstr(abs(Om - s8[1])/abs(s8[1]), 3),
                  "rel(K13 ser)", mp.nstr(abs(Op - s13[0])/abs(s13[0]), 3), mp.nstr(abs(Om - s13[1])/abs(s13[1]), 3),
                  "F3", mp.nstr(F3, 8), round(time.time() - s, 1), flush=True)
