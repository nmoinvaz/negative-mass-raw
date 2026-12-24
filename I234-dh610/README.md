# I234-dh610: an eigenvalue solver for sigma_0^2 and a quad-double star, raw output

Machine: dh610-fedora (Fedora, 20 cores, 62 GB), shared with choptuik-large-d and other projects; runner
negative-mass-dh610-i234-me2 (Claude Code, account claude-me2). Issue: https://github.com/nmoinvaz/negative-mass/issues/234
Code: worktree `~/Source/negative-mass-i234`, branch `wip/i234-sigma-eigen`, crate `phase2/radial/taylor_radial/`, design in
`phase2/radial/taylor_radial.md` section 12. Pushes: `git push origin HEAD:refs/heads/wip/i234-sigma-eigen`.
Written before the first run of record (`run_*`). Development runs are `dev_*`; amendments are numbered and dated at the end.

## What is held here

- `ckpt/`: the stars at alpha_0 = 2.0 and 3.0 written by the crate's `step ... ckpt=` (floats as the hex of their bits).
- `run_NN_<stage>.jsonl|log|err|rc|pid|load`: the stdout (JSON lines), the driver log, the crate's stderr, the exit code, the
  PID and the load at launch of each run of record, named by the stage.
- `dev_NN_*`: development runs, never quoted as results.
- `controls/`: the controls and their mutations (`--mutate=NAME`), one file per run.
- `graphs/`: scripts and SVGs of the series worth seeing.
- `commit.txt`: the commit of the code that ran.

## Criteria

The design, the predictions, the bars and the controls are section 12 of `taylor_radial.md`, committed before the runs of
record. #194's criteria and amendments (`I194-mac/README.md`) and #233's (`I233-dh610/README.md`) stand where this README does
not change them. Nothing is loosened after data; a control that fails on real data stops the work until the cause is known.

## Amendments

A1 (2026-12-23, before any run of record). The eigenproblem integrates with its own relative-tolerance step planner
(`march` in `eigen.rs`): a table step is cut into sub-steps whose J series are the table step's series shifted by
`taylor_shift` (cached by the bits of the shift). Design 12.3 took one step per table step, and multishoot's `plan_segments`
tolerance is absolute, which is wrong for amplitudes that run from 1 to e^-80.

A2. The nodes are placed by the measured growth of the columns (at most 6 e-folds between nodes, 3 as the fallback), not by
frozen eigenvalues and a QR.

A3. The start generator takes the null vector of the column-equilibrated 4x4 matrix at r_m by Jacobi sweeps.

A4. The planted table has table steps of width 0.041 sqrt(x^2 + pi^2/4) with boundaries exactly at r_m = 3 and r_t.

A5. The `eigR` mutation (far radius 3 / kappa) bypasses the start generator's gauge guard ("the gauge row is nearly orthogonal"),
so that a sigma^2 is reported and compared; without the bypass the guard fires, which is also a miss.

A6. The quad-double star starts from a double-double solve on the quad-double layout (order 56, plan tolerance 1e-62, tail
80 / k, `solve_k_from_profile`), then Newton in the Quad lane with a frozen double-double Jacobian (`lowered::<Double>`, chord) and
the quad residual, stopping at max |F| <= 1e-56. `jac=lowered` (a fresh double-double factorization per step) and `jac=full` (the
quad Jacobian) are the fallbacks. The dd lane of the comparison is the production star (order 30, tail 40).

A7. `qdpi` is `eps x (1 + 2^-52)` in the quad stage only: 1 + 1e-16 rounds to 1 in f64, and pi enters the star's equations only as
pi eps, so this is a relative error of 2.2e-16 in pi.

A8. The mutation `jt30` is dropped: N and M do not read the J table, so it cannot fire; the J table at order 56 belongs to Q2,
which is optional.

A9. S3q shoots at the quad-double star's own omega (sqrt(1 - k^2) in quad-double from the pinned k) and takes M from the star's
own Taylor steps at r = 60, where S3 compared the shot's M at 60 with the dd star's mass at r_t.

