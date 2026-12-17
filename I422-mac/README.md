# I422-mac: logs of notes/warp/sigma_sign422.py (the sign of Sigma = 4 h S11 on the analytic conical members, and its margin on #374's 376 sides)

Machine: the coordinator's Mac (Apple M5, macOS, shared with other projects), Python 3.14 of `~/Source/negative-mass/.venv` (numpy,
scipy, sympy 1.14.0, mpmath 1.3.0), the crate `notes/warp/conical_global/` (unchanged from main) built with `cargo build --release -j 2
--offline` into a scratch target directory (1 min 33 s), nice 10, at most 2 processes. Issue: https://github.com/nmoinvaz/negative-mass/issues/422.
Branch `wip/i422-sigma-sign` (from main 70d1eb4). Written 2026-12-17 (UTC), before any run of record.

## Question

#374 (`conical_degeneration.md`) found no sign change of Sigma on 376 member-sides; its sign-change detection cannot see a tangential
zero. #422: prove Sigma < 0 (w^2 > 0) on the whole real-analytic interval J of every analytic member, or find where it fails; report
max Sigma/scale on each of the 376 sides; a planted tangential zero must be detected.

## What was done before this README (not of record)

1. By hand, then in sympy (scratch): with p = eta F', q = eta^2 F'' + eta F', ell1 = (eta^2+2) p^2 + 2 F q - 2 p F,
   ell2 = (eta^2+1) ell1 + 2 eta^2 p F:
   eta^2 Sigma = -(F q + p^2)^2 - p^3 (2 F + p (1 + eta^2)), and the polynomial identity eta^2 Sigma ell1 + q^2 ell2 = -eta^4 N.
   With two sum-of-squares inequalities this gives Sigma <= 0 at every real point of N = 0 with eta != 0, with equality (at regular
   points with F' != 0) only on two surfaces Z1 = {p = -2F/(eta^2+2), q = 0} and Z2 = {p = -2F/((eta^2+1)(eta^2+2)),
   q = -4F/((eta^2+1)^2 (eta^2+2))}. On a member normalized to F(0) = f > 0, eta > 0 (the symmetries of N): g > 0 or f > 1 gives
   Sigma < 0 on J; 0 < f < 1, g < 0 gives Sigma < 0 except at the at most one zero of phi2 = eta F'/F + 2/((eta^2+1)(eta^2+2)),
   where Sigma has a zero of even order (w^2 = 0). This predicts a tangential zero on #374's F -> 0 sides.
