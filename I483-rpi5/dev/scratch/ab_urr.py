import sys
sys.path.insert(0, "/home/nathan/Source/negative-mass-i483/notes/warp")
sys.argv = [sys.argv[0], "--mutate=jets-urr"]
import sympy as sp
import conical_closure_ind_k13_rank as r
pt = r.POINTS[0]
A, va = r.rows_A(2)
B, vb = r.rows_B(2, pt)
print("vals", va, vb)
print("A", A)
print("A at pt", [[sp.sympify(e).subs({r.SF: pt[0], r.SC: pt[1]}) for e in row] for row in A])
print("B", B)
