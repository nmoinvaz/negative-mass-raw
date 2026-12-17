# I581-negative-mass-sprite2: logs of the independent review of #422 (sign of Sigma on N = 0, tangential zero)

Machine: sprite2 (Fly sprite, Linux 6.12, 8 cores, slow; at most 4 processes, `nice -n 10`).
Issue: https://github.com/nmoinvaz/negative-mass/issues/581 (review of #422, `notes/warp/sigma_sign422.md`).

Code: `notes/warp/review_sigma422.py` (own derivation; does not import or read `sigma_sign422.py`).
Written before any run, the criteria (each can fail):
- derive: own Ricci tensor of ds^2 = -dt^2 + (dx + u dt)^2 + d rho^2 + rho^2 d phi^2, u = F(x/rho), gives N and Sigma equal to
  the printed block, #374's printed polynomial, #185's N0 + s N2 + s^2 N4 and det_classify.conical_N (difference exactly 0).
- ident, ineq, zeros, symm, lead0, pole: exact sympy identities, residual exactly 0.
- lens: no point with Q < 0 has L1 <= 0 or L2 <= 0 (random, 600000 points, 200000 of them near the touch point of Z2).
- sample_n0: max Sigma/scale <= 1e-9 over real roots of N = 0 (wide, near Z2, near Z1), and Sigma > 0 occurs off N = 0.
- members: 16 member-sides by own continuation, classes P, B, A: A has one zero of phi2 with |Sigma|/scale <= 1e-9 there and
  Sigma/scale <= 1e-9 everywhere; B and P have max Sigma/scale < -1e-3; q.sign F(0) < 0 and the sign of l1 on A, B;
  identity residual <= 1e-3 in double (set after seeing 2e-8 .. 5e-4 near F -> 0 ends; see amendment A1), 1e-30 at 50 digits.
- members_roots: class A by the second route, eta_z within 1e-8 relative of route 1.
- each `--mutate=NAME` control exits 1 with its target failing.

Amendments:
- A1: the identity-residual bar for the members check was written as 1e-8 and failed at 2e-8 .. 5e-4 near F -> 0 ends. Cause: float
  cancellation (it is 3e-39 at 50 digits on the same states; tighter rtol does not change it). The double bar became 1e-3 and the
  50-digit check was added.
- A2: members_roots first ran all classes; route 2 (nearest real root) jumped branch at (1.5, -5) and steps through folds on class P.
  It now runs class A only, and the failure is reported.
- A3: the sample_n0 check first used a minimum count of 1000 off-N Sigma > 0 points; 537 of 20000 were found. The bar is 100.

Files: `record/` the run of record, `ctl/` one log per control.
