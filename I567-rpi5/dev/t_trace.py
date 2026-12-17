"""dev: where the T job at a star meets the branch point (sqrt of a negative number in realaxis554_star): prints the sigma that triggers it"""
import sys, os, warnings
sys.path.insert(0, os.environ["NR"])
import numpy as np
orig = np.sqrt
def sq(x, *a, **k):
    xa = np.asarray(x)
    if np.any(np.real(xa) < 0) and xa.dtype.kind == "f":
        import traceback
        fr = sys._getframe(1)
        print("negative sqrt arg", xa, "in", fr.f_code.co_name, "sigma", fr.f_locals.get("sigma"), "w", fr.f_locals.get("w"), flush=True)
        traceback.print_stack(fr, limit=6)
        raise SystemExit(3)
    return orig(x, *a, **k)
np.sqrt = sq
sys.argv = ["chain559_real.py", "run554", f"--key={sys.argv[1]}"]
import chain559_real as C
C.GR.main()
