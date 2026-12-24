# I233-dh610: the end of the phantom family, the stall at alpha_c = 3.9935 and its end rows

Machine: dh610-fedora (Fedora, 20 cores, 62 GB), shared with choptuik-large-d and other projects; runner
negative-mass-dh610-i233-me2 (Claude Code, account claude-me2). Issue: https://github.com/nmoinvaz/negative-mass/issues/233
Code: worktree `~/Source/negative-mass-i233`, branch `wip/i233-phantom-end`, crate `phase2/radial/taylor_radial/`, design in
`phase2/radial/taylor_radial.md` section 11. Pushes: `git push origin HEAD:refs/heads/wip/i233-phantom-end`.
Written before the first run of record (`run_*`). Development runs are `dev_*`; amendments are numbered and dated at the end.
This is the crate's first run on Linux (#194 ran on a Mac, raw `I194-mac`).

## What is held here

- `ckpt/`: star checkpoints written by the crate (`ckpt_<alpha_c>.txt` at each target row, `last.ckpt` at the last accepted step).
  Floats are the hex of their bits, so a checkpoint restarts a star bit for bit.
- `run_NN_<stage>.jsonl|log|err|rc|pid|load`: the stdout (JSON lines), the driver log, the crate's stderr, the exit code, the
  PID and the load at launch of each run of record, named by the stage.
- `dev_NN_*`: development runs, never quoted as results.
- `controls/`: the control checks and their mutations (`--mutate=NAME`), one file per run.
- `graphs/`: scripts and SVGs of the series worth seeing.
- `commit.txt`: the commit of the code that ran.

## Criteria

The design, the predictions, the gates and the controls are section 11 of `taylor_radial.md`, committed before the runs of
record. #194's criteria and amendments (`I194-mac/README.md`) stand where this README does not change them. Nothing is
loosened after data; a control that fails on real data stops the work until the cause is known.

## Amendments

- A1 (2026-12-23, before any run of record). Section 11.2 said "4 x 31 coefficients"; a step holds 4 series of KMAX + 1 = 67
  double-doubles. Wording only; no criterion changes.
- A2 (2026-12-23, before K3's run of record). K3's independent integral was designed as mpmath at 50 digits from 40 r_t. At
  r_0 = 700 alone `mpmath.odefun` took 245 s on this machine under load, so 16000 is out of reach. K3 uses classical RK4 in
  double precision from 40 r_t, step 0.02, with a rerun at step 0.01 that must agree to 1e-9 relative (K3 fails otherwise). It
  shares no code with the crate. The pass criterion (crate against integral, relative 1e-4 at r_t = 400 and 900) is unchanged.
- A3 (2026-12-23, before any run of record). Section 11.8 named the layout control `cut_k`. The code names it `layout_off`: it
  forces rule 0 (r_cut extrapolated with k, kappa(r_cut) = k). Same check, same target.
- A4 (2026-12-23). `gate=star` implements 11.5. The grid of 11.7's dense rerun and `grid_lo=1` (positive log block from
  min(1e-7, 1e-3 thr) when 0.2 thr < 1e-7) are in the crate as written in 11.7.
- A5 (2026-12-23, during the base run). On this host the crate's default build ran one re-solve (from `ckpt_3.8.txt` to alpha_c
  3.8033, tail 40) in 325 s and the build with `RUSTFLAGS="-C target-cpu=native"` in 107 s (-67.1%), with the same 40 residual
  norms, omega, N, M in the printed digits (`res_default.jsonl`, `res_native.jsonl`, timing fields aside). Run 01 (default build)
  was stopped at alpha_c 3.803313 (229 solves, 58 refused, 13869 s of stepping) and continued by run 03 from the checkpoint of
  that step with the native build (`run_03_base_cont.sh`); the step size restarts at its default. Binaries: `taylor_radial.7f918bc`
  (default) and `taylor_radial.7f918bc.native`, both built from commit 7f918bc.
