# I559-rpi5 report: c04 both ways and c03 below alpha_0 = 1.15

Machine rpi5-ubuntu. Issue: https://github.com/nmoinvaz/negative-mass/issues/559. Code: branch `wip/i559-c04-c03`, `phase2/nonradial/chain559*.py`.
Every number below is read from a file in `runs/` that `python3 chain559_summary.py <cmd>` writes (commands in the last section).

## Answer

c03 stays growing (Re s > 0 by both the root rule and the delay sign) at all three accepted stars from 1.15 down to 1.1344, where Im s is 0.9608 of 1 - omega. P4 is
therefore not falsified, but the chain stops at the window guard (0.97 (1 - omega)), so Im s never reaches 1 - omega and P4 is scored only to that point (numerical
evidence, not proved). c04 is growing at all seven accepted stars (1.2469 to 1.3031) by the delay sign, and by the root rule at the anchor 1.3000 only; neither family has a sign
change, so there is no bracket.

## Acceptance

| item | result |
|---|---|
| class at each star by root rule and delay sign | c03: 3 of 3 growing by both (R1-R5 pass; S ladder resolved via A7). c04: 1.3000 growing by both; the other 6 stars growing by S only (D `parts` skipped by the budget, A6/A8) |
| bracket with box counts on both sides | none: no sign change in D or S in either family |
| P4 (c03 below 1.15 keeps Re s > 0 until Im s reaches 1 - omega) | SUPPORTED (numerical evidence, not proved): 3 stars, no falsifier, last star 1.1344, Im s / (1 - omega) = 0.9608. Not scored beyond 0.97 (1 - omega) |
| each check has a mutation that fires | all declared mutations that ran fired except the two E ones listed under failures; the four c04 box-count star mutations were not run (A8) |
| #557 energy at the last three accepted c03 stars and c04's two ends | run at all 5 (c03 has exactly 3 stars): E < 0, pred / S = 1.0000 at each, E0 ok, E1 pass |
| planted checks first | selftest, steps, qcheck_130/115, synth, p5_a6, p7b, p9, p3_c03_w, p3_c04_z pass with mutations fired; failures below |

## Stars (runs/STARS_c03.md, runs/STARS_c04.md)

| family | alpha_0 | Re s (D) | Im s | 1 - omega | Im s / (1 - omega) | D | S | class |
|---|---|---|---|---|---|---|---|---|
| c03 | 1.1500 | +8.8979e-09 | 0.523803 | 0.577162 | 0.9076 | growing | growing | growing |
| c03 | 1.1375 | +2.1496e-08 | 0.546980 | 0.576194 | 0.9493 | growing | growing | growing |
| c03 | 1.1344 | +2.6086e-08 | 0.553303 | 0.575865 | 0.9608 | growing | growing | growing |
| c04 | 1.3031 | +2.2355e-09 | 0.510708 | 0.566760 | 0.9011 | not run | growing | growing (S only) |
| c04 | 1.3000 | +2.4245e-09 | 0.512637 | 0.567173 | 0.9038 | growing | growing | growing |
| c04 | 1.2938 | +2.8367e-09 | 0.516613 | 0.567985 | 0.9096 | not run | growing | growing (S only) |
| c04 | 1.2875 | +3.3063e-09 | 0.520824 | 0.568789 | 0.9157 | not run | growing | growing (S only) |
| c04 | 1.2750 | +4.4105e-09 | 0.529727 | 0.570322 | 0.9288 | not run | growing | growing (S only) |
| c04 | 1.2500 | +7.4954e-09 | 0.550069 | 0.573093 | 0.9598 | not run | growing | growing (S only) |
| c04 | 1.2469 | +7.9804e-09 | 0.552861 | 0.573405 | 0.9642 | not run | growing | growing (S only) |

Re s here is the D root. The S estimate (-eta) agrees with it at the three c03 ladder stars and at c04's anchor (CX ok, `runs/CLAIMS.json`; mutation `d_shift` fires at 4 of 4).
Both chains ended at the window guard (c03 lost at 1.1313, c04 down at 1.2438: the attempt returns a root that is not the followed zero) or on non-convergence (c04 up at 1.3063,
after one accepted step). The branch point 1 - omega is therefore not reached by either chain.

## Energy (runs/ENERGY.md)

| star | Re s (S) | E | L_out | pred / S |
|---|---|---|---|---|
| c03 1.1344 | +2.6086e-08 | -3.07087e-03 | +4.0053e-11 | 1.0000 |
| c03 1.1375 | +2.1496e-08 | -3.26406e-03 | +3.5082e-11 | 1.0000 |
| c03 1.1500 | +8.8979e-09 | -4.03866e-03 | +1.7968e-11 | 1.0000 |
| c04 1.2469 | +7.9804e-09 | -1.29250e-02 | +5.1573e-11 | 1.0000 |
| c04 1.3031 | +2.2355e-09 | -1.82894e-02 | +2.0443e-11 | 1.0000 |

