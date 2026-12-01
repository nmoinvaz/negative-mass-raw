"""r_m and star data per alpha_0 (no D evaluation).  Usage: rm_scan.py ALPHA[,ALPHA...]   (diagnostic of #505, not of record)"""
import sys
av = sys.argv[1:]
sys.argv = sys.argv[:1]
import compact_polar_onset505 as O
F, CP = O.F, O.CP
for al in [float(x) for x in av[0].split(",")]:
    F.ensure_star(al)
    st, ac = CP.make_star(F.spec_of(al, None), 1e-10)
    P = CP.problem(st, 2, rtol=CP.RTOL, phi_cut=CP.PHICUT)
    print(f"alpha_0 {al}: w {float(st.w):.6f}  r_m {float(P.rm):.2f}", flush=True)
