# I555-rpi5: count of the trapped modes below 1 - omega of the compact star with the gravitational wave closed by a wall, their energy signs, compared with the growing zeros (declarations, runs, logs)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d; at most 2 processes of mine, nice 10, one BLAS thread each).
Issue: https://github.com/nmoinvaz/negative-mass/issues/555 (tests H of #553 by a count; follows #554).
Code: branch `wip/i555-count`, files `phase2/nonradial/count555_*.py` (wall, core, planted, run, check). Everything is **numerical evidence**.

This section was written before any run of record. Runs before it are development, not of record, and are not quoted as results: the wall
pass against `Star.scatter`, one scan of the l = 3 star at alpha_0 = 1.30 at step 2e-4 (to choose the rule below), the first planted run (it
failed, see Amendment 0). Nothing below is changed after a run of record.

## What is counted

If H of #553 holds, every negative-energy trapped mode below 1 - omega is made unstable by the open wave channel, so the number of growing
polar zeros below threshold equals the number of negative-energy trapped modes of the problem with the wave channel closed. The closed problem
has real eigenfrequencies only, so no complex-plane search is needed.

Time dependence e^{i sigma t}, sigma real, 0 < sigma < 1 - omega, so both scalar components decay and only the polar wave of the given l is open.
The 7-dimensional system, the regular interior solutions, the two decaying scalar columns and the two Zerilli wave columns are those of
`realaxis554_star.Star` (imported unchanged). The wave channel is closed by a reflecting wall at r = R_w: Dirichlet Z = 0 ("D") or Neumann
Z' = 0 ("N") for the Zerilli function. The wall column is the combination (a, b) of the two wave columns with a Zc + b Zs = 0 (D) or
a Zc' + b Zs' = 0 (N) at R_w, taken from the inward integration that already serves the open S (`count555_wall.zerilli_chain`, same recipe as
`Star.zerilli_out`, the wall radii are panel edges). The closed problem has an eigenfrequency where the 7 x 6 matrix [Y_int (3), scalars (2), wall (1)]
loses rank. Its smallest singular value **mu_w(sigma)** is the mismatch. No determinant and no complex root finder is formed.
`fw` (squared weight of the wall column in the null vector) is recorded as a diagnostic and has no bar.

Walls: (400, D), (530, N), (700, D), (950, N), (1300, D). All lie below 1500, the smallest Zerilli series radius, so one inward pass serves every wall
(0.075 s per sigma for the open S and all five mu).

### Trapped versus cavity

A cavity mode of the wave channel lies at about n pi / r*_w and moves by about pi / r*_w when the wall moves. A trapped mode stays within about
|eta| |cot(sigma r*_w)| of its open pole position, where eta is its open width, except where it collides with a cavity mode of opposite Krein sign
(then the closed pair leaves the real axis, mu_w has no zero near it at that wall). A mode of the open problem is therefore **trapped** when it is a
closed eigenfrequency at no fewer than 4 of the 5 walls at one frequency.

### The rule (fixed now; `count555_core.RULE`)

1. Per wall, every strict grid minimum of mu_w on the grid sigma = 0.004, 0.0041, ... (step 1e-4, last point below 1 - omega - 0.005) is placed by the vertex of
   a parabola through mu^2 at three grid points. It is a candidate when its vertex value is at most `vmax` = 1e-2.
2. A **cluster** is a frequency with a candidate within `tol` = 1e-4 at no fewer than `need` = 4 walls.
3. Each cluster member is polished by up to 7 repeated three-point parabolic vertices of mu^2 with steps 1e-4, 1e-5, ... (`polish`; a real
   one-dimensional minimizer of a smooth real function, not a determinant and not a complex root finder: **reading of the coordinator's ban, reported
   to the coordinator**). It is kept when mu at the polished point is at most `polish_mu` = 1e-6.
4. The cluster is a trapped mode when at least 4 polished members lie within 1e-4 of their median. Its frequency is that median, `sigma_T`;
   the spread of the members is reported.
5. Control: the same clustering on the candidates with each wall's frequencies displaced by one of three fixed non-commensurate offsets
   (up to 2.9e-3, per wall) must give no cluster (the 4-of-5 coincidence is not chance).
Scan limits: modes below sigma = 0.004 or within 0.005 of threshold are not seen. Two modes closer than 1e-4 merge into one cluster.

