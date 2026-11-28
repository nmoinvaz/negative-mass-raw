# scratch for the pilot: PolarProblem.D timing on the alpha_0 = 1.30 star (run_03)
import sys, time, json
sys.path.insert(0, '/Users/nathan/Source/negative-mass-i6/phase2/nonradial')
sys.path.insert(0, '/Users/nathan/Source/negative-mass-raw/I6-mac/pilot'); import compact_polar_v1 as CP
from polar_solver import PolarProblem
st, ac = CP.load_star(sys.argv[1], 1.30)
for l, g in ((2, 1.0), (2, 10.0), (2, 100.0)):
    P = PolarProblem(st, l, rtol=1e-10, phi_cut=1e-9)
    t = time.time(); d = P.D(g); w = time.time() - t
    print(json.dumps(dict(cmd='scipy', l=l, gamma=g, d=d, wall=w, rm=P.rm, Mext=P.Mext, rtol=1e-10)), flush=True)
