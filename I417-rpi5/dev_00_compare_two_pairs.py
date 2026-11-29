import sys, os, time, math
from fractions import Fraction as Fr
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i417/notes/warp"))
import conical_params_starts as ps
mp = ps.mp; cp = ps.cp
ps.set_dps(44)
def run(fi, c, Ls):
    f, C = Fr(fi), Fr(c)
    n = cp.eta_R(f, C)
    t = time.time()
    log = ps.IntLog()
    g = ps.germ(f, C, n, log)
    t1 = time.time() - t
    st, log = ps.sweep(g["G0"], g["zeta0"], n, Ls, log)
    print(f"F {fi} C {c} eta_R {n}: germ iters {g['iters']} (float {g['float_iters']}) resG {mp.nstr(g['resG'],3)} resc {mp.nstr(g['resc'],3)} G0 {mp.nstr(g['G0'],20)} zeta0 {mp.nstr(g['zeta0'],20)}  {t1:.1f} s germ, {time.time()-t:.1f} s total, evals {log.evals}")
    for L in Ls:
        S17 = ps.ser_state(f, C, L); S15 = ps.ser_state(f, C, L, 15)
        res = ps.n_resid(*S17, L)
        print(f"   L {L}: series resid {mp.nstr(res,3)}")
        for i, nm in enumerate(("F", "F'", "F''")):
            d = abs(st[L][i] - S17[i]); T = abs(S17[i] - S15[i])
            print(f"     {nm}: cert {mp.nstr(st[L][i],25)} ser {mp.nstr(S17[i],25)} |d|/|S| {mp.nstr(d/abs(S17[i]),3)} trunc(17-15)/|S| {mp.nstr(T/abs(S17[i]),3)}")
        print("     cert N resid", mp.nstr(ps.n_resid(*st[L], L), 3))
run(1.0, 0.0, [200, 800])
run(0.5, 10.0, [200, 3200])
