import sys, time, os
sys.path.insert(0, os.getcwd())
import mini_bs as mb, background as B
from polar_solver import PolarProblem
t = time.time()
st = mb.star_from_shoot(0.08)
for _ in range(3): st = B.solve_star(0.853087, +1, guess=st, R=st.R)
P = PolarProblem(st, 2, LAM=0., MU=0.)
print("t", time.time() - t, "w", st.w, "eps", st.eps, "R", st.R, "M", st.M, "phic", st.phic, "alpha_c", st.alpha_c, "r0", st.r0, "rm", P.rm, "Mext", P.Mext)
print([a for a in dir(st) if not a.startswith('_')])