### Energy sign

For each trapped mode the open S (`Star.scatter`) gives the delay sign by `realaxis554_est.delay_sign` (#554's E2) at sigma_T for a ladder of
15 trial widths eta_trial = 1e-10, 10^-9.5, ..., 1e-3. The sign is the common sign of the valid entries when at least 2 are valid and all agree,
else 0 (undecided). Negative delay = negative energy = growing under H. A mode with sign 0 is reported as undecided and counted in neither
sum. The ladder is not a pole fit; the width is unknown at that stage.

### Comparison with the known zeros

Known growing zeros (Re s > 0, s = i p, so p = sigma0 + i eta with eta = -Re s), from the issue and the handovers. The full digits of Im s for
the four l = 3 zeros at 1.30 are those stored in `I554-rpi5/scripts/jobs_main.txt` (the issue gives six):

| alpha_0 | l | zero | Re s | Im s | source |
|---|---|---|---|---|---|
| 1.30 | 2 | s1 | 9.926839e-5 | 0.01906807 | #366, #501, #502 |
| 1.30 | 2 | s2 | 6.8925e-7 | 0.2154688 | #366 (its sign rests on continuation) |
| 1.30 | 3 | c01 | 4.180438895e-5 | 0.03969344326172 | #544 |
| 1.30 | 3 | c02 (upper) | 1.360890525e-6 | 0.2587111369168 | #544 |
| 1.30 | 3 | c03 | 3.0539e-8 | 0.3877696002731 | #549, #550 |
| 1.30 | 3 | c04 | 2.4245e-9 | 0.5126371315003 | #550 |
| 1.10 | 2 | s1 | 1.441502e-4 | 0.05283095 | #501 |
| 1.10 | 3 | upper zero | 2.712884e-7 | 0.4323718535 | #552 |

No zero is known at l = 4, 5 (predictions), nor at 1.10 for l = 3 below the upper zero (c03 is followed only down to 1.15, #518).
**C** (per alpha_0 and l = 2, 3): the number of trapped modes with sign -1 equals the number of known zeros, or the difference is listed.
**P**: each known zero is matched one-to-one (nearest first) to a sign -1 trapped mode with |sigma_T - Im s| <= 20 Re s + 2e-8.
The bar is the leading-order error of one pole: the closed frequency differs from the open pole position by terms of order eta (the planted check
shows 0.5 to 1.1 eta in development), and 20 eta is the stated margin. It is a bar on a mean displacement, not a confidence interval. A sign -1 trapped mode with no
known zero is a **candidate missed zero**: reported with its frequency, not searched for. A known zero without a trapped mode within the bar is
reported as such. Positive-energy trapped modes (sign +1) are listed separately; no zero is expected for them.
Predictions for l = 4, 5: the count and the frequencies of the sign -1 modes, posted on the issue before the closing comment.

## Independence record

Shared with #6, #501 and #554 (unchanged imports): the stored background snapshots through `indep_polar501_bg.py` (SnapBG, `tail_coef`), the
perturbation matrix T and constraint vector c from `indep_polar501_coef.py`, the Zerilli series and the Gauss collocation propagators of
`realaxis554_star.py`, the sign estimator of `realaxis554_est.py`. A coefficient error in T would be common to all of them and is not tested here.
Not imported: `polar_solver.py`, either determinant, `indep_polar501.py`, any root finder of #6 or #501.
New here: the wall column, the 7 x 6 closed matrix and its smallest singular value, the cluster rule, the planted two-channel operator.
The wall check (`wall` below) is independent of the wall-column propagation and the 7 x 6 SVD: it uses the open null direction from
`Star.scatter` and a separate `Star.zerilli_out` integration. It shares the interior and scalar columns with the code under test.
#554's unresolved items carry over: the `kappa` mutation was missed at r_far = 110, `moncrief` was missed at its width bar, PL `window` was missed,
and the star was validated only at l = 3. `lval` and `pole` below test l = 2, 4, 5; the `kappa` miss is not retested.

## Snapshots

| alpha_0 | file (read-only, `I6-mac/stars/snap/`) | sha256 |
|---|---|---|
| 1.30 | `star_a1.3000.npz` | 1d83afda0923fbc5efe9114abde8ffa848fb426073a4de8836a1677229dbba7d |
| 1.10 | `star_a1.1000.npz` | f0fe53fca4aa494cff427037c7574ecb69d76447f23c23218635f6b62262ac9a |

The 1.10 snapshot of #552 differs byte-wise (omega differs by 2e-10); #501's 1.10 value is quoted against this one.

## Checks, bars and mutations (fixed now; `--mutate=NAME`; each must fail its check)

**Planted (first, `count555_planted.py`).** N = 6 point oscillators on a massless string with a Dirichlet end, energy signs -1 +1 -1 +1 -1 -1
(four negative), exact pole eta_j = eps_j lam_j^2 sin^2(Omega_j d_j) / (2 m Omega_j^2) to leading order, Omega = 0.04, 0.13, ~0.26, 0.39, ~0.47, 0.52,
|eta| = 3e-5, 2e-6, 1e-7, 5e-7, 1e-8, 1e-9. The five walls are the tortoise coordinates r - 13 ln(r + 13) of the star's walls (no two commensurate).
Oscillators 3 and 5 are tuned onto a cavity mode of a wall (D at wall 3, N at wall 4; the sign -1 one is a Krein collision: no real closed
eigenfrequency at that wall). The same cluster rule, polish and sign ladder as for the star run on the planted mu.
Bars: PL-A the N = 1 model equals `realaxis554_pl.PL2.S` to 1e-12 (eps = +-1, two positions); PL-B |S| = 1 to 1e-12; PL-C count = 6, every Omega_j
matched within 20 |eta_j| + 2e-8, sign = eps_j for all six (four sign -1), no undecided; PL-D shifted-wall control gives 0 clusters; PL-E the two tuned
oscillators have exactly 4 members (the 4-of-5 rule is exercised).
Mutations: `drop` (one oscillator removed: count 5), `epsflip` (one energy sign reversed), `onewall` (one wall and need 1), `tol50` (tolerance x 50),
`need2` (two walls suffice), `tau` (ladder sign reversed), `conj` (S conjugated: PL-A), `scale` (S x (1 + 1e-6): PL-A, PL-B).

**Star code** (`count555_check.py`):

| check | what | bar | mutation |
|---|---|---|---|
| s0 | S of `wall_pass` equals `Star.scatter` at sigma = 0.24, 0.48, 0.72 (1 - omega), each l and alpha | 1e-9 | `s0` (S conjugated) |
| zr | `zerilli_chain` at the five wall radii equals `Star.zerilli_out`, relative | 1e-12 | `zr` (sigma x (1 + 1e-9)) |
| wall | at every polished closed frequency of a run, \|sin\| of the angle between the open null direction (cos phi, sin phi), S = e^{2 i phi}, and the wall vector from an independent `Star.zerilli_out` | <= 1e-6; and >= 1e-3 at sigma + 3e-4 | `wallswap` (D <-> N) |
| var | polished trapped frequencies under rm28, rfar150, gauss10, mesh_half move by | 3e-8 | `coarse` (hint 4.0, hext 8.0) |
| lval | #554's reality, vacuum, Wronskian at l = 2, 4, 5, both alphas | 1e-12, 1e-9, 1e-9 | `moncrief`, `ell`, `noreal`, `outgoing`, `bgshift` (as #554) |
| pole | l = 2: `est.analyze` on the star S near the known s1 gives \|eta - (-Re s)\| / Re s and delay sign -1 | 1 %, sign -1 | `swap`, `kappa`, `ell`, `qsign`, `omega` |
| ladder | sign ladder of a planted pole whose far points leave the domain: signs -1 and +1 for eta = -1e-5 and +1e-5, exactly 2 of 15 entries invalid, none raising | as stated | `ladderstrict` (no handling) |

**Star runs of record:** the two stars times l = 2, 3, 4, 5 (8 runs), `count555_run.py`. Their bars are C and P above, the shifted-wall control
(0 clusters) and `n_undecided` reported. Mutations on l = 3 at 1.30: `kappa`, `swap` (Star mutations, rescan), `onewall`, `tol50`, `need2`, `tau`
(re-analysis of the stored scan). Fire = the count, a sign or a frequency of record changes beyond P, or the shifted-wall control fires.
A mutation that does not fire is reported.
Not a bar: the number of grid minima, the weights `fw`.

## Plan and cost

1. Planted with its eight mutations (seconds). 2. s0, zr, lval, pole and their mutations (minutes). 3. Eight scans (about 10 min each, 5582 points,
0.075 s each), at most two at a time with the 15-minute load below 4. 4. wall and var on the runs; star mutations on l = 3 at 1.30. 5. Compare, post.
Cap 10 h compute; expected under 3 h.

## Amendments

0. **First planted run failed (development, before this README).** With walls at multiples of 50 the planted model had common cavity frequencies at
   sigma = n pi / 100 and the oscillator features were not recovered. The planted walls were changed to tortoise coordinates of the star's walls and the
   planted closed matrix was rebuilt as an (N + 1) x (N + 1) system whose singular value vanishes at closed eigenfrequencies. The rule of the star
   (vmax, tol, need, polish_mu) was not changed after seeing the planted result.
1. **Fire rule of the star-run mutations (declared before them).** `count555_compare.py` calls a mutation of the l = 3, alpha_0 = 1.30 run fired
   when: it errors, or its trapped count differs, or its number of sign -1 modes differs, or a baseline mode has no counterpart within 1e-4 (the
   cluster tolerance), or its shifted-wall control is nonzero. P and C are evaluated by the same script on the baseline runs. The script
   `count555_compare.py RUNDIR` produces every quoted number of the closing comment (`count555_output.txt`).
2. **Queue.** `scripts/run_jobs.sh JOBFILE [gate]`: jobs `jobs_scan.txt` (8 scans, l = 5 first: the pilot of the longest system, 7200 s timeout per job),
   `jobs_check.txt`, `jobs_mut.txt`. The second worker passes `gate` (15-minute load below 4 before each job). Exit codes in `runs/NAME.rc`.
3. **`coarse` redefined; development outcomes (before the runs of record).** The `var` mutation as first written (hint 1.0, hext 2.0) moved the l = 3
   trapped frequencies by at most 1.7e-8, below the 3e-8 bar (MISSED in development); (2.0, 4.0) gave the same 1.7e-8; (4.0, 8.0) moves one mode by
   1.1e-6 and is the declared mutation. The bar was not changed. The development scan of l = 3 at 1.30 (step 1e-4, `count 4, negative 4, undecided 0`,
   control 0) put the four sigma_T within 3.4e-6, 1.9e-7, 3.6e-9 and 4e-10 of the stored Im s of c01 to c04 (bars 8.4e-4, 2.7e-5, 6.3e-7, 6.8e-8), and
   the `wall` check at 1.0e-7 (bar 1e-6) with `wallswap` firing. These are development numbers; the runs of record rerun them.
4. **First launch of the scans failed (exit 127, 05:40).** `run_jobs.sh` did not export `PY`, `R`, `SNAP13`, `SNAP11` to the job's shell, so all eight
   jobs ended at once without computing. Logs are kept in `logs/failed_start_exit127/`; the runner was fixed (one `export` line) and the queue restarted.
5. **Vertex values beside the bar (coordinator, 2026-12-05, before the scans of record were read).** The bar of step 3 of the rule is on mu at the polished
   vertex, `polish_mu` = 1e-6, i.e. mu^2 <= 1e-12. `count555_compare.py` prints, for every polished cluster member of every run, mu^2 beside that bar and
   whether the member passed, and lists the near misses (1e-6 < mu <= 1e-3: dropped by the bar, never counted). The `modes` of the run json already hold
   the member mu. The coordinator confirmed that the real three-point parabola minimizer of mu^2 is inside the rules (the ban is #6's and #501's
   determinants and complex root finders).
6. **Sign ladder at modes near threshold (found at the scans of record, 2026-12-05).** Two of the eight analyses (1.30 l = 4, 1.10 l = 2) stopped with
   `LinAlgError('SVD did not converge')` in the sign ladder (exit 2, logs and json kept in `logs/failed_sign_ladder/`): the far points of the E2
   delay estimate are sigma_T +- 30 eta, and for the larger ladder entries they pass 1 - omega, where the star's scattering matrix is undefined. The
   scans themselves had finished and are stored. The rule is unchanged (a ladder entry is invalid when it cannot be evaluated; the sign needs at least
   two valid entries that agree). The only code change is that `sign_ladder` marks an entry invalid when its evaluation raises `LinAlgError`, with
   the error recorded in the row, instead of aborting the analysis. It cannot change a run that did not raise, so the six runs that completed stand as
   they are. New check `ladder` (a planted pole, eta = -1e-5 and +1e-5, whose far points raise beyond sigma_0 + 4e-3: signs -1 and +1, exactly the 2
   entries with 30 eta > 4e-3 invalid, none raising), with `--mutate=ladderstrict` (no handling). The two analyses were rerun on the stored scans.
   The planted operator was rerun with the changed `count555_core.py`.
7. **Results of record at l = 2, and the supplementary checks declared after them (2026-12-05, written before the planted-large run and the full-rule control run).**
   Reading the eight runs of record: at l = 2 the rule of record returns, at 1.30, s2 and two negative-energy modes with no known zero (0.3397, 0.4619)
   but not s1 (eta = 9.9e-5), and at 1.10 two modes with no known zero but not s1 (eta = 1.44e-4). C and P fail as declared at l = 2, for both stars.
   The shifted-wall control is [0, 0, 1] at 1.30 l = 2 (declared bar 0, so it fails there). These stand as the results of record; no rule is changed.
   Diagnosis (`count555_diag.py --run=... --zero=...`, output `diag/miss_*.json`, run after seeing the miss; no bar): at s1 the closed frequencies of
   the walls lie at sigma_0 + (about +-1) eta, which exceeds `tol` = 1e-4 once eta is near 1e-4, and at 1.30 two of five walls have no real closed
   frequency near s1 (shallow minima, mu^2 above the bar: a Krein collision), leaving three deep members, below `need` = 4. Two supplementary checks:
   - **planted-large** (`count555_planted.py --set=large`): nine oscillators, three with eta in {1e-5, 2e-5, 3e-5} and six with eta in {1e-4, 1.4e-4, 2e-4}
     (two each), on the same walls, the rule of record unchanged. Declared expectation (the diagnosis above): all three small-eta oscillators are found
     with the right sign and frequency (P bar as in the planted operator), and at least one of the six large-eta oscillators is missed. It exits 1 when
     the expectation fails (all six found, or a small-eta one missed): the diagnosis would then be wrong. No mutation: it is a limit demonstration, and
     the rule's own mutations are the planted operator's.
   - **full-rule control** (`count555_diag.py --control`): the shifted-wall control passed through the whole rule (cluster, polish, mu bar, agreement
     within `tol`), for the three shifts and the eight runs. Declared bar 0 kept clusters. A raw cluster that the polish stage removes is not a mode.
   Not done here, recommended: a rule that tolerates eta >= 1e-4 (a tolerance that scales with eta, or a fit of the wall frequencies to
   sigma_0 + eta cot(sigma r*_w + delta)), validated on planted-large first.
8. **Wall-check failures and supplementary results (2026-12-05, written after the check queue had reached the `wall` runs and the diagnostics below).**
   Planted-large (`diag/planted_large.log`, exit 0 = expectation met): the three small-eta oscillators (1e-5, 2e-5, 3e-5) are found with the right sign
   and frequency; of the six with eta 1e-4 to 2e-4 one is found (eta 1.4e-4, dsigma 9.5e-5, just inside `tol`) and five are missed. The shifted-wall
   control of that run is [1, 0, 0] (one raw cluster at the first shift; the declared expectation of that run does not include the control, it is
   reported). Full-rule control (`diag/control_fullrule.log`): 0 kept clusters for 8 runs x 3 shifts; the raw control of 1.30 l = 2 ([0, 0, 1])
   is one raw cluster removed by the polish stage. The declared bar of the runs of record (0 raw clusters) fails there and stands as a failure.
   **`wall` check FAILS at two of eight runs (bar 1e-6, not changed):**

   | run | max \|sin\| | member | what |
   |---|---|---|---|
   | 1.30 l = 2 | 6.5e-6 | mode 0.46189045, walls 0, 1, 2, 4 (3: 9.9e-7) | the mode is narrower than the polish resolution (see below) |
   | 1.30 l = 5 | 6.0e-4 | mode 0.0861876, wall 2 (sigma 0.0862487) | member not a converged closed zero: mu 7.3e-7, bar 1e-6 |

   `diag/sens_a1.30_l2_0.4619.log`: at sigma +- 1e-12 from the polished point the l = 2 check value rises from 6.5e-6 to 4.3e-2 at wall 0 and to 0.15 to 0.75
   at the others, and to 0.4 to 1 at +-1e-10. The angle of the open null direction turns at most at the rate 1/eta, so eta <= about 2e-11 for this mode
   (an upper bound from the slope, not an estimate of record), and a |sin| of 1e-6 needs sigma to about 1e-17, below what the polish (last step 1e-10)
   or the double-precision frequency grid can deliver. Four of the five members of that mode fail and the other ten members of that run pass (wall 3 of the mode: 9.9e-7;
   the checks of the other runs are in `runs/chk_wall_*.json`), so the failure is the bar's resolution at an extremely narrow mode, not a wrong wall vector. `diag/repol_a1.30_l5_w2.log`: the l = 5 member,
   polished again from its stored frequency with steps from 1e-8, stays at mu 7.0e-7 (best 4.2e-7 at -1e-7, |sin| 5.8e-4); mu(sigma) there has structure
   at the 1e-7 scale (non-monotone through 1e-8, 1e-7), so the minimum is shallow: a near collision of the trapped mode with a cavity mode at that wall,
   not a clean closed zero. The member passes the declared mu bar (7.3e-7 <= 1e-6) and the mode (0.0862, four members, three with mu <= 1e-9) is
   counted by the rule as declared; the prediction table marks it as resting on three converged members.
9. **Check and mutation queues finished (2026-12-05, 07:05).** `jobs_check.txt` 43 of 43 and `jobs_mut.txt` 6 of 6 ran (exit codes in `runs/*.rc`;
   `count555_output.txt` lists them). One declared mutation was left out of the queue by mistake, `--check=pole --mutate=ell`; it was run by hand
   afterwards (`runs/chk_mut_ell_pole.*`) and fired (the check raised `LinAlgError`, which `count555_check.py` counts as a fired check).
   Baseline checks: `s0` and `zr` 0 at all eight runs (the wall code calls the same Zerilli propagators as `Star`, so these two verify the wiring, not
   independent physics; their mutations fire); `lval` ok at both stars (reality 0, vacuum <= 1.2e-12, Wronskian <= 1.1e-10); `pole` ok (eta within
   5.6e-4 relative of Re s at 1.30, 3.9e-5 at 1.10, delay sign -1); `ladder` ok; `var` ok at seven runs (worst 6.1e-12 against 3e-8) and
   **FAILS at 1.30 l = 5 (2.63e-7, bar 3e-8)**. That deviation is the same for rm28, rfar150, gauss10 and mesh_half (2.6297e-7, 2.6297e-7, 2.6297e-7,
   2.6297e-7), and the check's own polish (h0 1e-6, 5 rounds) moves the shallow wall-2 member of Amendment 8 by 2.630e-7 on the default star
   (`diag/repol_a1.30_l5_w2.log`), while it moves a converged member by 0 (`diag/repol_a1.30_l5_w0.log`). So the variants do not move the mode; the
   shallow member is not a fixed point of the check's polish. The failure is the same defect as the `wall` failure at that run and is reported
   as a failure of record; the bar is unchanged.
   **Mutations that did not fire:** `bgshift` under `lval` (reality, vacuum and Wronskian do not read the background; #554 fired it through other checks)
   and `kappa` under `pole` and under the star run of l = 3 (count 4, negative 4, every sigma_T identical to the baseline to 1e-9; #554 recorded
   `kappa` missed too, its eta unchanged to 7.8e-6). The closed-star mismatch and the open S near these poles do not depend on the sign of the far-field
   decay constants at the level these checks read. These two are open gaps in the checks, not in the count: no result of record rests on
   `kappa` or `bgshift` alone, but nothing here could detect those two errors either. All other mutations fired: planted 8 of 8; star checks s0, zr, wallswap,
   coarse, ladderstrict, moncrief, ell, noreal, outgoing (lval), swap, qsign, omega, ell (pole); star runs swap (4 of 4 signs flip), onewall, tol50, need2, tau.
   `count555_compare.py` as first written printed `None` for the name of the two Star-mutation rescans (the analysis json does not carry it); it now takes the
   name from the file name, and the output was regenerated.
