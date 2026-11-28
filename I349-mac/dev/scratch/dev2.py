import sys, time
sys.path.insert(0, "/Users/nathan/Source/negative-mass-i349/notes/warp")
_a = sys.argv; sys.argv = _a[:1]
import conical_closure_eta0 as ce
sys.argv = _a
import os
ce.MUT = os.environ.get("MUT")
t0 = time.time()
for nm in sys.argv[1:]:
    getattr(ce, nm)()
    print("time", round(time.time() - t0, 1), flush=True)
print(ce.RESULTS)
