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
