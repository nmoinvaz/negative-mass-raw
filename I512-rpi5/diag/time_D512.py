"""One D evaluation: wall time at (alpha_0, s), with a per-evaluation limit.  Usage: time_D512.py LIMIT ALPHA[,ALPHA...] [NS]  (diagnostic of #512, not of record)"""
import sys, time
av = sys.argv[1:]
sys.argv = sys.argv[:1]
import compact_polar_dilute512 as D
F, CP, T, O = D.F, D.CP, D.T, D.O
limit, alphas = float(av[0]), [float(x) for x in av[1].split(",")]
SS = [complex(1e-4, 0.0191), complex(0.02, 0.10), complex(0.02, 0.30), complex(0.02, 0.40)][:int(av[2]) if len(av) > 2 else 4]
for al in alphas:
    F.ensure_star(al)
    st, ac = CP.make_star(F.spec_of(al, None), 1e-10)
    P = CP.problem(st, 2, rtol=CP.RTOL, phi_cut=CP.PHICUT)
    print(f"alpha_0 {al}: w {float(st.w):.6f}, branch point Im s = {1 - float(st.w):.4f}, WIN_IM {O.wim_of(float(st.w), None):.4f}, r_m {float(P.rm):.2f}", flush=True)
    for s in SS:
        t = time.time()
        v, done = F.limited(lambda: P.D(s), limit)
        print(f"   s = {s}: " + (f"|D| = {abs(v):.3e}" if done else "NOT DONE") + f"  ({time.time() - t:.1f} s)", flush=True)