pred = -L_out / (2 E). E1 takes the S pole and the same background snapshot as input, so it is not independent of the S pole (see "What D and S share").

## g and eta / g^2 (runs/G_c03.md, runs/G_c04.md; reported, no bar; H is a conjecture and #559 registers no prediction)

| family | outcome | g range | eta / g^2 range |
|---|---|---|---|
| c03 (3 stars) | O2 NO SIGN CHANGE | +1.7974e-04 to +3.3659e-04 | -0.2302 to -0.2754 |
| c04 (7 stars) | O1 TOUCH | +3.9477e-05 (1.2500) to -2.3391e-05 (1.2750); sign change in (1.2500, 1.2750) | -4.809 to -10.41 |

In c04, eta stays negative (growing) and finite through the sign change of g (eta -7.4954e-09 at 1.2500, -4.4105e-09 at 1.2750); no star lies inside (1.2500, 1.2750).

## What D and S share

| shared | not shared |
|---|---|
| background snapshots (`SnapBG`) and `tail_coef`; the coefficient matrix; the star's `r_edge` rule | D: complex secant/compass tracking of the zero of #6's determinant, winding and box counts. S: eta and the delay sign from real-axis scattering, ladder of guesses, ten variants |
| E (energy) takes the S pole and the same snapshot | E: the quadratic form and the outgoing luminosity, computed from the mode itself |

Agreement of D and S at a star therefore checks the zero and the estimator, not the background.

## What failed or disagrees (reported, none repaired by loosening a bar)

- **Chain checks** (`runs/*.report.txt`): `c03_down` F4 (reached 1.1344, lost at 1.1313: window), C3 (1 of 2 attempts phase-fit rms 0.2099 deg, bar 0.20), F11 (ring top above the ring guard).
  `c04_down` F4 (reached 1.2469), C3 (0.2607 deg), F7 (1.2875: 1 variant root misses the root bars; spread 2.49e-13), F11. `c04_up` F4 (reached 1.3031, lost at 1.3063: nonconv),
  F7 (1.3031: 3 variant roots miss the root bars; spread 1.64e-13). The anchors `c03_anchor` and `c04_anchor` pass all 12.
- **c04 reference** (A3): the declared start was #549's fit estimate, not a root of D; `p3_c04_w` FAIL is that premise. The D root (`hist/Z549_c04.json`) is the start used.
- **K2, K3, K2e, K3e at c04** FAIL (r_edge 31.5 puts the c04 star outside the declared tail bars); reported, not gated (A4). The first six K3 runs also failed on a launcher fault (A5, rerun `K3b_*`).
- **P2** (#556 planted ladder): the 4 barred widths fail at w = 1e-13; reported, not gated.
- **E mutations**: `drop_H0F` and `Ecut3` did not fire (E0 and E1 both pass); `noBW` fired by E1 only. These two energy-code terms are not tested by E0/E1 at this star.
- **S ladder** was "undetermined" at every star until A7: `cand` did not write its ladder verdict `rv` once A4 emptied `E.PRED_ELLS`. A7 rebuilds `rv` from the ten T jobs with #556's rule;
  that is the same estimator in other processes, not an independent check. `stars --mutate=rv_shift` turns every ladder class back to undetermined (it fires).
- **Budget**: A6 skipped 27 jobs at 6.50 h counted; A8 released 17 of them (all ran, exit codes as declared, 6.95 h counted at the end). Still skipped: `parts` of the six other
  c04 stars (so their D class is "not run"), and `M_c04_1.3000_box_{shift,conj,coarse,w_fixed}` (no box-count mutation ran for #559). `parts_c04_1.3000` was stopped by me (rc 143)
  and rerun as `parts_c04_1.3000_rel`.
- **Not run**: the `p5_a5` pair of #552 was skipped; `REG` and its mutation `reg_missing` are off (no prediction registered).

## Commands (from the nonradial directory of the worktree; `. env559.sh` sets `PY`)

    python3 chain559_summary.py checks | stars | claims | claims --mutate=d_shift | p4 | energy | g | all
    python3 chain559_summary.py stars --mutate=rv_shift

The queue: `scripts/launch_I559.sh`, `launch_I559_budget.sh`, `launch_I559_rel.sh`; lists in `lists/`; every log in `logs/`; exit codes in `done/`; timing in `queue.log`.
