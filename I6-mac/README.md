# I6-mac: polar stability of compact phantom stars (#6): stars, criteria, controls, mutations, logs

Machine: the coordinator's Mac (Apple M5, macOS 27, shared, load 6 to 12), runner negative-mass-mac-i6.
Issue: https://github.com/nmoinvaz/negative-mass/issues/6
Code: worktree `~/Source/negative-mass-i6`, branch `wip/i6-compact-polar` (from origin/main 756d063), driver `phase2/nonradial/compact_polar.py`.
Python `~/Source/negative-mass/.venv/bin/python`. Every run is `nice -n 10`, one or two processes, `OMP_NUM_THREADS=1`.

This file is written **before the runs of record**. It declares the stars, which background each check uses, the criteria,
the planted cases and the mutations with the effects computed in development runs (`dev/`). Nothing below is changed after
the data of the runs of record are seen; an amendment would be appended at the end, dated, and say why.

## What the pilot found (logs kept: `logs/run_01..03*`, `pilot/`, `dev/`)

1. **The crate cannot build these stars.** `taylor_polar star` panics "no bracket of the central amplitude" at alpha_0 = 1.10,
   1.15, 1.20, 1.25, 1.30 (`pilot/try_crate_star.log`). `star.rs` `bracket_pc` scans phi_c in [0.008, 0.03] in steps of 1e-4 for a
   class change (undershoot, overshoot). For a thin-wall star the overshoot window (between phi* and the point c = 0 where the
   central curvature changes sign) is about 1e-5 wide (`pilot/shotclass.log`, alpha_0 = 1.30: phi_c = 0.01880 is class "+", 0.01885
   is class "+", the star is at 0.018806). The coordinator agreed (hc, 2026-11-28): leave the crate, scan with scipy's
   `PolarProblem`, and file the bracket as its own issue. **Every D(gamma) below is scipy's, and there is no crate-against-scipy
   cross-check on a compact star.**
2. **`verify_polar.check` on #10's BVP star (tolerance 1e-8) fails at the wall: 4.3e-3 in (tt) and (rr) at l = 2** (alpha_0 = 1.30,
   radius r_half = 32.2, s = 0.05; `dev/dev_02_verify_a1.30.log`). Cause: the cubic Hermite interpolant of `solve_bvp` on a mesh
   of 1e-2 at the wall (second difference of the background). On the same star the check at the script's own radii
   (0.3, 1.5, 3, 6) gives 1.0e-6 at l = 2, above the weak-field bar. At BVP tolerance 1e-10 (4148 to 4993 mesh nodes) the check at those radii
   gives 3.0e-7, and at the wall 1.2e-4: the wall residual falls with a smoother background but stays above the bar because
   `verify_polar.py` uses a fixed FD step h = 1e-4, which at the wall is past the minimum of truncation + rounding
   (residual of (tt) against h at r_half, s = 0.05: 7e-4 at h = 1e-3, 2.8e-6 at 3e-4, 1.1e-4 at 1e-4, 1.1e-3 at 3e-5; the sweep is
   `fd_sweep` in the driver, which equals `check` at h = 1e-4 to 0.0).
3. **Cost of scipy's D on the top compact star** (alpha_0 = 1.30, l = 2, rtol 1e-10, r_m = 51.7): 1.4 s at gamma = 1, 4.4 s at 10,
   49 s at 100 (`logs/run_03_scipy_timing.log`), so about 0.5 s per unit gamma: a 100-point scan to 300 is about 25 min of one core.
   Estimate for the runs of record (below): 5 h of cpu, 2.5 to 3 h of wall with two lanes.

## Stars (all phantom, epsilon = -1, Lambda = 10240, mu = Lambda^2/4.8; `starrows`, `dev/dev_01_starrows.log`)

