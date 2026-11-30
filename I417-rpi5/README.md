# I417-rpi5: #167's and #183's series starts against #180's certified germs

Machine rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores, 8 GB, shared with a choptuik-large-d runner). Issue
https://github.com/nmoinvaz/negative-mass/issues/417. Worktree `~/Source/negative-mass-i417`, branch `wip/i417-starts`
(from main ac525bf). Python 3.14.10 (`~/Source/negative-mass-venv314`), mpmath 1.3.0, numpy 2.5.4, sympy 1.14.0, scipy 1.18.1.
At most two processes, nice 10, `OMP_NUM_THREADS=1`. Written before the run of record; the development runs that shaped it
are the `dev_*` files in this folder and are listed under "Order of events". Everything is **numerical evidence**: the
germs are certified by #180's theorem, but the integration from eta_R to a start is not enclosed.

## The question

#180 proved that every (F_inf != 0, C) is realized by a solution of N = 0 on [eta_R(F_inf, C), inf) (Theorem D, exact
Fractions and Poincare-Miranda; unique by Theorem E). #167 and #183 do not use that solution: they start each inward
walk from the series through eta^-17 at a start eta = L_s chosen by a rule. #180's recommended task 2: compare the two.
The issue text: for the pairs with eta_R > 200, integrate the certified solution from eta_R down to 200 and compare with the
series start the scans used; it fails if the states differ by more than the series truncation estimate.

## What the scans' start is (read from the code, before any comparison)