A10 (2026-12-24, after dev_01, dev_03, dev_04). The quad-double star runs at Taylor order 30, not 56. The plan at x = r_s = 1e-8
has Taylor coefficients of size r_s^-n: at order 40 they overflow f64 (dev_01: "coefficient 40 of field 0 at x = 0.00000001 is not
finite"), and at order 36 multishoot's `step_size` computes tol / |c_n| = 1e-62 / 1e288, which underflows to 0 and gives the
step 0 (dev_03). Order 30 at plan tolerance 1e-62 works (dev_04: q0 true, fnorm 3.1e-58, 25 s). The plan tolerance (1e-62), the
Newton stop (1e-56) and tail 80 / k are as designed. The driver passes `order=30` (`TR_QD_ORDER`). A larger order needs a larger
r_s, whose leading-order start has the error O(r_s^5) (1e-25 at r_s = 1e-5), or a change in multishoot; neither is done.
Consequence for the mutations: `qdorder30` (order 30, tolerance 1e-32) now differs from the run of record by the plan tolerance
only; `qdtol` (order 30, tolerance 1e-20) is unchanged.
The star's own error is bounded by the left start, O(r_s^5) = 1e-40, in both lanes; it is common to the two lanes and does not
enter their difference.

A11 (2026-12-24, after run_02 Q1 at eps = +1). The first Q1 run (`run_02_q1`) centered window E on the 8-digit sigma^2 = 0 token of
RESULTS.md's stored fit (0.92584444), and compared dd with that table. Design 12.5 says the 22-digit omega_0 of 5.3's table, and the
comparison with 5.3's table. The driver now reads `taylor_radial.md` 5.3 (`crate_crossing`). The offset was 1.6e-8 (eps = +1) and
2.9e-8 (eps = -1) against a spacing h = 2.5e-4, the same in both lanes, so the |qd - dd| of the two lanes is not affected; the Q1
run of record is repeated with the design's center (`run_03_q1`), and `run_02_q1` stays here as the first draft, not quoted as a result.

A12 (2026-12-24, after dev_02, dev_05, dev_06). Two deviations from 12.2.
(a) The start. 12.2 starts the node states from plain Taylor integration of the two regular columns and the two Z columns with
no Gram-Schmidt. At alpha_0 = 3.0 the regular columns grow by 157 e-folds from r_s to r_m = 130.8, the two columns become
parallel in double-double, and the 4 x 4 mismatch at r_m has a smallest singular value of 0 (dev_02: null_ratio 0, Newton does
not start). The start generator now carries each 2-plane as an orthonormal frame, re-orthonormalized at every table boundary
(Gram-Schmidt per lane in (A, A', Gt, chi/x^2)), keeps the R factors, takes the null vector of the equilibrated 4 x 4 matrix at
r_m, and gets the node values by backward substitution through the R factors (null_ratio 1.6e-5 at alpha_0 = 3.0). Newton, the
unknowns, the equations and the bars are unchanged; the start only decides the basin.
(b) The layout. At 6 e-folds per segment the alpha_0 = 3.0 solve stalls at |F| about 8e-27 (dev_05, not converged at the design's
1e-28, 25 iterations not reached: the step no longer reduces the residual). 12.2 says "the segments are halved (6 -> 3 e-folds),
reported as a deviation": at 3 e-folds (K = 87, 3528 unknowns) it converges in 3 iterations to 1.7e-29 (dev_06). The tolerance is
not changed. The layout of record is 3 e-folds (`efolds=3`); L1 compares it with 6 e-folds, which does not reach 1e-28.

A13 (2026-12-24, after dev_07). Three changes to the code and one thing not done.
(a) At alpha_0 = 2.0 the start's (a, b) = (-7.05, 85.7) of lane 3 (gauge 0.12) gives a normalization a + 0.12 b = 3.24 against
0.05 |(a, b)| = 4.3, and the build refused ("the gauge row is nearly orthogonal", dev_07a_a2). The gauge of such a lane is now -t
and, if that also fails the same test, t = (b/a)(1 + 0.05 (j + 1)); the gauges used are printed (`gauge`). A gauge is a free choice
and G1 compares the gauges used; lanes that pass keep the table's gauge, so the alpha_0 = 3.0 runs are unchanged.
(b) `eigR` now scales the far radius by 3/40 instead of fixing r_t = r_m + 3/kappa_min, so that R1's pair (rfar 40 and 60) stays a
pair under the mutation and R1 can fire; with the default rfar the mutation is as 12.6 states it.
(c) The qd planted lane promised in 12.4 is not done: `build`, `EigenEq` and the J table are double-double throughout, and the
only consumer of a qd eigen lane is the optional Q2, which is not run. P-E is reported for the dd lane alone, and the report
says so.

Development runs of the mutations on the old build (dev_07, 3e0bb3c, efolds 3, alpha_0 = 3.0, not quoted as results): `eignorm`
stays at the start (3.6e-9 from D, as predicted), `eigj1scale` moves the root by 1e-6 relative, `eigj1drop` ends with "singular
or non-finite pivot", `eigR` moves sigma^2 by 5.8e-7 (lane 0) with a lane spread of 3.2e-6. The predicted range for `eigR` was
1e-6 to 1e-1; lane 0 is 5.8e-7, below it, and still far above the bar of 1e-18.

A14 (2026-12-24, before run_04; the prediction is written before the diagnostic runs). S3q missed in `run_02_s3q` at the declared
settings (rnorm 60, rs 1e-8, rclass 90, stol 1e-62): relative M 5.4e-37 (eps = +1) and 2.1e-36 (eps = -1), bar 1e-45. That result
stays as the S3q result at the declared settings, and it is rerun on 197d08e (`run_05`).
Cause found by reading `star_ref.rs` and `bvp.rs`, not yet by a run: the BVP fixes Z (1 - 2 m / R) = 1 at its far node
R = r_t = r_cut + 80 / k (about 200), the shooting fixes it at r_norm = 60 (`f2`). The star's field energy beyond 60 makes
Z (1 - 2 m / r) - 1 nonzero at r = 60 by the amount of P(60), which falls as exp(-2 k r). The dd layout's tail is 40 / k, so its R is
within 1 of 60 and S3 did not see it. The declared rs and r_class do not enter this.
Prediction for relative M of |shooting - BVP| at eps = +1, omega = 0.75 (k = 0.66144), scaled from the measured 5.4e-37 at 60 by
exp(-2 k (r_norm - 60)): 1.7e-25 at r_norm 40, 3.0e-31 at 50, 5.4e-37 at 60, 9.7e-43 at 70, 1.7e-48 at 80, 5e-60 at 100. At 100
the shooting's own limits (stol 1e-62, rs, r_class) take over. P_c and Z_c follow with their measured ratios (0.15 and 0.5 of M).
It is falsified if the values at 40 and 50 are not within a factor 10 of these, or if the value does not fall at 80 and 100.
`run_04_*` holds r_norm 100, 80, 50, 40 (r_class = r_norm + 30). The rs (1e-7 and smaller) and r_class (120 and larger) series that
the coordinator asked for is run at the r_norm where the normalization no longer limits, and at r_norm 60 for one value of each
to show whether they move the 60 result.

A14a (2026-12-24, after the coordinator's two additions, before `run_04` starts).
(1) The model's value at r_norm 60. The model is M_rel(r_norm) = c exp(-2 k (r_norm - 60)) with one constant c per eps, and c is the
measured value at 60 (5.4e-37 at eps = +1), so its value at 60 is the anchor and not a prediction. Interpolating the model's own
values at 50 (3.00e-31) and 80 (1.75e-48) log-linearly in r gives 5.40e-37 at 60, the anchor. The 2.1e-36 is the eps = -1 value
(its own anchor, k = 0.64957); the comparison with it does not apply to eps = +1. The model has no absolute prefactor: an
anchor-free value needs the BVP star's own Z (1 - 2 m / r) - 1 at r = 60 and its derivative with respect to Z_c, which `qdstar`
does not print. Nothing here says the prefactor is explained; only the scaling in r_norm is tested.
(2) Pass rule for the explanation (the normalization radius), declared before the runs. With M_pred(r) = 5.4e-37 exp(-2 k (r - 60)),
k = 0.66144 (1.67e-25, 3.00e-31, 1.75e-48, 5.65e-60 at 40, 50, 80, 100):
- N1: at r_norm 40 and 50, the measured relative M is within a factor 10 of M_pred, and the measured relative P_c and Z_c are
  within a factor 10 of 0.15 M_pred and 0.5 M_pred (their ratios to M at 60).
- N2: at r_norm 80 the measured relative M is at most 5.4e-41 (a fall of 1e4 from 60, against the predicted 3e-12).
The explanation is supported if N1 and N2 hold and falsified if either fails. Two further lines are reported and are not part of
the rule: N3, relative M, P_c and Z_c at 80 and 100 against the bar 1e-45 (the agreement at the matched radius), and N4, whether
they are within a factor 10 of M_pred (if they lie above it, another limit sits there and the rs and r_class series says which).
`run_04` is a post hoc diagnosis of the declared S3q miss and is labeled so. The S3q result of record is the declared-settings
run: not met (2.1e-36 against 1e-45), rerun on 197d08e as `run_05`. `run_04b` adds r_norm 100 at eps = -1 (omega 0.7603; anchor
2.1e-36, predicted 5.7e-59), for N3 at both eps.

A14b (2026-12-24, coordinator's note on N2). N2 tests only the direction and size of the fall from r_norm 60 to 80 (at least 1e4,
where the model gives 3e-12). It does not test the predicted 1.75e-48. That value is compared in N4, and the report prints the
measured relative M at 80 beside it. No error floor below 5.4e-41 is claimed for the shooting or the BVP before the run.

A15 (2026-12-24 04:35, after `run_04_rnorm100` and `run_04_rnorm80`, before the rs and r_class series). Measured at eps = +1 so far
(relative to the BVP star, r_class = r_norm + 30, rs 1e-8): r_norm 100: P_c 4.6e-61, Z_c 4.4e-54, M 2.0e-60 (predicted M 5.65e-60);
r_norm 80: P_c 2.0e-49, Z_c 6.5e-49, M 1.32e-48 (predicted 1.75e-48, 0.15 and 0.5 of it for P_c, Z_c). N2 and N3 hold at 80.
The coordinator asked for the shooting at three values of rs (1e-7 and two smaller) and of r_class (120 and two larger). They are run
at r_norm 100, where the normalization mismatch (5.65e-60) is far below everything else, so that they show the shooting's own
limits; the declared run's offset is r_class = r_norm + 30, so the series is 130 (the run above), 160 and 190. rs: 1e-7, 3e-8, 1e-8
(the run above) and 3e-9; 1e-9 is not tried, since at order 30 the plan's step tol / |c_n| with |c_n| = rs^-30 = 1e270 underflows (A10).
One value of each at r_norm 60 (rs 1e-7, r_class 120) shows whether they move the declared 5.4e-37.
Predicted before running: the start's O(rs^5) error is the same function of (P_c, Z_c) in the BVP's left state and in the shooting's
`central_state` (both are the leading order in r), so it moves both stars and not their difference; the classification resolution is
exp(-2 k r_class) = 1e-75 at 130. Pass rule, declared now:
- P1: at r_norm 100, for every rs and r_class above, relative P_c, Z_c and M are each at most 1e-45 (the bar) and the largest of
  the three is at most 1e4 times that of the run at rs 1e-8, r_class 130 (4.4e-54), i.e. at most 4.4e-50.
- P2: at r_norm 60, relative M with rs 1e-7 and with r_class 120 is within a factor 10 of 5.4e-37.
If P1 fails at some rs or r_class, that setting limits the shooting and the report says at which value. If P2 fails, the
normalization radius does not explain the declared miss alone. A failure of the run itself (an assertion in the plan) is reported
as the setting's limit, not retried with another value.
`run_06_*` holds them; they are post hoc diagnoses like `run_04`.

A16 (2026-12-24 05:05, after `run_04_rnorm50` and `run_04_rnorm40`). Verdict on A14a, all at eps = +1, relative to the BVP star, post hoc.
Predicted M = 5.4e-37 exp(-2 k (r_norm - 60)), k = 0.66144; P_c and Z_c predicted at 0.15 and 0.5 of it.

| r_norm | rel P_c | rel Z_c | rel M | predicted M | M / pred | P_c / (0.15 pred) | Z_c / (0.5 pred) |
|---|---|---|---|---|---|---|---|
| 40 | 3.83e-26 | 1.25e-25 | 2.54e-25 | 1.67e-25 | 1.52 | 1.53 | 1.50 |
| 50 | 5.50e-32 | 1.79e-31 | 3.64e-31 | 3.00e-31 | 1.21 | 1.22 | 1.19 |
| 60 (declared, anchor) | 8.2e-38 | 2.7e-37 | 5.4e-37 | 5.4e-37 | 1 | 1 | 1 |
| 80 | 1.99e-49 | 6.50e-49 | 1.32e-48 | 1.75e-48 | 0.76 | 0.76 | 0.74 |
| 100 | 4.62e-61 | 4.40e-54 | 2.05e-60 | 5.64e-60 | 0.36 | 0.55 | 1.6e6 |

- N1 (40 and 50 within a factor 10 on M, P_c, Z_c): holds, the largest ratio is 1.53.
- N2 (M(80) <= 5.4e-41): holds, 1.32e-48.
- A14a: supported. The model (normalization radius) predicts the measured fall over 60 orders of magnitude within a factor 3 at
  every r_norm other than the anchor; the slope's check is the ratio drifting 1.5, 1.2, 1, 0.76, 0.36 over r_norm 40 to 100, so
  the measured fall is slightly faster than exp(-2 k r) (a factor 4 over 60 units of r_norm, i.e. an exponent about 2.3 % larger
  than 2 k; not explained, a second term or the anchor's own offset would do it).
- N3 (80 and 100 below the bar 1e-45), reported beside the rule: holds for P_c, Z_c, M at both, Z_c(100) = 4.4e-54 included.
- N4 (within a factor 10 of the prediction), reported beside the rule: holds for M and P_c at 40 to 100 and for Z_c at 40 to 80;
  Z_c at 100 is 1.6e6 above its prediction. Another floor sits there (4.4e-54), below the bar by 9 orders; its cause is not
  determined (A15's series at r_norm 100 shows whether rs or r_class moves it).
The declared S3q result stays: not met at 2.1e-36 (eps = -1) and 5.4e-37 (eps = +1, run_02 draft) against 1e-45.

A17 (2026-12-24 05:20, why `qdtol` and `qdpi` missed their predictions; `star_shifts.py`, output `star_shifts.txt`).
The coordinator asked for the reason. What the per-star shifts of the nine qd stars (eps = +1) show:
- `qdtol` (plan tol 1e-20, order 30): N and M shift by -3.1e-20 to -3.8e-20, as predicted (at least 1e-20). The shifts are smooth in omega
  (spread over the window 2.2e-21 in N, 2.6e-21 in M). omega_N and omega_M are the locations of the extremum of the interpolating
  polynomial, so they move by the slope of the shift across the window, and the observed 1.1e-20 and 1.5e-20 are smaller than the
  star shifts. 12.6 wrote omega moving by at least 1e-17, a factor 1e3 above the star shift, with no derivation; that factor was wrong.
- `qdpi` (eps times 1 + 2.2e-16, the double's epsilon, not 1e-16): M shifts by a uniform 2.201e-16 on all nine stars (spread 6e-20), N by
  -1.8e-18 (spread 6.7e-20). The eps scaling is a uniform factor on M(omega), which cannot move its extremum; omega_M and omega_N move
  by 3.4e-19, of the order of the spread over the window. 12.6 predicted omega moving by about 1e-16 as if the star shift moved the
  extremum one to one.
- `qdorder30` (tol 1e-32): shifts 8.7e-32 (M), 1.4e-31 (N), as predicted (at most 1e-26 on omega).
The `qdtol` check fires at 1.1 to 1.5 times the bar 1e-20 (coordinator's ruling: say so where the check is described, keep the bar):
a tolerance error smaller than this mutation's, by a factor of 1.5 or more, would pass E2.

A18 (2026-12-24 05:08, the coordinator's ask on Z_c at r_norm 100: is the 4.4e-54 the qd BVP star's own floor?). The shooting is not rerun.
Five qd stars at eps = +1, omega = 0.75, order 30, one process each (about 20 s), `run_06_bvp_*.jsonl`, record field `qd.zc`:

| Name | Setting changed from the declared (tail 80, ptol 1e-62, ntol 1e-56, 12 iterations) |
|---|---|
| `bvp_decl` | none (reproducibility; the star behind `run_04_rnorm100`) |
| `bvp_tail100` | tail 100: the far node moves from r_t = r_cut + 80/k to r_cut + 100/k |
| `bvp_tail120` | tail 120 |
| `bvp_ntol60` | Newton stop 1e-60, 16 iterations |
| `bvp_ptol58` | plan tol 1e-58 (another step grid) |

Rule, declared now. D = the largest |Z_c / Z_c(bvp_decl) - 1| over the four changed settings.
- B1: D >= 4.4e-55, i.e. the BVP's own Z_c moves by within a factor 10 of the 4.4e-54 excess or more: a floor of the qd BVP explains it
  (it is a lower bound on the BVP's error, since it is a spread over settings).
- B2: D < 4.4e-55: the BVP star's Z_c is determined to better than the excess, which then stays open (it sits in the shooting).
- Reproducibility: `bvp_decl` Z_c equals the stored `qd.zc` of `run_04_rnorm100` to 1e-58 relative, or the comparison is not valid.
Moving the far node changes the BVP's normalization radius by exp(-2 k dr) = 1e-70 or less, so a change of Z_c under `bvp_tail*` is
numerical, not physical. P_c and M are printed beside Z_c. `run_06b_bvp_floor.sh` runs them after run_05, then `run_06_s3q_series.sh`.
Stamp correction: A17 is stamped 05:20 and its issue post 05:25, both written ahead of the clock; the real times were 05:03 and 05:07.
A17 is already pushed and stays as it is.

A19 (2026-12-24 05:37, after `run_04b_rnorm100_em`, eps = -1, omega = 0.7603, k = 0.64957, post hoc). A14's prediction for eps = -1 was M(100) = 5.7e-59
from the anchor 2.1e-36 at 60 (draft run_02, 33ff4b6; precisely 2.141e-36, giving 5.78e-59). Measured at r_norm 100, relative to the BVP star:
P_c 5.53e-60, Z_c 1.74e-59, M 3.45e-59. Ratios to the model (M; P_c over 0.15 M_pred; Z_c over 0.5 M_pred): 0.60, 0.64, 0.60.
All three are within a factor 10 of the prediction and below the bar 1e-45 by 14 orders. The Z_c floor seen at eps = +1 (4.4e-54) is not
there at eps = -1: Z_c follows the model at 100. Whatever sets the eps = +1 excess is therefore not a general limit of the method
at r_norm 100. (Declared S3q at eps = -1 is the draft's 2.1e-36; the declared rerun on 197d08e is in `run_05_s3q.log`.)

A20 (2026-12-24 05:38, `eigj1drop` rerun, `run_05_m_eigj1drop.log`, exit 1 by failed checks, 41 s, driver 87c5ee3). P-E and E1 fail cleanly:
fnorm shows "singular or non-finite pivot at column 400 / 480 / 1200 (P-E) and 2520 / 3520 (E1)", converged False, sigma^2 stays at the start
(6.10e-10 and 3.65e-9 from D). The 12.6 prediction (Newton fails or does not converge) holds. `run_03_m_eigj1drop.*` (exit 1 by the driver's
exception) stays as the first attempt.

A21 (2026-12-24 06:23, the declared S3Q run on 197d08e, `run_05_s3q.log`, `s3q.jsonl`, exit 1 by the failed check). Worst relative difference 2.1e-36 (limit 1e-45):
eps = +1: P_c 8.2e-38, Z_c 2.7e-37, M 5.4e-37 (shooting 1275 s); eps = -1: P_c 3.4e-37, Z_c 1.1e-36, M 2.1e-36 (shooting 1427 s). Identical to the draft's `run_02_s3q` to the digits
quoted. S3q is not met at the declared settings; the diagnosis (A14a, A16, A19) is post hoc and does not change that.

A22 (2026-12-24 06:28, the A18 BVP-floor test, `run_06_bvp_*.jsonl`, all exit 0, 33 to 58 s each, `bvp_floor.py` and `bvp_floor.txt`). Reproducibility holds: `bvp_decl` Z_c equals the
stored `qd.zc` of `run_04_rnorm100` exactly (bar 1e-58). Rule B1 fires: D = 1.96e-53 (`tail100`; `tail120` 6.8e-54, `ptol58` 6.2e-54, `ntol60` 4.4e-54), above 4.4e-55, so a floor
of the qd BVP star explains the 4.4e-54 Z_c excess at r_norm 100. P_c and M of the star move by at most 2.6e-60 and 2.0e-58. Post hoc, not part of the rule: the shooting's Z_c at
r_norm 100 equals the `ntol60` star's to all 60 printed digits (the other four stars differ from it by 1.8e-54 to 1.5e-53), so the excess is the declared star's last Newton step
(stop 1e-56; one more iteration reaches 4.2e-63). One match does not show the BVP converged to that level; the four settings spread over 2e-53. None of this reaches the declared
S3q, whose differences at r_norm 60 are 1e-37.

A23 (2026-12-24 06:29, the series start). `run_06_s3q_series.sh` waited on `^exit queue` in `run_05_queue.pid`, a line written before the wait began, and `wait-arriba log` matches
only later lines, so it did not start at 06:27. I stopped its `wait-arriba` child by its PID (776168) and the series started at 06:29:05 with the settings of A15 unchanged.

A24 (2026-12-24 06:30, the coordinator's two points on A22; A22's text stays as pushed). (1) Wording: the Z_c excess at r_norm 100 is *consistent with a floor of the qd BVP star*.
It also holds at the stricter threshold D >= the excess itself (4.4e-54): D / excess = 4.5, and the smallest single move (`ntol60`) is 4.4e-54. The rule's text (B1/B2, threshold
4.4e-55) is in raw commit e58aaffc9 (05:38, on origin/main before the stars started at 06:23); the stars' files are first in 98a2cc58e (06:24) and A22 in 84e313c80 (06:28).
(2) D is a relative change, |Z_c / Z_c(bvp_decl) - 1|, as A18 defines it, and every "rel" value in A22 and the issue posts is that (4.4e-54 is the `rel_zc` of
`run_04_rnorm100`, 4.3966e-54). The absolute changes are 2 % larger (Z_c = 1.0196): tail100 2.0e-53, tail120 6.96e-54, ntol60 4.48e-54, ptol58 6.33e-54. `bvp_floor.py` now prints
both, labeled, and the verdict line says "consistent with"; `bvp_floor.txt` is its output. The verdict does not depend on the form.

A25 (2026-12-24 10:40, the rs and r_class series of A15, `run_06_n*.jsonl`, all seven exit 0, 24 to 40 min each, `series_p1p2.py`, `series_p1p2.txt`; started 06:29, done 10:40). Relative to the BVP star, eps = +1:

| r_norm | setting | rs | r_class | rel P_c | rel Z_c | rel M |
|---|---|---|---|---|---|---|
| 100 | declared | 1e-8 | 130 | 4.617e-61 | 4.397e-54 | 2.047e-60 |
| 100 | rs 1e-7 | 1e-7 | 130 | 6.157e-61 | 1.699e-54 | 5.025e-60 |
| 100 | rs 3e-8 | 3e-8 | 130 | 5.611e-61 | 2.314e-54 | 4.707e-60 |
| 100 | rs 3e-9 | 3e-9 | 130 | 5.384e-61 | 6.807e-54 | 3.319e-60 |
| 100 | r_class 160 | 1e-8 | 160 | 4.617e-61 | 4.397e-54 | 2.047e-60 |
| 100 | r_class 190 | 1e-8 | 190 | 4.617e-61 | 4.397e-54 | 2.047e-60 |
| 60 | declared (run_05) | 1e-8 | 90 | 8.229e-38 | 2.684e-37 | 5.450e-37 |
| 60 | rs 1e-7 | 1e-7 | 90 | 8.229e-38 | 2.684e-37 | 5.450e-37 |
| 60 | r_class 120 | 1e-8 | 120 | 8.229e-38 | 2.684e-37 | 5.450e-37 |

P1 holds: every value is at most 6.8e-54, 9 orders below the bar 1e-45 and within 1.6 of the declared run's largest (limit 1e4). P2 holds: at r_norm 60 relative M with rs 1e-7
and with r_class 120 is 1.009 times 5.4e-37; against the declared run the three values agree to 2.4e-13 (rs) and 1.1e-13 (r_class), so neither setting moves the declared miss.
`--mutate=scale` (every value x 1e10) fires P1's bar and both P2 lines (exit 1). What the series shows: the r_class values 160 and 190 reproduce the declared run's P_c, Z_c and M to all
16 printed digits (the classification resolution exp(-2 k r_class), 1e-75 at 130, is below them); the rs values move P_c by 1.2 to 1.3 times and M by 1.6 to 2.5 times (M stays at the size of the normalization
mismatch at 100, 5.6e-60) and Z_c from 1.7e-54 to 6.8e-54 as rs falls from 1e-7 to 3e-9, a trend (not a convergence) that stays inside the spread of the BVP star's own Z_c (A22, up to 2e-53).
The shooting at r_norm 100 is therefore limited by its normalization mismatch (M, P_c) and by the BVP's Z_c floor, not by rs or r_class, over rs 3e-9 to 1e-7 and r_class 130 to 190.
The shooting times (1275 to 2356 s) follow the machine's load, not the setting. `graphs/s3q_rnorm.svg` (regenerated, the Z_c label now says BVP floor) holds the r_norm series.