- A6 (2026-12-23, after E0 and before E3). E0 at the stall (run 03, alpha_c 3.99371291302, not 3.9935489: the first Linux
  difference, reported) gave ln P(r_t) = -694.90 under the base rule and 32 steps with P < 1e-292. E3 as written (tails to 160/k)
  reaches ln P(r_t) = -555 (arm a) and -421 (arm b) and could not test its prediction (the jump near -690). The tails are
  extended to 280/k (arm a) and 340/k (arm b), 11.3 of `taylor_radial.md` states the range; the prediction and its refutation
  condition are unchanged.
- A7 (2026-12-23, before the pilot). On this machine the base run stalls at alpha_c 3.99371291302, not 3.9935489, so the
  pilot of 11.9 starts from that star (`ckpt/stall.ckpt`) and steps to 3.9938 (h = 1e-4, `layout=1`) in place of 3.99365; it is
  the first step past the stall, as the design means. E2 and E3 start from the same star and from `ckpt/ckpt_3.9.txt`.
- A8 (2026-12-23, after E1 and E3, before the next runs). E1 (`run_04`) failed its prediction: `layout=1` from the stall star
  gives a floor of 0.19 at every h down to 2e-7 (first residual 0.33, which is the local decay 0.43 of the profile at r = 385
  against the base right condition k = 0.103). E3 (`run_05`) shows the same floor for `layout=1` at 3.9 with tails 40, 60 and 80
  (r_t inside the stored profile) and convergence to 1e-28 for tails 100 to 240; the base rule converges for tails 40 to 120
  and gives a non-finite pivot at 140 (ln P(r_t) near -753); `layout=1` fails at 260 (-718). So `layout=1` with the base right
  condition fails for a reason other than range, and both rules fail beyond ln P(r_t) = -700. Added, one change each, each
  solve at the stall star or at 3.9 (`run_06_x.sh`): X1 `layout=1 tailbc=1` at 3.9 (control for the combination in the benign
  regime), X2 the same at the stall star at its own alpha_c, X3 `layout=1` tail 100 at the stall star, then the pilot E1b
  (`layout=1 tailbc=1`, h = 1e-4 to 3.9938, 10 min) and E2 as designed (`tailbc=1`, base layout, same step).
