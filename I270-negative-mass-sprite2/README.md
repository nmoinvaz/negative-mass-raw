# I270-negative-mass-sprite2: logs of rate_bound270.py (the rate bound W < K from the factorization)

Machine: sprite2 (Fly sprite, slow, 8 cores, nice 10). Issue: https://github.com/nmoinvaz/negative-mass/issues/270
Code: notes/black_universe/rate_bound270.py (worktree ~/w270, based on main c95b8aa), #212's stability.py imported unchanged.

Criteria, written before the runs of record:

1. `derive`: S1-S8 pass (sympy, c symbolic): U + K^2 = w^2 + w_x; A psi_0 = 0; the pointwise Green identity; the Schroedinger form is #212's
   equation; A increasing on rho >= 0 and A(0) = 1 + c; the Frobenius facts at the throat (y1 = K/(1+c), Af u regular, Y^2/(A rho^2) has no 1/rho
   term); the Doob form; the boundary term has no finite part.
2. `check`: N0-N9 pass at the 19 tabulated members (c = -1 left out) and 6 members not in #212's table (c = -30, -5, -1.25, -0.6, -0.05, -0.005):
   (K^2-W^2) N = D to 1e-3; sign N = sign (K^2-W^2), N > 0 for c < -1 and N < 0 for c > -1; the pole at c = -1 matches the closed form at
   c = -1 to 2e-3; the control (throat term dropped) gives the wrong sign at every c > -1 member. A counterexample at a new member would be a
   result and is reported.
3. `controls`: nine mutations, each exits non-zero and fires exactly the declared checks (DECLARED in the script).
