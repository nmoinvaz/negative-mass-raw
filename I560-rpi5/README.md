# I560-rpi5: the four l = 2 trapped-mode candidates searched as growing zeros with three codes

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d).
Issue: https://github.com/nmoinvaz/negative-mass/issues/560

Written before any run of record. A failed check is a result. No bar is changed after data; a change is an
*Amendment* at the end, with its date and the reason, and the old bar stays visible.
Status words for every result: *numerical evidence*.

## Question

At l = 2, four negative-energy trapped modes of #555 have no known zero. Under #553's hypothesis H each is a growing
l = 2 zero (Re s > 0) that #366 and #502 missed. Does each of the three codes find a zero there?

| id | alpha_0 | sigma_T (#555, `I555-rpi5/count555_output.txt`, column sigma_T) |
|---|---|---|
| L2a | 1.30 | 0.339739575 |
| L2b | 1.30 | 0.461890451 |
| L2c | 1.10 | 0.355080223 |
| L2d | 1.10 | 0.563323264 |

Stars (copied to `needle/stars/snap/`, sha256 checked against `I6-mac/stars/snap/` before the run):
`star_a1.3000.npz` 1d83afda0923fbc5efe9114abde8ffa848fb426073a4de8836a1677229dbba7d,
`star_a1.1000.npz` f0fe53fca4aa494cff427037c7574ecb69d76447f23c23218635f6b62262ac9a.

Time dependence is e^{s t}, s = i sigma + Re s. #554's pole p = sigma0 + i eta has Re s = -eta. A growing zero has
eta < 0, a negative delay and a negative energy. "Width" below means |eta| = Re s.

**P bar** (#555): |sigma_T - Im s| <= 20 Re s + 2e-8, with the Re s of the zero tested.

## The three codes

| code | what | entry |
|---|---|---|
| #554 | real-axis S-matrix shooting, no determinant, pole fit of S(sigma) | `realaxis554_star.Star(path, ell=2)`, `realaxis554_est.analyze` |
| #6 | determinant D(s) of `polar_solver.PolarProblem` at rtol 1e-12, #551's route 3 (second secant point 1e-10 away, `needle_secant`) | `compact_polar_track502.new_problem(spec, 2)`, `compact_polar_touch551_cls.use_route3` |
| #501 | Chebyshev collocation, bordered Newton in s, l = 2 | `indep_polar501.Problem(bg, 2, N, L, rfar=2000, drop=(3,5,1))`, `.solve` |

The scripts import all three unchanged (`ell2cand560_imports.py` prints the import closure of each driver and the
modules the drivers share).

**What the three share** (recorded, not a defect to remove): the stored star snapshots above (same background arrays);
#554 and #501 share `indep_polar501_bg` (snapshot reader, `tail_coef`) and `indep_polar501_coef` (T and c, the
perturbation equations); #6 has its own equations and integrator but reads the same snapshots. Their backgrounds are
interpolated differently, so Im s differs between #6 and #554 or #501 at the 1e-9 level (seen in #547 and #549 at l = 3).
The agreement of the three is therefore a **spread** over methods and discretizations, not an enclosure.
"Error bar" in every table means: the max minus min over the variants listed for that code. #554's `spread` is a
spread over fit choices (window, degree) only and is reported as such.

## Starts and the box

#554's R1 run gives, per candidate, eta_554 (negative when growing), sigma0_554 and the delay sign. Both solvers then
start from s = |eta_554| + i sigma (the task's start s = eta + i sigma_T with the width read as Re s):

| start | s |
|---|---|
| S1 (primary) | \|eta_554\| + i sigma_T |
| S2 | \|eta_554\| + i sigma0_554 |
| S3 to S6 | \|eta_554\| + i (sigma0_554 + d), d = -1e-8, -1e-9, +1e-9, +1e-8 |

**Box** B = {\|Im s - sigma_T\| <= 20 \|eta_554\| + 2e-8, 0 < Re s <= 10 \|eta_554\|}. "No zero is found within B"
is reported with the box counts: starts run, converged, converged inside B with the root bars, converged inside B
without them, converged outside B, not converged.

The #554 guess ladder: `analyze` runs with the width guess 1e-6, 1e-9, 1e-12 from sigma_T; the three must agree on eta
to 1 % to count as one estimate (otherwise all three are reported and R1 FAILS).

## Outcome classes (per solver, per candidate)

* **FOUND**: a converged root in B with Re s > 0 that meets the solver's root bars, whose Im s is within the P bar of
  sigma_T (with its own Re s), and whose Re s matches |eta_554| to B_ETA = max(0.02 |eta_554|, spread of the solver over
  its variants, spread of #554 over its variants).
* **FOUND-UNRESOLVED**: a converged root in B with Re s > 0 inside the P bar and B_ETA, that misses a root bar or whose
  variant spread is >= Re s / 10 (sign not resolved).
* **NOT FOUND**: otherwise, with the box counts.

Root bars: #6: |D| <= 1e-8 and last secant step <= 1e-10 (#512's bars, `BAR_D`, `BAR_STEP`); #501: last |ds| <= 1e-12
within 30 iterations, and the N rule below; #554: |eta| > 3 spread, delay sign -1 and valid.

**Z** (per candidate) is met when #6 and #501 are both FOUND. Z reports the class of each. **S** (per candidate, #512's
rule) is met when the variant spread of every FOUND solver is < Re s / 10 and all Re s > 0.

**N rule** (#547's, with l = 2 cells): the root from (L, N) = (50, 451) is re-run at (60, 541). It counts only if
|s60 - s50| <= B_STAB2 and it moves by more than 1e-4 (or does not converge) under `--mutate=ell` at (50, 451).
B_STAB2 = 10 x the largest |s60 - s50| over the three known l = 2 zeros of the control IC, computed in the same run.

## Checks, bars and mutations

Every check has a `--mutate=` that must make it fail (exit 1). A check run without a mutation exits non-zero when its
bar fails.

### Planted (before any run of record)

Plant widths |eta| are the #554 dev values rounded to one digit (see Dev): L2a 2e-8, L2b 2e-11, L2c 3e-7, L2d 2e-8.

| id | what | bar | `--mutate=` (must fail) |
|---|---|---|---|
| RP | #554 `PL1` at sigma_T with the plant width, eps = -1 (growing) and +1, variants clean, noise (PL1's own 2e-10), bgphase, neighbor; `est.analyze` from sigma_T + 3e-8 with the three width guesses of R1 (1e-6, 1e-9, 1e-12), all three must pass | \|eta_est / eta - 1\| <= 1 %, sign(eta_est) = eps, delay sign = eps and valid, \|eta\| > 3 spread; 32 cases x 3 guesses | `conj`, `rate2`, `noise` (noise 0.2): each fails on every case it can |
| DP | #6 `Needle` (K 5.1e-3, noise 3e-5 K, #551's P3 values) at p = width + i sigma_T, needle widths w = 5e-8, 4e-10, 1e-11, starts p + d (+Re) and p - i d, d = 1e-12, 1e-11, 1e-10, 3 seeds, `needle_secant` | \|z - p\| <= max(1e-12, 1e-4 w), last step <= 1e-10, all 216 runs. d = 1e-9, 1e-8 are run and reported, no bar | `p3_registered` (the registered secant, `SECANT_REG`): fails on the w <= 4e-10 rows |
| IP | #501 `Problem.solve` unchanged on an analytic matrix M(s) = Q diag(1, ..., 1, g(s)) Q^H (n = 280, Q random unitary), g = 1e-3 ((s-p) + 30 (s-p)^2) + noise 1e-16 absolute on g (1e-13 in s), p = width + i sigma_T; starts p + d (+Re) and p - i d, d = 1e-10, 1e-8, 2 seeds | \|s - p\| <= 1e-12, last \|ds\| <= 1e-12, all 32 runs | `offp` (the declared p moved by 1e-9): fails |
| DFP | the floor estimator of #549 (`indep_ell3_549_noise.py --planted`), unchanged | its own bars (exit 0) | `nolin`, `double` (its own): exit 1 |

### Measurements

| id | what | bar | `--mutate=` (must fail) |
|---|---|---|---|
| R1 | #554 `analyze`, ell = 2, from sigma_T, three width guesses | the three agree to 1 %; \|eta\| > 3 spread; delay sign -1, valid; eta_554 < 0; sigma0_554 within the P bar of sigma_T (with Re s = \|eta_554\|) | `ell` (Star with the l + 1 equations), must fail on all four; `qsign` reported (>= 1 of 4) |
| RV | R1 under the ten variants of `realaxis554_check.VARIANTS` | error bar = max - min of eta over the variants; reported. Fails if any variant loses the sign or the pole | `ell` as above |
| RC | #554 at the known zeros: s1, s2 at 1.30, s1 at 1.10 (`count555_compare.KNOWN`) | \|(-eta) - Re s_known\| <= max(0.02 Re s_known, 3 spread) (#554's W bar) | `c_shift`: the reference Re s x 1.1: fails |
| D1 | #6 route 3 at rtol 1e-12 (`CP.RTOL` set before the star is built), base variant, starts S1 to S6, `needle_secant` (tol 1e-14, nmax 40) | FOUND per the classes; the box counts reported either way | `ell` (l = 3 equations at the same starts), must fail on all four; `p3_registered` reported |
| DV | `T.run_variants` from the D1 root over the 8 variants of `T.VAR_LIST` (`v:rtol 1e-12` equals the base here, since the base rtol is already 1e-12: seven distinct) | error bar = max over variants of \|s_v - s_base\|, Re s spread; FOUND needs spread < 1e-8 absolute (`BAR_SPREAD`) | as D1 |
| DF | D's floor at the D1 root: 21 points c + 1j 1e-14 (k + 0.5), k = -10..10, `indep_ell3_549_noise.fit` | reported (floor, slope, floor / (\|D'\| ) as a position scale); the estimator is valid when the fit residual is the noise (slope relative error < 1) | `nolin` (DFP's) |
| DC | #6 at the known zeros from a start 1e-7 away: s1, s2 at 1.30 (`T.REF`, bar 1e-10), s1 at 1.10 (`KNOWN`, bar 1e-7: eight digits) | \|s - ref\| <= bar | `c_shift`: reference moved by 1e-6: fails |
| I1 | #501 at (50, 451) and (60, 541), starts S1 to S6, `solve(s0, tol=1e-13, maxit=30)` | FOUND per the classes (N rule included); box counts reported | `ell` (#501's own `mutate='ell'`): the N rule's move test; no FOUND may remain on any candidate |
| IC | #501 at the known zeros, same cells and starts S1, S2 around each | \|s - known(50, 451)\| <= 1e-8 from both starts; sets B_STAB2 | `c_shift` |
| X | cross-solver: |Re s| and Im s of the FOUND roots, #554 vs #6 vs #501 | reported as a table with B_ETA and the P bar; fails when a FOUND root is outside the P bar or B_ETA of another | `x_shift`: #501's Re s x 1.1: fails |
| I | independence record: the import closure of each driver, and the shared modules | printed; fails if a driver imports `polar_solver`, `compact_polar*` outside the #6 driver, or `indep_polar501*` outside the #501 and #554 drivers | `--plant NAME` adds NAME to a driver: fails |

Predictions (written before the runs, from the dev values below): L2a, L2c, L2d FOUND by all three. L2b: the real-axis
width is the main estimate; #6's |D| at the root sits at its floor above the 1e-8 bar (FOUND-UNRESOLVED), #501 FOUND with
a spread that may or may not resolve Re s = 2.2e-11. I do not predict the S outcome for L2b.

## Dev (not of record)

`dev/` holds three scripts (`dev_real.py`, `dev_d6.py`, `dev_sec.py`) run before this README, on all four candidates for
#554 and on L2a, L2b, L2c for #6 and #501, from starts at or near the answer. Their values fixed the plant widths above
and the prediction. Values seen (not quoted anywhere as results):

| id | #554 eta | #6 | #501 |
|---|---|---|---|
| L2a | -2.159882e-08 | Re s 2.15988e-08, \|D\| 4e-10 | Re s 2.15988e-08 |
| L2b | -2.243349e-11 | Re s 2.2433e-11, \|D\| 2.3e-8 | Re s 2.2432e-11 |
| L2c | -3.168838e-07 | Re s 3.16884e-07, \|D\| 5.8e-13 | not run |
| L2d | -2.130373e-08 | not run | not run |

## Cost and stop rules

At most 2 processes, `nice 10`, one BLAS thread, detached with `systemd-run --user --unit=nm-i560-<name>`. Never touch
choptuik-large-d. No memory stop (a watcher only reports). Cost per start: #554 about 20 s per width guess, #6 about
5 s per D (a root about 30 s), #501 about 20 s per start at N = 451. Planned compute under 3 h. The task stops at 8 h of
compute; a job over 2 h is stopped by its own `timeout` and reported.

## Layout

```
I560-rpi5/
  README.md      this file
  scripts/       run_jobs.sh, jobs_*.txt
  logs/          one log per job, never overwritten, last line `NAME exit N`
  runs/          json per job, NAME.rc, NAME.start
  dev/           the three dev scripts
  needle/        star copies (R512, CP_SNAP for #6)
```

Code: worktree `negative-mass-i560`, `phase2/nonradial/ell2cand560*`, branch `wip/i560-ell2-candidates`.

## Amendments

Written 2026-12-05, before any run of record (`logs/` and `runs/` are empty). A pilot of the DP driver (dev, not of record,
not quoted as a result) showed route 3 recovers a planted needle only when the start is within about one needle width
of the zero. The declared DP is therefore **unchanged** and is expected to **fail** (exit 1) on its w = 1e-11 rows: 48 of
216 runs in the pilot, none at the other widths. That failure is reported as a result.

1. **DP gate.** The runs of record of D1, DV and DF start only when the DP rows at w = 5e-8 and 4e-10 (144 runs)
   all pass and `p3_registered` fails at least one of those rows for every candidate. The w = 1e-11 rows are reported
   whatever they do, and L2b's #6 class cannot rise above FOUND-UNRESOLVED if DP fails there.
2. **DP2** (added, same planted needles and seeds as DP): second secant point at step 1e-11 and at 1e-12 instead of
   1e-10, widths 5e-8, 4e-10, 1e-11, offsets d = 1e-12, 1e-11, 1e-10, 1e-9, 1e-8 (both directions, 3 seeds, 480 runs).
   Bar: \|z - p\| <= max(1e-12, 1e-4 w) and last step <= 1e-10 on every run whose d <= w (the start within one needle
   width); the other runs are reported. `--mutate=p3_registered` (the registered step 1e-10) must fail.
3. **D1 second pass.** If none of S1 to S6 ends converged in B with the #6 root bars at step 1e-10 (the registered
   route 3), the six starts are rerun at step 1e-11, then 1e-12. Box counts are reported per pass.
4. **Root of record** (for #6 and #501): the first end, in the order S1 to S6 (for #6, first pass then second), that
   converged and lies in B with the root bars; otherwise the first that converged in B without them (class
   FOUND-UNRESOLVED at best); otherwise none (NOT FOUND, with the box counts).
5. **DP and RP mutation reading.** A mutation fires when it fails rows on which the unmutated run passes (DP:
   `p3_registered` must fail rows at w <= 4e-10, where the unmutated route passes).
6. **IC and I1 details** (clarifying the table rows; no bar changes). IC starts are ref + 1e-7 and ref - 1e-7 i at (50, 451); the
   bars are: both ends converged (last |ds| <= 1e-12), agree to 1e-8, each within 1e-7 of the stored value (`KNOWN`, seven to
   eight digits; #6's 11-digit `T.REF` agrees with #501 to about 1e-9), and the root re-run at (60, 541) converged. B_STAB2 =
   10 x the largest |s60 - s50|. I1's variants are the converged in-box ends of S1 to S6 and the (60, 541) root: the
   spread is the largest distance to the root of record, the Re s range sets the sign test (S) and enters B_ETA.
   FOUND for #501 needs: root of record converged in B inside the P bar with Re s > 0, N rule met, Re s within B_ETA of
   |eta_554|. A root in B that fails the N rule or B_ETA is FOUND-UNRESOLVED.
7. **Check I** is `ell2cand560_imports.py`. Forbidden per driver: #554 driver `polar_solver`, `compact_polar*`,
   `indep_polar501`; #6 driver `indep_polar501*`, `realaxis554*`; #501 driver `polar_solver`, `compact_polar*`,
   `realaxis554*`. `--plant compact_polar` must exit 1. Shared modules are printed.
8. **Job order.** `scripts/jobs_a.txt` (#554 and #6 jobs) and `scripts/jobs_b.txt` (import check, #501 jobs and the
   `D1_L2c_ell`, `D1_L2d_ell` mutation runs of #6) run as two processes; `NAME@DEP=N` waits for `runs/DEP.rc` and requires the exit status N (a planted check before the
   measurement it supports; its mutations exit 1). `ell2cand560_record.py` reads the runs and prints every CHECK line.
