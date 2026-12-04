# I532-rpi5: contour first moment and binary128 locator for the l = 3 zeros of #501's collocation matrix

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB; shared with choptuik-large-d). Issue:
https://github.com/nmoinvaz/negative-mass/issues/532 (task agent `negative-mass-rpi5-i532-me2`).

Code of record: branch `wip/i532-moment` of nmoinvaz/negative-mass. Every log's first line carries its date, the commit
(HEAD of the worktree when it started), the script and its arguments; its last line the exit code. No log is overwritten.
Independence from #501: no import of `polar_solver.py`, `compact_polar*.py`, `winding2*.py` or the #366 to #520 scripts; the
only shared code is `indep_polar501.Problem` (assembly, bordered Newton) and its generated coefficient module.

    I532-rpi5/
      README.md
      scripts/ run_job.sh  jobs_C0.txt launch_C0.sh        (runs of record, 3 at a time, nice 10)
      logs/dev/   development runs, before the declarations below
      logs/real/  runs of record, tags as declared below

This README is written in stages. Each stage is committed to this repository before the runs it declares.

## Stage 1 (written before any run of record)

### What was built and found before this README

`indep_moment532.py`: (a) the contour moments mu_p = (1/2 pi i) closed integral (s - c)^p tr(M^-1 M') ds on a circle of
radius rho about c, trapezoid rule on K points, M' by a central difference of `Problem.assemble`; z = c + mu_1 / mu_0 for
one enclosed zero; (b) `ExtBG`; (c) `--newton`, #531's driver line format.

**Finding (discrepancy with #501, #528, #531; reported, not fixed there).** `SnapBG`/`OwnBG` carry no exterior. The mini
background ends at R = x[-1] = 60, and scipy's CubicHermiteSpline continues its last cubic beyond R. So every mini cell
with L > 60 in #528 and #531 solved on a background whose u, psi leave the Yukawa tail (u = -k - 1/r) beyond r = 60; the
cells at L = 62 .. 68 and 70, 80, 90 are affected. `ExtBG` returns the stored spline for r <= R and the analytic exterior
beyond (u = -k - 1/r, psi = psi(R) - k (r - R) - ln(r / R), m = m(R), nu = ln(1 - 2 m / r)), the form of the star's own
outer condition. The numbers are checked by `indep_moment532_bg.py` (X1 below). The t10 snapshot extends to r = 72.43, so
`ExtBG` leaves it unchanged up to there.

### Development runs (logs/dev; no l = 3 zero of the real star, only the planted mini-star zeros of #6)

| log | what | result |
|---|---|---|
| dev_synth_{none,orient,ds,dsign,nocenter,kcoarse} | synthetic n = 400, zeros at (2.5e-4, 0.13335) and (0, 0.1357), center (0, 0.1332), rho 1e-3, K = 16, bar 1e-9 | clean 1.02e-9 (aliasing of the outside zero, (rho/D)^K = 0.4^16); rejected as a bar |
| dev_synth32_{none,orient,ds,dsign,nocenter,kcoarse} | same with K = 32 | clean 4.1e-16; orient mu0 = -1, dsign mu0 = -1, ds mu0 = 0.165, nocenter 0.133, kcoarse 1.45e-4 off |
| dev_mom_3a_L50_N451_c0 | double moment, raw background, circle on #6's s_3a, rho 1e-3, K = 16 | mu0 = 0.999983, z 4.71e-5 from #6 (the discrete zero of #528's D1, truncation offset) |
| dev_mom_3a_L60_N541_c0 | same, L = 60 | mu0 = 1.0019, z 8.55e-6 from #6 (Newton: 5.85e-6, noise 1e-8) |
| dev_mom_3a_L70_N631_c0 | same, L = 70, raw (extrapolated) background | mu0 = -0.05: failed |
| dev_mom_ext_3a_L70_N631_c0, dev_mom_ext_3a_L80_N721_c0 | same with `--bgext yukawa` | mu0 = 1e-6 and -6e-4: failed; |t_j| 16 .. 20 and 68 .. 82 against 1/rho = 1e3 |
| dev_newton_ext_3a_L60_N541 | Newton, `--bgext yukawa`, (60, 541), start 0.1335j | converged, 5.85e-6 from #6, bit-identical to #528's D1_3a |
| dev_newton_ext_3a_L70_N631 | Newton, `--bgext yukawa`, raw, (70, 631) | not converged in 30 its, 2.2e-2 from #6, rcond 1e-18 |
| dev_newton_ext_3a_L60_N541_{ell,qsign} | the same with `--mutate ell`, `qsign` | ell: converged, 5.47e-3 from #6; qsign: 30 its, last step 7.9e-9, 9.0e-6 from the unmutated zero |

The double moment fails at L = 70 and 80 on a background with the correct exterior as well, so the raw-background
extrapolation is not the only cause (the moment locator is the planned task (1); its planted check fails: see S1, M1).

### Declared checks, bars and mutations, stage 1

"Converged" (Newton): last step |ds| < 1e-9 within 30 iterations (`P.solve`, as #531). #6's references:
s_3a = -1.062289865e-07 + 0.133217383804i, s_3b = -8.968263267e-08 + 0.138146034155i (mini boson star, omega = 0.853087).
N = 9 L + 1. Start of s_3a: 0.1335j.

| id | check | bar (pass) | mutation, expected effect (dev result) |
|---|---|---|---|
| S1 | synthetic first moment returns its planted zero: n = 400, zeros (2.5e-4, 0.13335) and (0, 0.1357), center (0, 0.1332), rho 1e-3, K = 32 | mu0 within 0.02 of 1 and \|z - planted\| <= 1e-9 | `--mutate orient`: mu0 = -1 (dev, FAIL); `ds`: mu0 = 0.165 (FAIL); `dsign`: mu0 = -1 (FAIL); `nocenter`: 0.133 off (FAIL); `kcoarse`: 1.45e-4 off (FAIL) |
| X1 | `indep_moment532_bg.py`: X1a ExtBG = raw background bit for bit at r <= R; X1b ExtBG u = -k - 1/r to 1e-12 beyond R; X1c raw u(70) differs from the Yukawa value by > 0.1; X1d m beyond R = m(R) = Problem.M | all four met, exit 0 | `extk`: X1b 5.2e-3 (FAIL); `extlog`: X1b 1.7e-2 (FAIL); `extm`: X1d spread 0.63 (FAIL) |
| C0a | #531's planted cell reproduced: s_3a, (70, 631), start 0.1335j, `--bgext none`, raw and `--equil` | both do not converge (the double non-convergence of #531 reproduced) | none; a converged cell would fail this check |
| C0b | the coordinator's question: the same cell with `--bgext yukawa`, raw and `--equil` | converged and within 1e-6 of #6's s_3a (not converged or farther is the answer, reported either way) | none (a reading) |
| C0m | C0b's code path at (60, 541), raw, `--bgext yukawa`: `--mutate ell` and `--mutate qsign` move the located zero away from the unmutated one (`C0_ref_...`) | each by > 1e-6 | ell 5.47e-3, qsign 9.0e-6 (dev) |

The offset in C0 is the distance of the last iterate from #6's zero; for an unconverged cell it is the position of a
wandering iterate and not a zero. Truncation offsets: at (60, 541) the converged double zero is 5.85e-6 from #6's, so a
converged (70, 631) zero is expected below 5.85e-6 and close to 7e-7 if the offset keeps falling by 8 per 10 in L; the
bar 1e-6 (the coordinator's gate) is therefore marginal at L = 70 and s_3b is expected to fail it by truncation alone
(its offsets are 3.9e-3 at L = 40 and 1.46e-3 at L = 50). Both are reported as met or not met, with the bar unchanged.

### Stage 1 results (runs of record in logs/real; table by `indep_moment532_record.py --stage 1`, saved in record_stage1.txt)

| id | result | status |
|---|---|---|
| S1 | mu0 = 1.000000, planted zero recovered to 4.06e-16 (bar 1e-9) | met |
| S1 mutations | orient, ds, dsign, nocenter, kcoarse: each exit 1 | all fire |
| X1 | X1a 0 (bit for bit), X1b 0.0 (the same expression as the code), X1c raw u(70) = -2.9473 against -0.5361, X1d m = 0.633001 = Problem.M | met |
| X1 mutations | extk, extlog, extm: each exit 1 | all fire |
| C0a | none raw: 30 its, last step 4.5e-07, offset 1.05e-03; none eq: 30 its, 5.4e-08, 1.05e-03 | met (both do not converge) |
| C0b | yukawa raw: 30 its, last step 1.3e-05, offset 2.21e-02; yukawa eq: 30 its, 1.4e-02, 1.33e-02 | not converged (no rescue) |
| C0 reference | yukawa raw (60, 541): 7 its, last step 9.9e-10, offset 5.85e-06 | converged |
| C0m | ell moves the zero by 5.47e-03; qsign by 8.95e-06 (30 its, last step 7.9e-09) | both fire |

X1b compares ExtBG with the formula that defines it, so its value 0 is a transcription check; the content is X1a (the
exterior joins the stored spline: u(60) = -0.5384 on both sides) and X1d. The offsets of the unconverged C0 cells are
positions of a wandering iterate, not zeros. The two `none` cells end 1.9e-07 apart at 1.05e-03 from #6's zero, with
steps 1e-07 to 1e-06; the `yukawa` cells wander with steps 1e-05 to 3e-02. The exterior fix makes the double iteration
noisier, not quieter; the cause is not known.

## Stage 2 (written before any run of record of stage 2; stage 1 above stands except for the erratum)

### Erratum to stage 1

Two statements of stage 1 (and the C0 post on #532) are superseded; the post of 2026-12-03 on #532 corrects the issue.
(a) "the exterior fix makes the double iteration noisier, not quieter; the cause is not known" and the "Finding" paragraph
that presented `ExtBG` as the faithful background. `ExtBG` is not accurate enough (zero dissolves for rcut = 59, 57, 55,
50 at L = 60: `logs/dev/dev_rcut*`). (b) The stored mini star `own_star(0.853087, 8 pi, 0, 0, R = 60)` carries a
boundary-layer error that decays inward as exp(-2 k (R - r)), k = 0.5217686944, and has no background beyond r = 60. The
stage 1 cells with a stored background (C0 and the L = 70 .. 90 cells of #528, #531) are therefore not tests of the
double-precision floor. #531's F187 is not cleared at L > 60.

### Faithful background (data/)

`indep_moment532_minibs.py R out.npz` solves the same `own_star` to R = 130 and R = 150 (`data/minibs_R130.npz`:
M = 0.6330008426773865, 2597 nodes, rms 9.98e-11; `data/minibs_R150.npz`: M = 0.6330008426774066, 2597 nodes).
`bg_minibs_R130_tol12` (tolerance 1e-12) failed (mesh nodes), kept in logs/dev. Everything below uses `--bgfile
data/minibs_R130.npz --bgext none` unless a replicate says R150.

### Development runs of stage 2 (logs/dev, not evidence; summary table printed from the logs)

| log | N | L | converged | its | last step | offset from #6 |
|---|---|---|---|---|---|---|
| dev_dbl_bgR130_3a_L60_N541 (double) | 541 | 60 | no | 30 | 2.7e-08 | 5.92e-06 |
| dev_dbl_bgR130_3a_L70_N631_raw (double) | 631 | 70 | no | 30 | 2.9e-06 | 1.04e-06 |
| dev_dbl_bgR130_3a_L70_N631_eq (double) | 631 | 70 | no | 30 | 1.6e-06 | 5.60e-07 |
| dev_qnewton_bgR130_3a_L60_N541 (binary128) | 541 | 60 | yes | 6 | 5.3e-20 | 5.91e-06 |
| dev_qnewton_bgR130_3a_L70_N631_s0.1335 | 631 | 70 | yes | 9 | 4.2e-21 | 9.20e-07 |
| dev_qnewton_bgR130_3a_L70_N691 | 691 | 70 | yes | 9 | 3.6e-21 | 4.85e-07 |
| dev_qnewton_bgR150_3a_L70_N631 | 631 | 70 | yes | 8 | 4.5e-19 | 4.20e-07 |
| dev_qnewton_bgR130_3a_L80_N661 | 661 | 80 | yes | 12 | 9.2e-20 | 1.76e-06 |
| dev_qnewton_bgR130_3a_L80_N721 | 721 | 80 | yes | 14 | 7.9e-20 | 1.88e-06 |
| dev_qnewton_bgR130_3a_L80_N721_nref4 | 721 | 80 | yes | 7 | 1.4e-23 | 1.88e-06 |
| dev_qnewton_bgR150_3a_L80_N721 | 721 | 80 | yes | 14 | 2.0e-19 | 5.89e-06 |
| dev_qnewton_bgR130_3a_L80_N801 | 801 | 80 | yes | 22 | 9.7e-19 | 5.18e-06 |
| dev_qnewton_bgR130_3a_L90_N811 (also _fromL80, _nref8) | 811 | 90 | no | 60 | 3.9e-06 / 1.3e-05 / 1.2e-07 | 2.1e-04 / 6.4e-05 / 7.8e-05 |
| dev_qnewton_bgR130_3b_L70_N631 | 631 | 70 | yes | 13 | 9.7e-20 | 1.46e-04 |
| dev_qnewton_bgR130_3b_L80_N721 (also _nref4) | 721 | 80 | no | 51 / 60 | 6.5e-11 / 3.9e-05 | 3.86e-05 / 3.58e-03 |
| dev_qnewton_bgR130_3a_L60_N541_qsign | 541 | 60 | yes | 6 | 2.9e-27 | 3.07e-06 (8.97e-06 from the unmutated zero) |
| dev_qnewton_bgR130_3a_L60_N541_ell | 541 | 60 | yes | 8 | 2.4e-19 | 5.47e-03 |

Dead ends, kept in logs/dev: a residual backtracking line search of the Newton step (`--backtrack`, removed from the code)
diverged on s_3b at (80, 721) (|ds| 5e2; the residual norm is a poor merit function near this zero), and `--rscale`
(rescaling the exterior row) did nothing at (80, 721) (`..._rs1e-10`: the same zero). The double contour moment
(`dev_mom_bgR130_3a_L{70,80,90}_N*_c0`, K = 16, rho 1e-3, centered on #6) fails there: mu0 = 0.199 + 0.700i, -0.012 + 0.015i,
0.004 + 0.004i (the L = 60 moment of stage 1 counted the zero, mu0 = 1.0019).

Singular structure at the zeros (`indep_moment532_diag.py --sens` and `--scan`, double SVD of the equilibrated M(s0) at the
binary128 zeros of R130): the smallest singular value is 8.6e-17 sigma_1 (the rounding floor) with the next at 2.4e-06,
1.7e-06, 1.2e-06 sigma_1 for L = 60, 70, 80. The slope |u^H Rs M' z| of sigma_min is 6.6e-12, 9.0e-14, 7.9e-16
(|Rs M' z| = 0.95). At (60, 541), sigma_min at distances 1e-6, 1e-5 from the zero is 4e-17 .. 2.4e-16 (noise) and at 1e-4 it
is 6.4e-16 .. 7.5e-16 in all four directions, which is the slope 6.6e-12 times 1e-4. A perturbation of M by eps moves the
zero by about eps over a slope this small. The readings below (R1, R2) repeat these in logs/real.

### What an error bar is in this stage

A *spread over replicates*: the same zero located on two background builds (R130, R150) and on grids differing by about
10 % in N. It is not a rigorous enclosure and not a fit uncertainty. The distance to #6's zero mixes three things: the
truncation offset of the box (L), the spread of the discretization (N, background), and the unknown error of #6's own
reference (computed with its own background and discretization; no error bar is stated for it in #6).

### Declared checks, bars and mutations, stage 2

"Converged" (binary128 Newton, `mixed_newton`): last step |ds| < 1e-15 within 60 iterations. Recipe of record for every
binary128 solve: `--nref 4 --bgfile data/minibs_R130.npz --bgext none` (residual and column M'z in binary128, central
difference h = 1e-12; double LU with equilibration as preconditioner; `--nref 4` refinement passes of each step).
Each tag is a log in logs/real. #6's references: s_3a = -1.062289865e-07 + 0.133217383804i,
s_3b = -8.968263267e-08 + 0.138146034155i. Starts: s_3a 0.1335j, s_3b 0.1385j. N = 9 L + 1.

| id | check (tags) | bar (pass) | mutation, expected effect (dev result) |
|---|---|---|---|
| B0 | `indep_moment532_bg2.py --bg minibs_R130.npz --other minibs_R150.npz`: B0a ode_residual <= 1e-10 per component; B0b (u + k - c1/r - c2/r^2) r^3 in [1.4, 1.9] at r = 30, 50, 70, 90 and |t(90) - t(70)| < 0.1; B0c R130 vs R150 differ <= 1e-8 in A, B, u, F2 on [0.01, 90]; B0d u_60 - u at r = 55 over r = 59 is exp(-8 k) within 20 % | exit 0 | `B0_mut_{bgq,bgw,tailk,tailm,swap60,layerk}`: each exit 1 (dev: all six FAIL on their check) |
| Q1 | `--check` at (50, 451), (62, 559), (70, 631), `--s 0.1332j`, R130: double matrix vs round(quad matrix) <= 1e-12, structured apply vs dense quad <= 1e-30, FD(1e-12) vs FD(1e-9) <= 1e-15 | exit 0 at each | `Q1_mut_{qpw,qd,qhalf}_L70_N631`: matrix mismatch 1.62e-04, 1.70e-04, 4.2e-07 (dev): each exit 1 |
| S2 | `--synthq 9,10 --bar 1e-15 --nref 4`, cseed 1, 2, 3 (planted zero 0.00025 + 0.13335i, eigenvalue condition about 1e8): converged, planted distance <= 1e-15, binary128 residual <= 1e-20 | exit 0 at each (dev: distance 3e-20 .. 1e-19, residual 4e-27 .. 1e-26) | `S2_double` (`--double`, no `--nref`, cseed 1): must fail (dev: singular LU, nan, exit 1); `S2_mut_dres` (`--mutate dres`, binary128 residual of the column perturbed): residual bar fails (dev: 3.2e-09, exit 1) |
| P0 | (60, 541), s_3a, recipe of record: a reading, no bar (the offset from #6 is the truncation offset of the box) | converged | `P0_mut_qsign`, `P0_mut_ell`: each moves the located zero by > 1e-6 from P0's, converged or not (dev: 8.97e-06, 5.47e-03) |
| P1 | s_3a and s_3b at (70, 631), (80, 721), (90, 811): `P1_{3a,3b}_L{70,80,90}`: converged and offset from #6 <= 1e-6 (the coordinator's gate, unchanged) | all six cells; and offsets decrease with L for each zero (P1s) | none (the cells are the planted truth) |
| P1t | declared extra, reported separately: truncation-aware. s_3a: offset <= S(L) + off_t(L), S(L) the largest pairwise distance among the converged 3a zeros at L (P1, P2; S(90) = S(80), no replicates at L = 90), off_t(L) = 5.91e-06 x 8^(-(L - 60)/10) (P0's offset, #6's L-rate of stage 1); s_3b: offset <= 2 x 1.46e-03 x 0.374^((L - 50)/10) = 4.0e-04, 1.5e-04, 5.7e-05 at L = 70, 80, 90 (#6's own offsets at L = 40 and 50, 3.9e-03 and 1.46e-03, extended) | all six cells | none |
| P2 | replicates of s_3a, `P2_R150_3a_L{70_N631,80_N721}` (R150), `P2_N_3a_L70_N691`, `P2_N_3a_L80_N661`, `P2_N_3a_L80_N801`: converged | reported as S(L); not a pass/fail | none |
| D1 | double bordered Newton (`indep_moment532.py --newton`, 30 its, converged = last step < 1e-9) at (70, 631), R130, raw and `--equil`: `D1_{raw,eq}_3a_L70_N631` | both do not converge (the non-convergence of #531 reproduced on the faithful background; dev: both do not) | none; a converged cell fails this check |
| M1 | double contour first moment, rho 1e-3, K = 16, centered on #6's zero (control: on #6's s_3a, reference P0's zero): `M1_ctrl_3a_L60_N541`; planted cells `M1_{3a,3b}_L{70,80,90}`, R130, `--ref` #6, `--bar 1e-6` | mu0 within 0.02 of 1 and \|z - ref\| <= 1e-6 (control: ref = P0's zero) | none; dev says L = 70, 80, 90 do not pass for 3a; no dev for 3b |
| R1 | reading, no bar: `indep_moment532_diag.py --sens` at the dev binary128 zeros of R130 for (60, 541), (70, 631), (80, 721): sigma_min, next, slope | printed | none |
| R2 | reading, no bar: `--scan 1e-3,1e-2,1e-1` at (60, 541): sigma_min and sigma_2 of the double M at 8 points around the zero. A constant slope predicts sigma_min = 6.6e-12 d | printed | none |

The planted check (P1) is a pass only if every one of its six cells meets the literal bar. From dev, 3a at L = 70 and 80
are expected to converge near 1e-6 and 2e-6 (the first inside the gate, the second outside), L = 90 and 3b at L = 80
and 90 not to converge. If P1 does not pass, the report states it, part 3 (the real l = 3 zeros at alpha_0 = 1.30)
does not run, and the closing comment carries the recommended tasks. Truncation: #6's own offsets are a property of the
box and are not removed from the bar; P1t is the separate, declared reading of that.

Continuation (declared rule): for any P1 cell whose declared start does not converge, one extra run `P1c_...` starts from
the located zero of the same zero's cell at L - 10 (when that converged) with the same recipe. P1c is reported next to P1
and does not replace it in the gate.

Declared after the P1 logs were read (the gate result was already fixed by them: 1 of 6 cells within 1e-6): the rule
applies to the three cells that did not converge. `P1c_3a_L90_N811` starts from P1's 3a zero at L = 80;
`P1c_3b_L80_N721` from P1's 3b zero at L = 70. `P1c_3b_L90_N811` is a chained extra: it starts from P1c_3b_L80's zero,
only if that converged, which the strict rule above does not cover; it is reported as a reading, not as a rule
application. Recipe as P1 (`--nref 4`, `--bar 1e-6`), `--ref` #6's zero of the same zero. None of the three enters the
gate or P1s, and no P1 line is changed.

The record table is `indep_moment532_record.py --stage 2`, saved in `record_stage2.txt`; it applies exactly the bars above.
