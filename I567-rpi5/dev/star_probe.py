"""dev probe: does the tol 1e-10 re-solve of a stored BVP star succeed?  usage: star_probe.py <npz> [tol]"""
import sys, time, os
sys.path.insert(0, os.environ["NR"])
import compact_polar as CP
import phantom_follow as PF
path = sys.argv[1]
tol = float(sys.argv[2]) if len(sys.argv) > 2 else 1e-10
guess, ac = PF.load_checkpoint(path)
t = time.time()
st8 = PF.solve_lapse(ac, CP.EPS, guess, guess.R)
print(f"alpha_c {ac}  tol 1e-8: nmesh {st8.sol.x.size}  R {st8.R}  ({time.time() - t:.1f} s)", flush=True)
t = time.time()
try:
    st = PF.solve_lapse(ac, CP.EPS, st8, st8.R, tol=tol)
    print(f"tol {tol:g}: ok nmesh {st.sol.x.size}  w {st.w!r}  ({time.time() - t:.1f} s)")
except RuntimeError as e:
    print(f"tol {tol:g}: FAIL {e}  status {getattr(e, 'status', None)} nmesh {getattr(e, 'nmesh', None)}  ({time.time() - t:.1f} s)")