Built by `../radial/phantom_follow.py` on #10's steps (`stars`: start at alpha_0 = 1.10 by omega-continuation 0.66 to 0.45 then
alpha_0 continuation, h = 0.01, R = r_s + 30/k), snapshots in `stars/snap`. "T8" is #10's star (BVP tolerance 1e-8); "T10" re-solves
it on its own mesh at tolerance 1e-10 and is the background of every scan.

| alpha_0 | omega | N | M | max abs 2m/r | R | r_s | r_half | gamma_PM l = 2 (2/abs M) | l = 3 (10/abs M) |
|---|---|---|---|---|---|---|---|---|---|
| 1.10 | 0.431253 | 2.0373 | -0.9504 | 0.110 | 60.0 | 22.5 | 15.6 | 2.10 | 10.5 |
| 1.20 | 0.422999 | 7.3267 | -3.1925 | 0.240 | 64.3 | 32.1 | 24.8 | 0.626 | 3.13 |
| 1.30 | 0.432827 | 15.0674 | -6.5015 | 0.381 | 72.4 | 39.9 | 32.2 | 0.308 | 1.54 |
| control: omega = 0.7603 (B.solve_star) | 0.7603 | 0.015744 | -0.014580 | 6.8e-3 | 60 | 10.2 | | 137 | 686 |