2. Two scratch runs of route A (#374's flow) on (f, g) = (0.5, -1) and (2, -1), plus side: (0.5, -1) has phi2 = 0 near eta = 0.1654
   and max Sigma/scale = -2.2e-8 on a 20001-point sampling there; (2, -1) has max Sigma/scale = -0.334. One scratch run of route C
   (the crate, ratio 1.05 grid) on (0.5, -1): phi2 = 0 at eta = 0.16547533592729793 with Sigma = -9.2e-30 at 40 digits on the crate's
   state. No other member was run before this README.

## Members and routes

The 376 member-sides of #374 (`MEMBERS` of `conical_degeneration.py`, both sides). Class of a side, from (f, g, sgn) normalized by
(F, g) -> (-F, -g) and (eta, g) -> (-eta, -g) to f' = |f| > 0 on eta > 0, g' = g sign(f) sgn: P if g' > 0; B if g' < 0, |f| > 1;
A if g' < 0, |f| < 1.

- Route A: #374's `flow` (scipy DOP853, rtol 1e-13, atol 1e-16, the N = 0 stabilization), imported unchanged. Margin: Sigma/scale
  (scale = sum of the absolute values of Sigma's 7 monomials in (eta, F, F', F'')) sampled at every solver step and 16 points inside each
  step, local maxima refined by Brent on dSigma/d eta = 0 (F''' from N) and on Sigma/scale; phi2 sign changes refined by brentq on the
  dense output.
- Route C: #374's `Chain` of the crate (`walkstate`, double-double), grid ratio 1.05 (in place of 1.02), states to the crate's end;
  phi2 sign changes on the grid bisected with crate walks to 1e-13 relative; Sigma at 40 digits on the crate's state there.
- Shared: N, Sigma, the member starts. Not shared: the integrators, the event and zero locators.

## Checks and criteria (frozen by this README; each has a --mutate= run once that must exit 1)

| check | criterion |
|---|---|
| `ident` | the two identities above and ell2 - (eta^2+1) ell1 = 2 eta^2 p F, exact in sympy; Sigma from #374's SIGMA |
| `ineq` | (E a^2 + 2a)^2 - 4 a^3 (2 - (E+1) a) = a^2 (((E+2) a - 2)^2 + 8 E a) and ((E+1) E a^2 + 2a)^2 - 4 (E+1)^2 a^3 (2 - (E+1) a) = a^2 ((E+1)(E+2) a - 2)^2, and the change of variables to (s, tau), exact |
| `zeros` | Z1, Z2 lie on N = 0 with Sigma = 0 for all (eta, F); N_q there nonzero; theta q at Z1 = -4F(eta^2+1)/(eta^2+2)^2; theta phi2 at Z2 = -4(2 eta^4 + 4 eta^2 + 3)/((eta^2+1)^2 (eta^2+2)^2); eta^4 N at q = 0 equals p^4 ((eta^2+2)^2 p^2 - 4F^2); N(F' = 0) = a3 F''^3, exact |
| `lead0` | Taylor coefficients of the member through a3 from N = 0 (a2 = -g^2/(2f)); ell1 = 2fg/(f^2-1) eta^3 + O(eta^4), q = g eta + O(eta^2), exact in Q(f, g) |
| `planted_tangent` | a planted cubic shift F = f0 + g0 eta + lam eta^2 + a3 eta^3 with (lam*, eta_z) solving Sigma = dSigma/d eta = 0 at 50 digits and Sigma'' < 0, through route A's margin code with N = F'' - F_lam''(eta): margin >= -1e-12 and its place within 1e-8 of eta_z; with lam* (1 + 1e-4) the margin within 1e-3 (relative) of the 50-digit maximum and below -1e-12 |
| `planted_phi2` | a planted polynomial shift with an exact simple zero of phi2 (sympy): route A's phi2 locator within 1e-10 |
| `members_A` | on 376 sides: max Sigma/scale <= 1e-12; class A sides: at most one phi2 zero before the end, Sigma/scale >= -1e-12 there, the margin's place within 1e-8 of it when the margin >= -1e-10; classes P and B: max Sigma/scale < -1e-9; q < 0 and ell1 of one sign on the class A and B samples with abs(F'') <= 1e6 |
| `routes_z2` | route C on the class A sides: the same number of phi2 zeros as route A, each within 1e-8 of route A's, and abs(Sigma)/scale <= 1e-12 at 40 digits on the crate's state there |

Stop condition: a single run not finished after 15 min of wall time is stopped and split. Memory is reported, never a stop condition.

## Amendments (before any run of the checks)

- A1 (planted shift): the cubic shift of `planted_tangent` is replaced by F = eta^a exp(b eta + c eta^2/2), (a, b, c) =
  (-5536/10125, 1024/10125, -8704/10125), for which Q = -eta^2 Sigma/F^4 is a polynomial with an exact double zero at eta = 1/2
  (Q''(1/2) = 5.35 > 0): scratch scans of the cubic family found Sigma > 0 on it and no exact tangent quickly. The near miss is
  c (1 + 1e-4), whose Q(1/2) must be > 0 (part of the check). Flow from eta = 0.05 to 1.2. Bars unchanged.
- A2 (`members_A` sample conditions): the q and ell1 sign tests use the samples with |eta| >= 1e-4 (and abs(F'') <= 1e6): ell1 =
  O(eta^3) near 0 falls below the state error 1e-13 |p F| for |eta| below about 1e-6.
- A3 (after the first run of `planted_tangent`, `dev/planted_dev_01.log`, before any member run): c (1 + 1e-4) gives Q(1/2) =
  -3.6e-6, so Sigma > 0 near 1/2 on that shift and the criterion "Q(1/2) > 0" failed: my sign choice was not computed first. The
  margin code found +6.887570e-7 there against the exact +6.887569839e-7. The near miss is now both shifts, c (1 + 1e-4) and
  c (1 - 1e-4): on each the margin must equal the 50-digit maximum within 1e-3 relative, with its sign, and be at least 1e-12 away
  from 0. The exact tangent part (margin >= -1e-12 within 1e-8 of 1/2) is unchanged; it passed in that run (2.8e-16 at 9.2e-10).

## What ran and the verdicts

- `record/run_record.sh`: route A on the 376 sides (`A_plus.jsonl`, `A_minus.jsonl`, logs `run_A_*.log`, 1080 s of compute), then route C on
  the 90 class A sides (`C.jsonl`, `run_C*.log`, 227 s). All rc 0.
- `record/checks_01.log`: the checks on these records, 7 of 8 pass, rc 1. **`members_A` FAILS as declared** on 10 class A sides ((0.5, -0.01),
  (-0.5, 0.01), (0.6, -0.03), (0.8, -0.03), (0.75, -0.01) plus side and their mirrors). There the margin's place (the argmax of a flat double
  zero of Sigma/scale) is 4.0e-8 to 6.1e-8 from the phi2 zero, relative 1.4e-8 to 2.1e-8, against the 1e-8 bar. The margins are -2.3e-15 to
  +1.0e-15 there. Every other `members_A` criterion is met on all 376 sides. `routes_z2` passes: 90 of 90 zeros, A against C within 1.5e-13,
  |Sigma|/scale <= 1.4e-27 on route C.
- `record/run_controls.sh`: the 8 controls, `ctl_NAME.log`, all rc 1, each failing its target (margin-sigma also fails `planted_tangent`,
  which shares the margin code).
- `dev/S_near_z_dev.log`: S at 40 digits near eta_z on (0.5, -1) plus, finite (-173.54 at eta_z (1 +- 1e-6)), Sigma ~ delta^2. Not of record.

## Amendment A4 (after the checks of record, before its first run)

A ninth check, `sample_n0`, a numerical test of Theorem 1 that does not use its proof: 200000 random real (eta, F, F') with eta, F, F' =
+-10^U, U uniform on [-3, 2], [-3, 2], [-3, 3] (seed 422); every real root F'' of the cubic N = 0 in F'' (numpy roots, |Im| <= 1e-9 |root|,
|N|/scale(N) <= 1e-10); Sigma/scale at each. Criterion: max Sigma/scale <= 1e-9 over the roots, and at least 100 roots with
Sigma/scale > -1e-3 (the test reaches the boundary). Control `samp-sig`: #374's SIGMA_BAD in place of Sigma (must fail). The checks of
record are then rerun as `checks_02.log` on the same records.
- After A4: `record/checks_02.log`, the checks on the same records with `sample_n0`: 8 of 9 pass, rc 1 (`members_A` as above; the other 8
  check lines equal `checks_01.log`). `sample_n0` passes: 481996 real roots, max Sigma/scale -4.0e-15, 51156 roots above -1e-3.
  Control `ctl_samp-sig.log` rc 1, `sample_n0` fails (max 1.00).
