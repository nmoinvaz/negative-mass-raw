"""dev probe: the tol 1e-10 solve of alpha_c from the 1e-10 solution of a neighbouring star (instead of the star's own 1e-8 mesh)"""
import sys, time, os
sys.path.insert(0, os.environ["NR"])
import compact_polar as CP
import phantom_follow as PF
tgt, nb = sys.argv[1], sys.argv[2]
g_t, ac_t = PF.load_checkpoint(tgt)
g_n, ac_n = PF.load_checkpoint(nb)
st_n8 = PF.solve_lapse(ac_n, CP.EPS, g_n, g_n.R)
st_n10 = PF.solve_lapse(ac_n, CP.EPS, st_n8, st_n8.R, tol=1e-10)
print(f"neighbour alpha_c {ac_n}: 1e-10 nmesh {st_n10.sol.x.size} w {st_n10.w!r}", flush=True)
t = time.time()
try:
    st = PF.solve_lapse(ac_t, CP.EPS, st_n10, st_n10.R, tol=1e-10)
    print(f"target alpha_c {ac_t} from neighbour 1e-10: ok nmesh {st.sol.x.size} w {st.w!r} ({time.time() - t:.1f} s)")
except RuntimeError as e:
    print(f"target alpha_c {ac_t} from neighbour 1e-10: FAIL {e} nmesh {getattr(e, 'nmesh', None)} ({time.time() - t:.1f} s)")
try:
    st8 = PF.solve_lapse(ac_t, CP.EPS, g_t, g_t.R)
    print(f"target 1e-8: w {st8.w!r}")
except RuntimeError as e:
    print("1e-8 FAIL", e)