gamma_PM(l) = (l-1) l (l+1) (l+2) / 12 / abs(M), the Dotti-Gleiser point-mass rate used in RESULTS.md (137 and 686 for the control).
The three compact stars span max abs 2m/r from 0.11 to 0.38, the issue's range "up to about 0.4" (alpha_0 = 1.3). Not run: the
intermediate snapshots 1.15 and 1.25 (kept in `stars/snap`), and alpha_0 > 1.30 (0.69 at 1.5, outside the issue's range).

## Which background each check uses

| check | background |
|---|---|
| every scan, kappa_eff table, convergence base | **T10** (BVP tolerance 1e-10) |
| `dcmp`: D at gamma = 1, 10, 100 (l = 2) | T8 and T10, reported beside each verify verdict |
| `verify`, criterion | T10, the script's own radii |
| `verify`, reported | T8 and T10 at the wall radii; "IVP" = background.py's equations integrated by DOP853 (rtol 1e-13, dense output) from T10's central data, which is a solution of the same equations but not the star (the wall position is exponentially sensitive to the central data, the IVP differs from T10 by 8 % in the lapse at the wall) so it cannot carry a scan |

Why not scan on the IVP background (the coordinator's first option): it is not the decaying star past the wall, so it cannot reach r_m
(phi_0 = 1e-9) in double precision. So the second option: the scans keep the BVP background, and `dcmp` evaluates D on both BVP
backgrounds at three gamma beside each verdict.

## Criteria (each can fail; `report` prints PASS/FAIL per line and exits 1 if any fails)

The numbers in capitals are constants at the top of `compact_polar.py`.

- **STAR** (control): T8's omega, N, M, max abs 2m/r equal #10's printed digits (`radial/RESULTS.md` section 7) for alpha_0 = 1.10, 1.30 (and omega at 1.20).
- **V1** (issue criterion 1). `verify_polar.check` as it stands (h = 1e-4), radii 0.3, 1.5, 3, 6, s in {0.05, 0.7, 5}, l = 2, 3, rng seed 0 in the
  script's order, on **T10**: every one of the 8 residuals <= V_BAR = 7e-7 (RESULTS.md section 1: "relative residual <= 7e-7", a bar that existed
  before this run), and the 1 % y'' control >= V_CTRL = 1e-5 on tt, rr, ang_tr, KGR, KGI (the weak-field phantom rows are >= 2.2e-5).
  The issue needs it to pass on **at least one** compact background; it is reported for all three, with T8 and the IVP background beside it.
- **V2** (reported): the same at the wall radii (0.5 r_half, r_half - 4, r_half, r_half + 4, r_s), against the same bar, with the FD-step sweep. It is expected to
  fail (pilot) and is reported as such, not changed. The sweep's self-check |copy/check - 1| <= 1e-12.
- **VW** (control): the same script on the weak-field star passes V1's bar, its y'' controls equal the stored `verify_polar_output.txt` lines to the printed digits (5 %),
  and rth, ang_tr, KGR equal them too; tt, rr (rounding-limited at 3e-7 to 6e-7, platform-dependent: 5.2e-7 here against 6.3e-7 stored in the dev run) must be under the bar.
- **D2** (reported): D(T8)/D(T10) - 1 at gamma = 1, 10, 100, l = 2, same sign at all three.
- **S1** (issue criterion 2). Per compact star and l = 2, 3: 100 log-spaced gamma in [1e-3, 300], rtol 1e-10, phi_cut 1e-9 (`scan_growing.py`'s settings), T10.
  (a) the scan reaches at least REACH = 1.25 times gamma_PM(l) (it reaches 28 to 975 times); (b) the largest step of ln abs D between neighbours <= JUMP = 1.0
  (weak field: 0.45 to 0.49), so no jump hides between grid points; (c) the number of sign changes of D is reported. 0 sign changes read "no growing mode on the grid"
  (*numerical evidence*, the grid caveat of RESULTS.md section 7). A sign change would be refined by brentq, tested "root-like", and followed by a convergence study that
  I would declare as an amendment. Criteria (a) and (b) fail the run; (c) does not.
- **SW** (issue criterion 3, control). The weak-field star through the same `scan` code on the stored grids: l = 2 all 100 points of `scan_eps-1_w0.7603_l2.csv`, l = 3 the 91 points
  of `scan_eps-1_w0.7603_l3.csv` with gamma <= 300: |D/D_stored - 1| <= CTRL_D = 1e-6 at every point. (RESULTS.md section 3: two machines' scans agree to 7e-9 at worst.)
  Also `mini_bs.py` rerun: sigma = 0.119519 - 5.35e-5 i to 1e-5 (MINIBS).
- **K1** (issue criterion 4, tabulation). kappa_eff and kappa_c at the 31 gamma of `kappa_eff.py` (1e-4 to 150), l = 2, 3, per star: the **sign of kappa_eff - kappa_c** is tabulated,
  with the gamma where it changes. This is not pass/fail: kappa_eff - kappa_c = s^2/(q_int - g) changes sign through the pole of q_int (a zero of the interior Zerilli
  function at r_m), which the weak-field stars do not have (q_int > g there). The dev run at alpha_0 = 1.30, l = 2 has kappa_eff - kappa_c < 0 for gamma <= 4.4e-3 and > 0 above.
  Checks that can fail: the identity kappa_eff - kappa_c = s^2/(q_int - g) to ID_TOL = 1e-7 (relative), and kappa_c(R) = -g(R) to 1e-9.
- **K2** (the mode condition): D = 0 is q_int = q_ext, i.e. kappa_eff = kappa_ext. Tabulated: kappa_eff - kappa_ext > 0 at all 31 gamma, per star and l. Fails the run if not,
  and a failure is then compared with S1's sign count (the table has 31 points; the scan has 100).
- **KW** (control): the weak-field l = 2 table through the same code equals `kappa_eff_l2_w0.7603.csv` (q_int, q_ext, kappa_eff, kappa_ext) to CTRL_K = 1e-6. (Dev: 8.7e-9.)
- **C1** (convergence, `convergence.py`'s variants: base, rtol 1e-12, phi_cut 1e-12 (larger r_m), R x 1.25, r0 = 3e-3) at gamma in
  {1e-3, 0.03, 0.3, 1, 3, 10, 40, 137}, per star, l = 2, 3, plus q_int, q_ext: D keeps its sign in all five variants at all 8 gamma; the spread over the variants at the same
  r_m (base, rtol, R, r0) <= CONV_SPREAD = 1e-3 (weak field: <= 2.6e-4).
- **P1, P2** (planted): see below.
- **MUT**: each mutation below, run alone, makes its check fail.

## Planted truth and mutations (effects computed in development runs, logs in `dev/`, before being declared)

Planted growing mode through the scan's own analysis (`planted`, on alpha_0 = 1.30, l = 2, the first 31 points of the scan grid, T10, D measured and multiplied by the planted factor):

| case | construction | pass criterion | dev result (`dev/dev_11_planted.log`) |
|---|---|---|---|
| P1 | one root at gamma = 6.531935e-3 | exactly one sign change in the interval that holds it; brentq root within PLANT_TOL = 1e-6 of it; root-like | root 6.531934978e-3, 3.5e-14, root-like |
| P2 | a pair at 0.99 and 1.01 times a level-1 midpoint (13.48e-3, 13.76e-3) | level 0 (the scan grid) sees 0 sign changes, level 1 (log-midpoints) sees exactly 2, in the intervals that hold them, roots within 1e-6 | 0, then 2, intervals [0.01278, 0.01362], [0.01362, 0.01451] |

A planted root in the full scan: `scan a1.30 2 --gmax 3 --tag devplant --plant=0.5`: one sign change in [0.467, 0.5063], root 0.5, root-like (`dev/dev_06_scan_plant.log`).
mini_bs.py's control (a published QNM through the same `PolarProblem`) is **SW**. The planted cases test the scan's detection and refinement, not the solver's response to a
physical mode; the solver's is `mini_bs.py`.

Mutations (each run alone; the check must fail; effect in the development run, alpha_0 = 1.30):

| mutation | check it targets | how | effect, dev run | log |
|---|---|---|---|---|
| `verify --mutate=eps` | V1 | epsilon flipped inside J_and_h only | worst true residual 2.0 (bar 7e-7); fails | dev_03_verify_a1.30_mut_eps |
| `verify --mutate=omega` | V1 | omega x 1.001 inside J only | 2.4e-2; fails | dev_03_verify_a1.30_mut_omega |
| `scan --mutate=jump` | S1(b) | D at the middle point x 1e3 | max abs d ln abs D 0.18 -> 6.97 (bar 1.0); fails | dev_05_scan_dev_mut_jump |
| `scan --mutate=gmax` | S1(a) | the scan's top gamma set to 0.5 gamma_PM | reach 9.75 -> 0.5 (bar 1.25); fails | dev_05_scan_dev_mut_gmax |
| `planted --mutate=coarse` | P2 | level 1 not evaluated | finest level sees 0 sign changes (needs 2); fails | dev_12_planted_coarse |
| `kappa --mutate=qext_sign` | K2 | q_ext on its growing branch | kappa_eff - kappa_ext <= 0 at 16 of 31 gamma (0 of 31 unmutated); fails | dev_10_kappa_a1.30_l2_mut_qext_sign |
| `report --mutate=stale` | STAR, VW, SW, KW, minibs | every stored reference x 1.01 | each control fails (effect computed in the dev run of `report`, amended below) | |

The development scans in `dev/` and `data/*_dev*` are on gamma <= 3 and are not part of the records.

## Runs of record (`run_records.sh`; logs `logs/rec_NN_*.{log,err,rc}`; data `data/`)

Two lanes (xargs -P 2), nice 10, every job under `gtimeout 7200` (a single run not finished in 2 h is stopped and reported). Scans are resumable (partial files).

| group | jobs | est. cpu |
|---|---|---|
| scans | 3 stars x l = 2, 3, 100 points, gamma <= 300 | 2.5 h |
| convergence | 3 stars x l = 2, 3, 6 evaluations x 8 gamma | 1 h |
| kappa tables | 3 stars x l = 2, 3 and weak l = 2 | 0.5 h |
| controls | weak scans l = 2, 3 on stored grids; verify weak; mini_bs.py | 0.4 h |
| other | starrows, verify x 3, dcmp x 3, planted (+ mutated), verify and kappa and scan mutations | 0.5 h |

## Results in one paragraph

Code: `wip/i6-compact-polar` of nmoinvaz/negative-mass, driver `phase2/nonradial/compact_polar.py` and note `compact_polar.md` at dacad99 (the records ran on
d607b38 plus the `report` command; `qpole` and two report columns were added after, A1 and A2 below). All 37 record jobs (`logs/rec_*`) exited 0 and `report` prints "all criteria pass"
(`logs/report_07_final.log`; the output file is `phase2/nonradial/compact_polar_output.txt`). At alpha_0 = 1.10, 1.20, 1.30 (max |2m/r| 0.11, 0.24, 0.38) the polar scans at l = 2, 3 have
**no sign change of D** (100 points, gamma in [1e-3, 300], 29 to 975 times the point-mass rate), D < 0 at every point, in five convergence variants. `verify_polar.check` passes at the script's
own radii on all three T10 stars (3.0e-7 to 3.3e-7 against 7e-7) and fails at the wall (6e-6 to 1.2e-4; 4.3e-3 on #10's T8 star), limited by the check's fixed FD step. The weak-field control
reproduces the stored scans (9.4e-9), the stored kappa_eff table (8.7e-9) and mini_bs.py. kappa_eff - kappa_c is positive at all 31 gamma except alpha_0 = 1.30, l = 2 (negative for gamma <= 4.4e-3, through a
pole of q_int at 6.43e-3); kappa_eff - kappa_ext > 0 everywhere. The main phase took 2 h 15 min of wall time (18:58Z to 21:13Z) on two lanes at load 5 to 24.

## Files

| path | what |
|---|---|
| `README.md` | this file: pilot findings, stars, criteria, planted cases, mutations, amendments |
| `run_records.py` | the launcher of the runs of record (`main`, then `post`) |
| `logs/rec_NN_*.{log,err,rc,start,end}` | every run of record; `rec_joblist_*.txt` the job lists; `report_*.log` the reports (`report_02_stale`, `report_04_stale`, `report_06_stale` are the `--mutate=stale` control: 8 of 8 control lines fail); `qpole_01.log` |
| `logs/run_01..03*` | the pilot: star build, the crate and the verify pilot (the crate step crashed, `run_02_pilot.err`), scipy timing |
| `data/` | scan CSVs and JSON (`scan_a1.xx_lN`, `scan_weak_lN_ctrl`, the two `_mut_` JSON), kappa tables, convergence JSONL, verify, dcmp, planted, minibs, qpole, starrows |
| `stars/` | `follow.jsonl` (the family from 1.10 to 1.30), `snap/` the five BVP snapshots |
| `dev/` | development runs before the criteria were declared (`dev_NN_*.log`; `data_dev/` their data); `dev_09_*_SUPERSEDED` is the first kappa mutation (`qint_sign`), replaced by `qext_sign` (weaker: 1 of 31) |
| `pilot/` | the pilot's scratch scripts and their reruns with logs (`rerun_diagnostics.sh`); `compact_polar_v1.py` is the pilot's driver. `shotclass.py` was edited to the narrow grid before its rerun; the first coarse scan (all class "+", steps of 1e-3) is not logged |

## Amendments (dated 2026-11-28, after the records)

- **A1.** `qpole` (post hoc, not a declared criterion) was run after the kappa tables showed the sign change of q_int - q_ext at alpha_0 = 1.30, l = 2. Result: a pole of q_int at gamma = 6.430e-3,
  D = -4.17e-2 there. No criterion was added or changed.
- **A2.** `report` gained the columns "kappa_eff - kappa_c at 1e-4 and at 150" and a reworded K2 line ("changes sign N times ... through a pole of q_int or a zero") after the records. No data changed; the output file was regenerated.
- **A3.** Effects of the controls' mutation `report --mutate=stale` (declared "computed in the dev run of report"): all 8 control lines fail (3 STAR, VW, 3 SW, KW).
- **A4.** The scan mutations `jump` and `gmax` were run on the record scan of alpha_0 = 1.30, l = 2 (`run_records.py post`): 7.03 and 0.50 (dev 6.97 and 0.50).