`conical_global/src/scan.rs` `adaptive_start` and `offgrid.rs` `pick_start`: the start is the smallest rung L of
200 4^k (k = 0..4 in #167, 0..6 in #183) with |N| / sum|terms| <= 1e-20 at the series state (F, F', F''), plus `--lk` extra
rungs in some #183 runs. It is not 200 in general: #167's 187 grid points start at 200 (115), 800 (58), 3200 (14)
(its log, `I167-mac/run_02.log`). So the comparison is at each (pair, start) the scans used, not at 200.

## Universe (fixed by the code, not by a choice)

Every record with a start (`l` or `start_l`) in `I183-rpi5/dump_run_03a` and `dump_run_03b` (the dumps of #183's run of
record, which include #167's 187 grid points): 2256 distinct pairs (F_inf = `fi`, C = c[0] + c[1] exactly, the dd pair), 3068
(pair, start) points. Starts differ between runs of the same pair (extra rungs), so a pair has one to three points.
Classes of a point, by #180's eta_R(F_inf, C) (F < 0 through (F, C) -> (-F, -C), as in #180's table):

| class | condition | pairs |
|-------|-----------|-------|
| planted | eta_R <= 200 (any start >= 200 is inside the certified region) | 618 |
| scan | eta_R > 200 and L_s >= eta_R | 1636 |
| outside | L_s < eta_R | 2 (F = 8, C = -3000 and its mirror F = -8, C = 3000) |

The issue's premise (a start below eta_R) holds for 2 of 2256 pairs. For the other 1638 pairs with eta_R > 200 the scan's
adaptive start already lies at or above eta_R. The supplementary `at200` comparison does what the issue says literally:
for every pair with eta_R > 200 and every scan start above 200, the certified state is integrated from eta_R inward to 200
(below eta_R: not certified) and compared with the series at 200; it has no bar.

## The germ and the comparison

Germ: (G_0, zeta_0) at eta_0 = eta_R (an integer) with Phi(G_0, zeta_0) = (F_inf, c*), c* = f^2 + 15 - 4C/f, by chord Newton
at 44 digits, started from #180's float64 `newton_solve`, Jacobian from float64 finite differences. Phi is #180's reduced
system (tau = ln(eta/eta_0), L = ln G, z = zeta/sigma, huge root x of the cubic by the fixed point in e) ported to mpmath
and integrated by Gragg-Bulirsch-Stoer steps to sigma = eta^-2 = 1e-40 with the tail of #180's `phi` (L_inf = L + 2 sigma,
c = z + 4 (G_inf^2 + 7)(ln eta_0 + tau)). The state at L is (F, F', F'') = (G, p/L, (q - p)/L^2), p = L F', q = -x p^2.
For F < 0 the germ of (-F, -C) is negated. `conical_params.py` and `conical_global.py` are imported unchanged.

Series state: the n <= 17 series of `conical_global.py` (pickle sha256 58a82bb7...a4e4... as in #183 and #190), exact
rational coefficients at the pair's exact (F_inf, C), evaluated in mpmath: S17 (through eta^-17) and S15 (through eta^-15).

**Series truncation estimate** (the issue's "series truncation estimate"; fixed here before the run of record):
tau_c = |S17_c - S15_c| per component c in (F, F', F''), the size of the last two series terms. It is an estimate of the
size of the neglected terms, not a rigorous bound. **Allowed difference** allowed_c = tau_c + 1e-30 |S17_c|: the second
term is the floor of the two numerical values, the scans' double-double start state rounds near 5e-32 relative and the
germ at 44 digits near 1e-35. **Ratio** r_c = |cert_c - S17_c| / allowed_c. A point passes when r_c <= 1 for all three
components. The pair-level and class-level verdicts are the counts of points with r_c > 1 and the largest r_c.
Equivalent shift of C: |cert F - S17 F| L^4, reported only (a change dC in C changes F at L by dC / L^4).

## Checks, bars and controls (written before the run of record)

| check | what | bar |
|-------|------|-----|
| port | e-hat of the mpmath port against `conical_params.huge_state` (float64) at 6 states | relative 1e-12 |
| phi_f64 | Phi of the mpmath integrator against `conical_params.phi` (float64) at 3 data | G_inf 1e-12, c 1e-9 (float64 tail) |
| state_def | N(F, F', F''; eta) of the state built from (G, zeta, eta) at 4 data | abs(N) / sum abs(terms) <= 1e-30 |
| series_odd | series at (-F, -C) is minus the series at (F, C), 3 pairs x 2 L | 1e-38 |
| series_on_N | stored abs(N)/sum abs(terms) of the scans (at the start and at every rung of the stored list) against mine | relative 1e-3 where stored >= 1e-26, else mine <= 1e-20 |
| start_rule | smallest rung of 200 4^k with residual <= 1e-20 against the stored start (last rung of the stored residual list where there is one) | equal for every record; the stored start is never below it |
| grid167 | #167's 187 grid points are in the dumps, with start counts 115 / 58 / 14 | exact |
| planted_noise | compare() on the certified state plus an offset of 0.5 and 2 times the allowed difference in each component | r equals the offset to 1e-3, verdict follows |
| prec | certified (F, F', F'') at 44 and 52 digits, 3 sample pairs | relative 1e-28 |
| indep | F(L) of the germ by `conical_params.direct_run` (float64 RK4 on the cubic N = 0, no reduced variables), sample pairs with F > 0 | relative 1e-11 |
| germ_resid | Phi(germ) = (F_inf, c*), every pair | relative 1e-30 |
| stall_guard | planted pole: y' = y^2, y(0) = 1 integrated to t = 2 with the controller of Phi | stops with ContinuationStop at abs(t - 1) < 1e-6 within 8 s |
| cap_timer | `arm(1)` around a 4 s busy loop | PairTimeout between 0.9 and 2 s |
| coverage | every pair of the universe has a result without error; a pair that timed out is not covered | all |
| planted_pairs | class planted: r_c <= 1 | every point |
| scan_starts | class scan: r_c <= 1 | every point |
| outside | class outside: r_c <= 1 | every point (a result either way) |

`planted_pairs` is the planted-truth step: for eta_R <= 200 the scan's start is inside what #180 certifies and the
comparison must agree; the same code then runs on the pairs the issue is about. `planted_noise` is the planted
offset. Sample pairs (a fixed rule, `sample_pairs`): in each of the classes planted and scan, the F > 0 pairs at
quantiles 0.1 and 0.9 of eta_R and the F < 0 pair at 0.5; the controls run every check on these six pairs, and
`series_on_N`/`start_rule` on those six and every 56th pair of the universe.

Controls (`--mutate=NAME`, run as subprocesses, every check under each control; a control passes if exactly the declared
checks fail). The declared targets are the checks that failed in the development runs `dev_ctl_*.log` (one run per mutation, sample mode) and are listed in
the next table, fixed before the run of record:

| control (`--mutate=`) | what it breaks | checks declared to fail |
|---|---|---|
| `port-km` | the sign of km in the mpmath port | port, phi_f64, state_def, prec, indep, coverage, planted_pairs, scan_starts |
| `phi-z` | z_0 = zeta_0 eta_0 instead of zeta_0 eta_0^2 in Phi | phi_f64, planted_noise, prec, indep, coverage, germ_resid, planted_pairs, scan_starts |
| `q-sign` | q = +x p^2 instead of -x p^2 in the state | state_def, planted_pairs, scan_starts |
| `start-bar` | start rule bar 1e-10 instead of 1e-20 | start_rule, grid167 |
| `ser-k13` | series through eta^-13 in place of 17 | series_on_N, start_rule, grid167, planted_pairs, scan_starts |
| `shift-C` | C + 1 in the series of the comparison | series_odd, planted_pairs, scan_starts |
| `mirror-sign` | the certified state of F < 0 pairs not negated | planted_pairs, scan_starts |
| `cmp-F-only` | compare() looks at F only | planted_noise |
| `prec-low` | integration to infinity stopped at sigma = 1e-12 | prec, planted_pairs, scan_starts |
| `no-guard` | no floor on an accepted step in `integrate()` | stall_guard |
| `no-cap` | `arm()` does nothing, no wall cap | cap_timer |

Under `port-km` and `phi-z` the germ stops converging for some or all sample pairs, so checks that need a germ raise; a raise counts as that check failing (`guard`), and `coverage` fails because a pair raised. `indep` compares F only (`direct_run` returns F), so it is not a target of `q-sign`, which changes F'' only; F' and F'' are covered by `state_def` (N = 0 at the state, shared with the series through `det_classify.conical_N`) and by the comparison with the series.

## Run plan

Pilot: the four pairs with the largest eta_R, one with eta_R about 36000, one at 9332 (`dev_pilot.log`): 6 to 11 s per pair,
so all 2256 pairs run (about 2 h on two processes), no subset. Launched detached, resumable (`pairs_<i>of<n>.jsonl`
appended per pair), per-run `.rc`, then `--report` (library checks, pair checks, controls). Nothing stops a run for memory.

## Order of events

1. Before the criteria above, exploration (files `dev_00_*`): the universe and the start rule were read from the dumps and
   the crate; #180's reduced system was ported and its speed tuned (the first integrator took 17 s per Phi at 60 digits,
   the final one 1.2 s at 44); the comparison was run on two pairs (F = 1, C = 0 and F = 0.5, C = 10) to see its scale:
   relative differences from 5e-30 (F at 200) to 8e-24 (F'') against truncation estimates 6e-27 to 4e-21, so the
   differences were 0.01 to 0.2 of the estimates. The floor 1e-30 was set after that, from the dd rounding of the scans
   (5e-32) and the germ's precision, and no value in those two pairs would pass or fail differently with 1e-31 or 1e-29.
2. `dev_sample*.log`: the full check set on the six sample pairs without a mutation, 13 of 13 pass; the first run had
   `start_rule` failing for 12 of 100 records, all in #183 runs with `--lk` extra rungs, whose stored residual list ends
   at the rule's rung while `l` is higher; the check was changed to compare the rule with the end of that list
   (this README's text for `start_rule`), not the bar.
3. `dev_ctl_*.log`: one development run per mutation (below).

## Run history

**Attempt 1, 2026-11-29 14:37 PST (22:37 UTC), script 49ee987.** Two workers (`--run=0/2`, `--run=1/2`, `launch_I417.sh`), no per-pair
time limit. They wrote 17 and 16 pairs by 14:38:47 PST and then neither wrote again. The coordinator found them at 99.9 % CPU
10 h later and had me stop them (pids 3595 and 3610 only, SIGTERM at 2026-11-30 08:47 UTC, rc 143, not a memory stop). Their
rows are kept in `results_attempt1/`; their logs are `logs/run_*of2_20261129-143702.*`.

**Diagnosis (`logs/stall_worker0.log`, `logs/stall_worker1.log`, `dev_stall_diagnosis.py`).** The next pairs were F = -128 with
C = +1e8 and C = +3e7 (eta_R 4048). The germ, the outward sweep and the scanned start finished in about 20 s. The hang is the
supplementary inward continuation from eta_R to 200 (class `at200`, descriptive, no bar). There the reduced variable z = zeta/sigma
of #180's system grows without bound at a finite tau (tau = -1.6004 and -2.4021, that is eta about 817 and 366, above 200), while
ln G stays near 4.85. The controller's error estimate sits at 3.4e-36, below the tolerance 1e-34, so each accepted step is shrunk
by about 0.95 and t never reaches the end: 4000 steps, step 1e-76, z 1e80, t constant to six digits. Only rejected steps had a
floor (1e-10), accepted ones had none. This says where the reduced continuation stops. Whether F or F' itself diverges there was not examined;
below eta_R nothing is certified.

**Amendment 2026-11-30, before the rerun (script 5a728f2, by agreement with the coordinator).**
- `integrate()` raises `ContinuationStop` when an accepted step (not the final step clipped to the end) is below 1e-10. In the
  at-200 stage the row stores `inward_error` and `inward_eta_stop` = eta_R e^t at the stop (where the reduced continuation
  stops); the scanned starts of that pair are kept. Planted check `stall_guard`: y' = y^2 stops at |t - 1| = 2e-9 in 0.7 s.
- Wall caps: 600 s per pair (`--cap`), 120 s for the at-200 stage (`--cap200`), by `signal.setitimer`. A pair over 600 s writes a row with
  `error` starting `PairTimeout`; it counts as not covered (check `coverage` fails and the closing report lists it), never as
  passing. An at-200 stage over 120 s stores `inward_error` `PairTimeout` and keeps the scanned points. Planted check
  `cap_timer`; controls `no-guard` and `no-cap` (dev runs `dev_fix_*.log`: no mutation 16 of 16 pass, `no-guard` fails
  `stall_guard` only, `no-cap` fails `cap_timer` only).
- The two stalled pairs now finish in 17 s each with the stop at eta* = 817 and 366 (`dev7_pairs.log`).
- Reporting added: the closing report gives the number of at-200 points whose continuation stopped, with the range of eta*
  (where the reduced continuation stops), by pair class (scan, outside).
- Attempt 1's 33 rows are not mixed in: everything is rerun into `results/` with 5a728f2. No criterion, bar or declared target
  of the earlier sections changed.

## Run of record, 2026-11-30

Script 5a728f2 (sha256 eec3f8f18eeb1050ebfdc72c7ad119232a368ab28fb5433647f726f3c88ab611). Workers `logs/run_{0,1}of2_20261130-005826.*`
(rc 0) wrote `results/pairs_{0,1}of2.jsonl`, 1128 rows each (2256 pairs, 0 errors). The report is
`logs/report_20261130-030946.log` (rc 1, 2008 s), copied to `notes/warp/conical_params_starts_output.txt` of branch
`wip/i417-starts` (note `conical_params_starts.md`, commit b039918).

- 27 of 28 checks pass. `start_rule` FAILS: 4 of 6109 records differ. All 4 are `series --lk 6` dumps of `I183-rpi5/dump_run_03a`
  (F = 0.001, C = 1e5 and F = 1, C = 1e8, dd and qd) whose start was forced by the command line and which carry no residual list;
  the check, as declared above, takes the stored L as the rule's rung where there is no list. The scans' records of the same pairs
  end their lists at 204800 with `l` = 819200 (the `--lk` extra rung), so rule and scans agree. The bar and the script were not
  changed after the run.
- Comparison: planted 755 points, scan 2311, outside 2; max r 0.0098, none above 1.
- At 200 (descriptive): 1636 pairs attempted, 1131 reached 200, 505 did not (452 `ContinuationStop`, eta* 205.3 to 20000.0,
  median 1224.7; 53 `e_solve did not converge`); the report line wording "1131 pairs ... 505 inward continuations" reads as if 505
  were part of 1131; it is 1131 + 505 = 1636.
- 11 of 11 controls fire on their declared targets only.
