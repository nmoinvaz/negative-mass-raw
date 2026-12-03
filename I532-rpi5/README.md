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