- A9 (2026-12-23, after X1 to X3, E1b and E2). The remedy is `layout=1` with `tailbc=1`: X1 (3.9, tail 40) and X2 (the stall
  star) converge to 5e-28 and 7e-28 from first residuals of 3e-6, X1 equals the base layout's star at 3.9 to 30 digits in omega
  and M, and E1b (h = 1e-4 from the stall star to 3.9938) is accepted at the first solve (fnorm 1.2e-27, 16 s). E2 (`tailbc=1` on
  the base layout) and X3 (`layout=1` alone, tail 100) stay stalled, so neither piece lifts the stall alone. `run_07_queue.sh`
  runs: C1 the `layout_off` mutation on the E1b pilot (the stall must return), C2 the `gate_skew` mutation at 3.5 (G2 must
  refuse), R1 the rows to 4.017906 with the waypoints 3.995, 4.01 (no scans), S1 the gated scans at 3.5 and 3.9 from
  `ckpt/ckpt_3.4.txt`, S2 the gated scans at 4.0 and 4.015 from R1's star at 3.995, all with `layout=1 tailbc=1 gate=star
  grid_lo=1`. The waypoints are extra rows of the path, not rows of the task.
- A10 (2026-12-23, after C1, C2 and R1 of `run_07_queue.sh`). C1: with `layout_off` the E1b pilot refuses 10 of 10 solves and stops at
  3.99371291302027, the stall of run 03, so the layout rule is the piece that lifts it. C2: `gate_skew` at 3.5 makes G2 refuse
  (relative omega 1.0e-18 against 1e-22; unmutated 7e-33). R1 reaches 4.017906 (26 solves, 10 refused, 615 s). Rows 4.0 and 4.015 are
  inside the bound of 11.6. Row 4.017906 is outside it: omega +5.6, N +12.0, M +12.2 half-units. The three tokens fit one alpha_c
  (quadratic through rows 4.01, 4.015, 4.017906: 4.0179062559, 4.0179062592, 4.0179062621), and `phantom_quasi.py` records #10's last
  star as 4.01790625, which the table prints as 4.017906. Hypothesis H-L: the token is the star at alpha_c = 4.01790625. K4L
  (the 4.017906 star re-solved at 4.01790625, compared by the same bound) is refuted if omega, N or M falls outside the bound. K4
  stays a FAIL for the row at 4.017906 whatever K4L gives. The gate at 3.5 passes G1 and G2 and fails G3 (D on the base grid from the
  two layouts, signs equal, relative difference 4.6e-3 against 1e-12; the same value in the mutated and unmutated run). The criteria
  stay; the gate now prints the D values of both stars when G3 fails (`gate_d`), to find where they differ.

- A11 (2026-12-23, after the `gate_d` dumps (`run_08_*`) and the matching-radius probe `rmscan` (`run_09_*`), before any scan). G3 as
  declared fails at 3.5, 3.9, 4.0, 4.015 (max_rel 4.6e-3, 2.6e-3, 1.2e-4, 1.9e-3; signs equal at all 57 points); G1 and G2 pass. At
  3.5 the two D tables differ by a nearly constant relative 4.5e-3 to 4.6e-3 at every grid point. The matching radius r_m (the first
  table step boundary where P < 1e-6 P_c) differs by layout: 176.2299692 and 176.2400070 at 4.0, 177.1085187 and 176.9583324 at
  4.015. Evaluating star 1 at star 2's r_m and star 2 at star 1's r_m (r_far follows) gives equal D at all 57 points to the f64
  value (largest relative difference 0, NaN-propagating) at both rows. So the layout moves D only through r_m: at one grid point
  d ln D / d r_m = -1.238e-2 (4.015) and -1.243e-2 (4.0), that is -2.19/r_m at both rows (numerical evidence; Abel's factor of the
  4-plane system would give such a positive factor, not checked). A positive factor leaves signs and roots unchanged, and 11.5 says
  the verdict uses only signs; G3 compared a quantity defined only up to that factor. Change, fixed before the next run: G3 compares
  D of both stars at one matching radius (star 1's, star 2's table with `r_m` set to it), same criteria (equal signs, relative
  difference <= 1e-12). The declared form's numbers stay in the output as `own_rm`. Control: mutation `gate_dskew` multiplies star
  2's D by 1 + 1e-6 and must make G3 refuse. This changes what G3 compares, not its tolerance; the coordinator accepts or rejects it,
  and the declared form's four failures stay in the report. Scans run only on stars that pass.
- A12 (2026-12-23, the coordinator's ruling on A11, accepted with a condition; before queue 11). G3 under A11 is both parts: (a) as
  declared, the signs of D at each star's own r_m are equal at every grid point (they were at all four rows in the declared form), and
  (b) the relative difference of D at one common r_m (star 1's) is <= 1e-12. Every scan of record states the r_m it used (the `r_m`
  field of its `mroots` lines). At each row the scans (base and dense) also run on the second layout's star (tail 60, dmax 6) at its
  own r_m (`alt=1`, lines marked `"layout":"second"`), and the verdict must be the same. The declared form's failures at the four rows
  stay in the report, labeled "declared form, ill-posed (A11)". Queue 10 (binary c5a10a4) enforced (b) and recorded (a); its
  4.0 and 4.015 scans were from that binary; queue 11 reruns every row with the final binary (a and b enforced), C4 `gate_dsign`
  (negates star 2's D at the first grid point at its own r_m, so (a) must refuse while (b) is unaffected), and the second-layout scans.
  K4 stays FAIL for 4.017906 as labeled, and K4L is reported beside it (A10).
- A13 (2026-12-23, after queue 11). Queue 11 (binary `taylor_radial.b863c48.native`) ran C4, the four scans with the second-layout
  scans, and K4 and K4L through the driver. K4L's first run (`run_11_k4_first_no_layout.log`) failed with a singular pivot because
  the driver called `resolve` without `layout=1 tailbc=1`, the layout the 4.017906 checkpoint was solved in. The driver was fixed in
  eb89256 (the two options only) and K4L rerun alone (`run_12_k4l.log`, `K4L.jsonl` holds both attempts). No tolerance, token or
  criterion changed. The binary file `taylor_radial.c5a10a4.native` that queue 10 used was overwritten by a build of b863c48 after a
  refused commit and moved to Trash; queue 10's outputs stand (its scans have `rm` null because that source did not print r_m) and
  queue 11 repeats every row with b863c48.
