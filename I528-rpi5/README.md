# I528-rpi5: argument-principle counts of #501's l = 2 zeros, and #501's solver at l = 3

Machine: rpi5-ubuntu (Raspberry Pi 5, aarch64, Linux 6.17). Issue: https://github.com/nmoinvaz/negative-mass/issues/528
Code: branch `wip/i528-count` of nmoinvaz/negative-mass. `phase2/nonradial/indep_polar501_count.py` is new (commit
ec70e0f at the time of writing this file); `indep_polar501.py` is not modified, so the #501 base run is unchanged bit
for bit by construction.

This file declares every check, its bar and its `--mutate=` option. It is written before any reading of a real-star
count or any l = 3 solve. What was run before it: synthetic and planted (mini boson star) development runs, listed
at the end under "Development runs". Read before it, not run: #501's README and results, which give the zeros the
boxes are built around (1.30: s = 9.926839e-5 + 0.01906807 i at L = 60, N = 541; 1.10: s = 1.441502e-4 + 0.05283095 i
at L = 50, N = 451; mini: s = -5.35369e-5 + 0.1195191194 i at L = 50, N = 351), and Macedo et al. 2013 (arXiv:1307.4812)
Table V for the mini boson star's l = 2 modes.

## What is counted

M(s) is the 7 nh x 7 nh collocation matrix `Problem.assemble(s)` of #501's solver, boundary rows included (the Newton
matrix of `Problem.solve` is bordered and its determinant does not vanish at a zero, so it is not used). Count =
(1 / 2 pi) times the change of arg det M along the box boundary, counterclockwise.

* Phase count (`indep_polar501_count.py`): arg det M = sum of the pivot angles of an LU plus pi per row swap. Each edge
  starts at 8 intervals and is refined until both half steps of an interval have |d arg| <= 0.6 (dmax) and add to the
  full step within 0.1 rad (the guard). The count is an integer by construction (a closed sum of principal-value
  steps), so its content is the step control: the run exits 1 if a step exceeds dmax or a guard exceeds 0.1.
* Trace count (`--trace`): (1 / 2 pi i) times the contour integral of tr(M^-1 dM/ds), Gauss-Legendre (12 nodes,
  panels no longer than the shorter box side), central difference for dM/ds with step 1e-3 times the shorter box side.
  It shares only `Problem.assemble` with the phase count (no LU phase, no unwrapping, no step control). Limit: it
  does not resolve a zero closer to the contour than about a tenth of a panel; the real boxes below have the zero at
  least 5e-5 (Re) and 9e-4 (Im) from the contour. Bar: real part within 0.02 of an integer and imaginary part below 0.02.
* LU check (`--lucheck K`): the phase of det M at K contour points is recomputed from the LU of a randomly row- and
  column-permuted M (a different pivot sequence), corrected by the permutation signs, and compared with the phase used.
  Bar 3e-2 rad (a third of the guard, so three times the noise stays under the guard). A first draft of this bar,
  1e-3 rad, failed in the development run on the planted box (7.44e-3 rad at 12 points); the bar was set from the guard
  before any real reading, and both numbers are reported here.

Independence: nothing here opens or imports `polar_solver.py`, `compact_polar*.py`, `winding2*.py` or the #366 to #520
scripts. The counter shares with the solver under test (#501's `indep_polar501.py`) the matrix M(s), the background
snapshot and the Newton start values; it shares nothing with #6's or the winding scripts' counts.
Analyticity: M(s) is analytic in the boxes below. The Yukawa cuts lie on Re s = 0 for Im s above 1 - omega. The 1.30
and 1.10 boxes have Re s > 0. The mini boxes reach Re s < 0 only at Im s <= 0.1305, below the mini star's cut onset
(Im s = 0.147).

## Boxes (fixed here; never moved after a count is seen)

Re s range x Im s range.

| name | star | Re s | Im s | expected |
|---|---|---|---|---|
| B_mini | mini boson star I (omega = 0.853087), planted | [-1.035e-4, -3.5e-6] | [0.1185, 0.1205] | 1 |
| B_mini_up | same | [-1.035e-4, -3.5e-6] | [0.1285, 0.1305] | 0 |
| B_mini_dn | same | [-1.035e-4, -3.5e-6] | [0.1085, 0.1105] | 0 |
| B_130 | T10, alpha_0 = 1.30 | [5e-5, 1.5e-4] | [0.018, 0.020] | 1 |
| B_110 | alpha_0 = 1.10 | [9.4e-5, 1.94e-4] | [0.0518, 0.0538] | 1 |

Resolutions (L, N): mini (50, 441) and (60, 541); 1.30 (60, 541) and (50, 451); 1.10 (50, 451) and (60, 541).
rfar = 2000, drop rows (3, 5, 1) as in #501. Environment: `OMP_NUM_THREADS=1`, `nice -n 10`, at most 3 processes.
`I501_MINIBS` = `I501-rpi5/data/minibs_own_star.npz`; `I501_SNAP` = `I6-mac/stars/snap/star_a1.3000.npz` (1.30) and
`star_a1.1000.npz` (1.10).

## Checks

Every check below can fail. Mutations are run on the planted or synthetic problem. No mutated run is made on a real
star.

### A. The counter on synthetic planted zeros (`scripts/run_synth.sh v4 logs/synth`)

M = A - s I, A = Q diag(lam) Q^H with Q unitary, n = 400, planted zeros exact, bulk eigenvalues log-uniform in
modulus 1e-2 to 1e4 with random phase, box B_130's shape ([5e-5, 1.5e-4] x [0.018, 0.020]).

| id | line | bar |
|---|---|---|
| A1 | `syn0` zero outside, `syn1` one inside, `syn2close` two zeros 3e-5 apart, `syn3` three | phase count 0, 1, 2, 3, exit 0 |
| A2 | `syn_out1e-6`, `syn_in1e-9`, `syn_out1e-9` | phase count 1, 2, 1, exit 0 |
| A3 | `syn3_lucheck` | LU check at 20 points <= 3e-2 rad |
| A4 | `syn0_trace`, `syn2close_trace`, `syn3_trace` | trace count 0, 2, 3 within 0.02, exit 0 |
| A5 | `syn_out1e-9_trace` | exit 1 (the declared limit of the trace quadrature, not a defect of the phase count) |
| A-M1 | `--mutate=orient` on `syn2close` | exit 1 (count -2) |
| A-M2 | `--mutate=coarse` on `syn2close` and on `syn_out1e-9` | exit 1 (no refinement misses the pair and the near-contour zero) |
| A-M3 | `--mutate=nosign --lucheck 20` on `syn3` | exit 1 (permutation sign dropped: LU check 3.14 rad) |
| A-M4 | `--trace --mutate=tsign` on `syn2close` | exit 1 (count -2) |
| A-M5 | `--trace --mutate=tcoarse` on `syn2close` | exit 1 (one 4-node panel per edge) |

### B. The counter on the planted mini boson star, l = 2 (`logs/planted/`)

The planted mode is #501's -5.35369e-5 + 0.1195191194 i (bar 1e-6 met for L >= 50).

| id | what | bar | development effect |
|---|---|---|---|
| B1 | phase count in B_mini at (50, 441) and (60, 541) | count 1 at both, exit 0 | +1.000000 at (50, 441), max step 0.425 |
| B2 | phase count in B_mini_up and B_mini_dn at (50, 441) | count 0 both, exit 0 | 0, 0 (max step 0.014, 0.006) |
| B3 | `--mutate=qsign` on B_mini at (50, 441) | count differs from 1, exit 1 | count 0, exit 1 |
| B4 | `--mutate=ell` on B_mini at (50, 441) | count differs from 1, exit 1 | count 0, exit 1 |
| B5 | `--trace` on B_mini at (50, 441) | count 1 within 0.02, exit 0 | met: +1.000237 - 3.23e-4 i (2382 s), `logs/dev/dev_mini_trace.log` |
| B6 | `--lucheck 12` on B_mini at (50, 441) | <= 3e-2 rad | 7.44e-3 rad |

`omega` (shifts the mode by about -1.07e-3 in Im s, at the box edge) and `moncrief` (shifts it by about 2e-7) are not
declared as count mutations: neither is guaranteed to move a count of this box.

### C. The l = 2 counts at the real stars (`logs/real/`)

| id | what | bar |
|---|---|---|
| C1 | phase count in B_130 at (60, 541) and (50, 451), `--lucheck 24` | count 1 at both; exit 0 |
| C2 | phase count in B_110 at (50, 451) and (60, 541), `--lucheck 24` | count 1 at both; exit 0 |
| C3 | #501's Newton zero at the same (L, N) lies inside the box | inside |
| C4 | `--trace` in B_130 and B_110 at (50, 451) | count 1 within 0.02, equal to the phase count |

If any count differs from 1, or the two resolutions of a box differ, or C3 or C4 fail: the disagreement is reported
with the box's phase steps (the CSV beside each log) and the run STOPS before any l = 3 solve. Nothing about a box, a
bar, dmax, the guard or a resolution is changed after a real count is seen.

### D. l = 3 (`logs/ell3/`), only after A, B, C pass

l = 3 is solved with #501's `Problem(ell = 3)`. No published l = 3 polar value exists for the mini star (Macedo et al.
2013 Table V has l = 0 and 2). The reference is the coordinator's l = 3 Mini BS I polar zero from #6's solver (to be
recorded here with its guess, its two rtol values and the #6 commit, before the planted run).

| id | what | bar |
|---|---|---|
| D1 | `indep_polar501.py --case mini --ell 3` from a start within 5e-3 of the reference at (L, N) = (50, 441), (60, 541) | converges within 1e-6 of the reference at both. If the reference's own two rtol values differ by more than 1e-6, the check is reported as unresolvable at 1e-6, not loosened |
| D2 | `--mutate=ell` from the same start | does not converge to within 1e-6 of the reference |
| D3 | real l = 3 at T10 (alpha_0 = 1.30), grid L in {50, 60, 70} x N in {9L + 1, 12L + 1} (451, 601, 541, 721, 631, 841), starts s0, s0 + 5e-4 i, s0 - 5e-4 i for s0 = 4.18e-5 + 0.0397 i and s0 = 1.3609e-6 + 0.258711 i | each s0: every grid point's zero (Newton tolerance 1e-9), the grid spread of Re s and Im s, or "not found" (no convergence from the start within 30 iterations, or a zero at more than 5e-3 from s0) |
| D4 | the sign of Re s | stated only if every grid point has the same sign and the Re s spread is smaller than the smallest |Re s|; otherwise "sign unresolved" |

If D1 fails, D3 is not run and D1's result is reported. A count of an l = 3 box (a box about a found zero) is optional
and is not an acceptance item.

## Addendum 1: written after suite B ran with script ec70e0f, before any real-star reading

* **Result that failed a declared bar.** B6 at (L, N) = (60, 541), `logs/planted/B1_L60_N541.log`: count +1 as declared,
  but the LU check was 9.72e-2 rad > 3e-2. The other suite-B lines of `logs/planted/` came out as declared: B1 at
  (50, 441) +1 (LU check 7.44e-3), B2 up and down 0 and 0, B3 `qsign` and B4 `ell` count 0 with exit 1.
* **Cause**, from `scripts/diag_lucheck.py` (`logs/dev/diag_lucheck_N441.log`, `_N541.log`, six contour points, six
  random permutations each): the raw matrix has a row and a column max-norm ratio of 4.5e4 (N = 441) and 7.5e4 (N = 541).
  The LU of a randomly permuted raw M has a phase that deviates from the identity-order LU by up to 9.0e-3 rad (441) and
  2.8 rad (541). The identity-order raw LU itself is within 1.1e-3 rad (441) and 7.3e-3 rad (541) of the equilibrated
  one. After positive real row and column scalings (the phase of the determinant is unchanged) the permuted deviation is
  at most 2.0e-3 rad (441) and 3.1e-3 rad (541).
* **Fix, in the instrument and not in a bar.** `det_phasor` equilibrates before the LU (script commit cb62618). The
  bars, dmax, the guard, the boxes and the resolutions are unchanged. The LU check now reports two numbers, each with
  bar 3e-2 rad: the used phase against (i) the permuted-LU phase and (ii) the unequilibrated-LU phase. (ii) checks the
  equilibration step and is coarse, because the raw LU carries about 1e-2 rad of its own noise at N = 541 (development:
  1.21e-2 rad at 12 planted points). If (ii) alone fails with (i) and the trace count met, it is reported as it stands,
  not loosened.
* **New mutation** `eqrot` (row k rotated by 0.3 k / n rad before the LU, a constant phase): the count is unchanged and
  both LU checks must fire. Development: synthetic `syn3`, count 3, LU checks 2.98 rad, exit 1.
* **Development effect with the fix**, `logs/dev/dev2_mini_L60_N541_lucheck.log`: count +1, (i) 2.16e-3 rad, (ii)
  1.21e-2 rad. Synthetic `syn3`: (i) 4.0e-9 rad, (ii) 3.2e-9 rad; `nosign` fires (i) at 3.14 rad.
* **Reruns.** Suites A and B are rerun with cb62618 into `logs/synth_r2/` (tag suffix `r2`, plus `syn3_eqrot` as an
  added mutation line that must exit 1) and `logs/planted_r2/` (same lines, `LOGSUB=planted_r2`). The `ec70e0f` logs
  stay as they are. Counts must reproduce; a difference is reported. Suite C uses `--lucheck 24` with both bars.

## Addendum 2: the l = 3 reference and the l = 3 checks, written before any l = 3 solve

Reference (from the coordinator's hc message; #6's solver at main deafeb8; the data files named there,
`phase2/nonradial/polish_zero_mini_l3_output.txt` and `scan_mini_axis_l3_output.txt`, were not opened here). Mini BS I
(eps +1, omega 0.853087, Lambda = mu = 0), polar l = 3 zeros:

* s_3a = -1.062289865e-07 + 0.133217383804 i (|D| 1e-16), polished by complex secant from the guess 0.0 + 0.1335 i at
  rtol 1e-8 and 1e-10; Re s differs between the two rtol values by 1.5e-17.
* s_3b = -8.968263267e-08 + 0.138146034155 i, from the guess 0.0 + 0.1385 i.
* s_3a is the lowest zero near the axis: an arg D scan along Re s = -1e-6 from Im s = 0.08 finds no phase step above
  0.3 rad below 0.133, and near-pi steps at 0.1335, 0.1385, 0.1405, 0.1425, 0.1435, 0.1455.

The two rtol values agree to 1.5e-17, so D1's bar of 1e-6 stands. That bar is larger than |Re s_3a| = 1.06e-7, so
agreement within 1e-6 does not fix the sign of Re s of the planted mode; the actual difference is reported with its
Re and Im parts.

Declarations (the starts are the coordinator's guesses; "converged" means |ds| < 1e-9 within 30 Newton iterations,
reported by `indep_polar501_count_ell3.py`, which lets one collocation set serve several starts):

| id | what | bar |
|---|---|---|
| D1 | `--ell 3 --case mini` from s0 = 0.1335 i, (L, N) = (50, 441) and (60, 541) | converges within 1e-6 of s_3a at both |
| D1b | the same from s0 = 0.1385 i | converges within 1e-6 of s_3b at both |
| D2 | `--mutate=ell` from s0 = 0.1335 i at (50, 441) | does not converge to within 1e-6 of s_3a. Development effect: converged to s = 5.16e-11 + 0.139131 i in 7 iterations, 5.91e-3 from s_3a (dRe +1.06e-07, dIm +5.91e-03), `logs/dev/dev_ell3_mut_ell.log` |
| D5 (supplementary) | phase count with `--ell 3` at (50, 441): B3_mini = Re [-5e-5, 5e-5] x Im [0.1322, 0.1342]; B3_empty = Re [-5e-5, 5e-5] x Im [0.1352, 0.1372] | count 1 and 0; `--mutate=qsign` on B3_mini: count differs from 1, exit 1 |

D3 and D4 stand as declared above. The starts are s0, s0 + 5e-4 i and s0 - 5e-4 i. The grid spread is taken over the
six cells for the base start s0; the other two starts are reported against it (agreement bar 1e-8). D3 runs only if
D1, D1b and D2 are met. Every cell of D3 is run, including the ones after a "not found".

## Addendum 3: results read after the declarations above

* B5 (planted trace count), `logs/dev/dev_mini_trace.log`: +1.000237 - 3.23e-04 i (bar 0.02), 528 evaluations,
  2382 s. This is the B5 record (same command line as declared). A trace count of one box costs about 40 minutes at
  N = 441.
* Suite B of record is `logs/planted_r2/` (script cb62618): B1 +1 at (50, 441) and (60, 541), B2 0 and 0, B3 and B4
  count 0 with exit 1. The two LU numbers of B1 are 6.2e-4 and 1.9e-3 rad at (50, 441), 2.2e-3 and 1.2e-2 rad at
  (60, 541).
* C1 at (50, 451): count +1, max step 0.593, max guard 0, LU checks 3.0e-9 and 4.6e-7 rad.

## Addendum 4: planted l = 3 results of record (`logs/ell3/`, script `scripts/run_ell3_planted.sh`), and the diagnostic D6

D1 and D1b fail at the declared bar of 1e-6. D2 is met. Written before any D6 or D5 run.

| id | cell (L, N) | start | converged | iterations | s | dist to ref | dRe | dIm | verdict |
|---|---|---|---|---|---|---|---|---|---|
| D1 | (50, 441) | 0.1335 i | yes | 5 | -1.0973187e-07 + 0.13326451177 i | 4.71e-5 | -3.50e-9 | +4.71e-5 | not met |
| D1 | (60, 541) | 0.1335 i | yes | 7 | +2.6085271e-08 + 0.13322323687 i | 5.85e-6 | +1.32e-7 | +5.85e-6 | not met |
| D1b | (50, 441) | 0.1385 i | yes | 6 | -1.9604918e-07 + 0.13960482990 i | 1.46e-3 | -1.06e-7 | +1.46e-3 | not met |
| D1b | (60, 541) | 0.1385 i | no (30, last step 5.7e-7) | 30 | -5.971094e-07 + 0.13864327955 i | 4.97e-4 | -5.07e-7 | +4.97e-4 | not met |
| D2 | (50, 441) | 0.1335 i | yes | 7 | +5.164846e-11 + 0.13913091166 i | 5.91e-3 | +1.06e-7 | +5.91e-3 | met (left the reference) |

Reading, as the data show it:

* The planted l = 3 zeros are not reproduced to 1e-6 at the declared cells. The first mode (s_3a) is 4.7e-5 away in
  Im s at (50, 441) and 5.9e-6 at (60, 541). The second (s_3b) is 1.5e-3 away at (50, 441) and its Newton did not
  converge at (60, 541).
* The sign of Re s of s_3a is -1.1e-7 at (50, 441) and +2.6e-8 at (60, 541); the reference has -1.06e-7. The sign
  changes between the two cells, so this solver does not fix the sign of Re s at the 1e-7 level at these cells.
* D3 and D4 do not run (rule above). The bar 1e-6 and the cells are not changed. The real l = 3 zeros of #512 are
  not read.

Diagnostic D6 (supplementary; declared here before it runs; it cannot change the D1 and D1b verdicts). Its question: is
the offset a discretization error of #501's solver, Newton noise, or a difference of formulation from #6's solver at
l = 3? One Problem serves the starts of a cell; there is no `--ref`; the table is made by `scripts/table_d6.py` from
the logs, with the references of Addendum 2.

* D6a, Newton noise: at (50, 441) and (60, 541), starts 0.1333 i, 0.1335 i, 0.1337 i and 1e-6 + 0.1334 i (all within
  near = 5e-3 of s_3a). Quantity: the largest distance between the converged zeros of the starts. Rule: below 1e-8,
  Newton noise is not the cause of the offsets; at or above 1e-7, the solver's floor is comparable to the bar.
* D6b, N scan at L = 50: N = 341, 541, 641, 741, 841, starts 0.1335 i and 0.1385 i, plus the (50, 441) cell above.
  D6c, L scan at N = 541: L = 40, 50, 70, 80, same starts, plus the (60, 541) cell above.
* Quantities: dist to s_3a and s_3b, and the distance between successive cells of a scan. Rule: if the distance to
  the reference falls with N (or L) to below 1e-6 at some cell and the successive-cell differences shrink, the offset
  is discretization error. If the successive-cell differences shrink below 1e-6 while the distance to the reference
  stays at or above 5e-6, it is a difference of formulation between the two solvers, reported as a disagreement.
  Anything else (non-monotone, unconverged) is reported as unsettled.
* D5 (supplementary, declared above) is run after D6a, with a development run of the `qsign` mutation first
  (`logs/dev/dev_ell3_qsign_B3.log`).

## Addendum 5: D5 and D6 as read, and the post-hoc runs D5b, D5c, D7 (declared here before they run)

Results (tables: `logs/ell3/D6_tables_v1.md`, made by `scripts/table_d6.py`):

* D5, counter at l = 3, (50, 441): B3_mini count +1 (max step 0.569); B3_empty count 0 (max step 0.008); LU checks
  below 7.6e-4 and 5.3e-3 rad. `--mutate=qsign` on B3_mini (`logs/dev/dev_ell3_qsign_B3.log`, then of record
  `logs/ell3/D5_B3_mini_qsign_L50_N441.log`, same result): count +1, exit 0. The declared expectation (count differs from
  1) is NOT met: at l = 3 the `qsign` mutation does not move the zero out of B3_mini.
* D6a, Newton noise: the largest distance between the converged zeros of four starts is 4.7e-10 at (50, 441) and
  1.0e-8 at (60, 541) (one start of four did not converge there, last step 3.7e-8). The first is below the declared 1e-8;
  the second sits at that limit, 100 times below the bar and 585 times below the 5.85e-6 offset. Newton noise does not
  explain the offsets of D1.
* D6b, N scan at L = 50, N = 341 to 841: Im s of s_3a stays 0.13326451 (successive differences 1e-9 to 2e-9), 4.71e-5
  from the reference at every N; s_3b stays 0.1396048, 1.46e-3 from the reference. No dependence on N.
* D6c, L scan at N = 541, s_3a: Im s = 0.1335139 (L = 40), 0.1332645 (50), 0.1332232 (60); distance to the reference
  2.96e-4, 4.71e-5, 5.85e-6. L = 70 and 80 did not converge from either start (30 iterations, last steps 1.7e-7 to
  1.3e-5, the iterates end 2e-3 to 1e-2 from the start). s_3b: Im s = 0.142008 (40), 0.139605 (50), 0.138643 (60,
  unconverged).
* Verdict under the D6 rule: the reference is not reached below 1e-6 at any cell and L = 70, 80 are unconverged, so the
  L scan is unsettled. What the data do show: the offset does not depend on N and depends strongly on L, falling by 6.3 and
  8.1 times per step in L at s_3a. The declared cells (L = 50, 60) of D1 and D1b are therefore not converged in L at
  the 1e-6 level. No extrapolation in L is made (it has no planted check).
* The L scan used N = 541 at every L, i.e. 7.7 and 6.8 points per unit length at L = 70, 80 against 9.0 at L = 60.
  D6b shows no N dependence down to 6.8 per unit at L = 50, but D7 removes the doubt.

Post-hoc runs. D5b, D5c and D7 are added after the D5 `qsign` expectation failed and the D6 rule gave "unsettled". They do
not replace those verdicts.

* D5b: `--ell 3 --mutate=ell` count on B3_mini at (50, 441), expect 1. D2 predicts the zero leaves the box (Im 0.13913
  against the box top 0.1342), so a count that is not 1. Development run `logs/dev/dev_ell3_ell_B3.log`, then of record
  `logs/ell3/D5b_B3_mini_ell_L50_N441.log`.
* D5c: Newton at l = 3 with `--mutate=qsign` from 0.1335 i at (50, 441), no reference. Quantity: its distance to the
  unmutated zero 0.13326451 (box half-widths: 5e-5 in Re, 1e-3 in Im). It says why the count did not move.
* D7: L ladder at N = 9L + 1: L = 70, 80, 90 (N = 631, 721, 811), starts 0.1335 i, 0.1385 i, 0.133223 i and
  0.1386 i, one Problem per cell. Quantities: converged or not (last step < 1e-9 within 30 iterations), distance to
  s_3a and s_3b, step to the zero of the previous L (L = 60 values of D6a and D1b). Rules: if s_3a converges at L = 70,
  80, 90 with shrinking steps and its distance to the reference falls below 1e-6, the L truncation explains the D1
  failure. If the steps fall below 1e-6 while the distance stays at or above 5e-6, the two solvers disagree at l = 3.
  A cell where no start converges is reported "not found" and the ladder is unsettled beyond it. The D1 and D1b
  verdicts do not change in any case, and D3 does not run on the strength of D7.

* D8 (post hoc, declared before it runs; after the D7 results in `logs/ell3/D7_*.log` were read): why does Newton not converge at L >= 70?
  `scripts/diag_cond.py` at s = 0.1332 i (near s_3a, not on it) for (L, N = 9L + 1), L = 40, 50, 60, 70, 80, 90, l = 3
  mini boson star. Quantities, per cell: the raw M and the equilibrated M (`equilibrate` of the counter): sigma_n / sigma_1
  and sigma_(n-1) / sigma_1; and rd = |Mp(h) z - Mp(100 h) z| / |Mp(100 h) z|, where Mp is the central difference
  Newton uses (h = 1e-6 max(|s|, 1e-3)) and z the smallest right singular vector of the raw M. Reading rules, fixed
  now: the bordered system of `solve` is as conditioned as sigma_1 / sigma_(n-1) of M, so "conditioning stalls Newton
  at L >= 70" is supported if raw sigma_(n-1) / sigma_1 < 1e-12 at L = 70, 80, 90 and >= 1e-12 at L = 50 and 60. A
  derivative error below 100 % only slows Newton, so "finite-difference noise stalls Newton" is supported if
  rd >= 0.3 at L = 70, 80, 90 and rd < 0.01 at L = 50. If neither holds the cause is reported as not established. The
  run does not change D1, D1b or D7 verdicts.

## Addendum 6: results read after Addendum 5, and the verdicts

Read after the runs finished. Nothing in A to D (bars, boxes, dmax, the guard, resolutions) was changed after a real
reading. Tables: `logs/ell3/D6_tables.md` (D6a to D6c and D7, made by `scripts/table_d6.py`), `logs/ell3/D8_cond.log`.

* D6b, s_3b, as read after the fact: at N = 641 the s_3b run did not converge (30 iterations, last step 1.2e-8) and at
  N = 741 it converged after 28 iterations; the five values agree within 1.2e-8 (Im s 0.139604830 to 0.139604835). The
  statement "no dependence on N" holds at that level, with slow Newton at s_3b.
* D5b: `--ell 3 --mutate=ell` on B3_mini at (50, 441): count 0, max step 0.003, exit 1. Met (post hoc).
* D5c: `--ell 3 --mutate=qsign` from 0.1335 i at (50, 441) converges (5 iterations) to 9.506988e-08 + 0.13325522i. The
  unmutated zero is -1.0973187e-07 + 0.13326451177i, so the mutation moves it by 9.3e-6, well inside B3_mini (half-widths
  5e-5 in Re, 1e-3 in Im). This is why the D5 `qsign` count stays +1: the term `qsign` flips has little weight at
  l = 3 for this mode. A stronger l = 3 check of the sign would need a mutation that moves the zero by more than the
  box.
* D7, L ladder at N = 9L + 1, four starts per cell: no start converged at L = 70, 80, 90 (30 iterations each). Last
  iterates for s_3a: 1.05e-3 (L = 70), 4.0e-4 (80), 4.0e-5 (90) from the reference; for s_3b 4.6e-3, 2.7e-3, 1.0e-3.
  These are last iterates of unconverged Newton runs, not zeros. The two starts of one reference ended within 5.1e-7 to
  2.9e-6 of each other for s_3a and 9.6e-7 to 2.8e-5 for s_3b, at least 14 times below their distance to the reference
  in every cell, so the stall is reproducible, not random. Under the declared rules: "not found" at L >=
  70, ladder unsettled. No D1 or D1b verdict changes and D3 does not run on D7's strength.
* D8, `logs/ell3/D8_cond.log`, s = 0.1332 i:

  | L | N | raw sigma_(n-1)/sigma_1 | equilibrated sigma_(n-1)/sigma_1 | rd |
  |---|---|---|---|---|
  | 40 | 361 | 7.17e-11 | 6.45e-6 | 1.2e-7 |
  | 50 | 451 | 1.82e-11 | 3.79e-6 | 1.2e-7 |
  | 60 | 541 | 5.54e-12 | 2.49e-6 | 1.2e-7 |
  | 70 | 631 | 1.91e-13 | 4.51e-7 | 1.2e-7 |
  | 80 | 721 | 9.62e-15 | 1.79e-7 | 1.2e-7 |
  | 90 | 811 | 1.58e-15 | 3.17e-8 | 1.2e-7 |

  The conditioning rule (raw ratio below 1e-12 at L = 70, 80, 90 and at or above 1e-12 at L = 50, 60) is met, so
  "conditioning stalls Newton at L >= 70" is supported. The finite-difference rule is not (rd = 1.2e-7 at every L, far
  below 0.3). The threshold 1e-12 was fixed after D7 was read, so the support is consistent with D7, not a blind
  prediction. The equilibrated ratio is 4.5e-7 to 3.2e-8 at L >= 70: a Newton step on the equilibrated bordered system
  is the untested remedy.

Verdicts (what ran, what each bar said, what was read):

| id | bar | result | verdict |
|---|---|---|---|
| A | suite A lines as declared | all lines as declared (`logs/synth_r2`) | met |
| B1 | mini-star mode counts +1 in B_mini at (50, 441), (60, 541) | +1.000000 at both | met |
| B2 | boxes without a zero count 0 | 0 and 0 | met |
| B3 | `qsign` moves or removes the count | count 0, exit 1 | met |
| B4 | `ell` moves or removes the count | count 0, exit 1 | met |
| B5 | trace count +1 within 0.02 | +1.000237 - 3.23e-4 i | met |
| C1 | B_130 count 1 at both resolutions | +1 at (50, 451) and (60, 541) | met |
| C2 | B_110 count 1 at both resolutions | +1 at (50, 451) and (60, 541) | met |
| C3 | #501's Newton zero inside the box, 4 cells | inside at all four | met |
| C4 | trace count 1 within 0.02 | B_130: +1.000000 - 1.3e-9 i (2430 s); B_110: +1.000000 + 2.1e-11 i (2195 s) | met |
| D1 | l = 3 mode of #6 within 1e-6 at (50, 441), (60, 541) | 4.71e-5 and 5.85e-6 | NOT met |
| D1b | same for the second mode | 1.46e-3, and 4.97e-4 unconverged | NOT met |
| D2 | `ell` mutation does not reach the reference | 5.9e-3 off | met |
| D3, D4 | real l = 3 at T10 | not run (D1 failed, as declared) | not run |
| D5 | B3_mini +1, B3_empty 0, `qsign` differs from 1 | +1, 0, +1 | `qsign` NOT met |
| D5b | `ell` count differs from 1 (post hoc) | 0, exit 1 | met |
| D6 | L scan settles the offset | reference not reached at any L, L >= 70 unconverged | unsettled |
| D7 | L ladder at N = 9L + 1 | not found at L = 70, 80, 90 | unsettled |
| D8 | conditioning rule / finite-difference rule | supported / not supported | as stated |

What is established at l = 2: the box counts at both stars are +1 at two resolutions with a step bar both half steps
below 0.6, so each box holds one zero of #501's determinant, and #501's Newton zero is that zero. What is not
established: that the l = 3 reading of #501's solver agrees with #6's. At the declared cells it differs by 5.9e-6 to
1.5e-3, the offset depends on L and not on N, and the solver does not converge at L >= 70 because of the conditioning
of the raw matrix. The real l = 3 zeros at alpha_0 = 1.30 are not reported found or not found: D3 did not run.

## Layout

```
I528-rpi5/
  README.md
  scripts/   run_synth.sh (suite A), run_planted.sh (suite B), run_count.sh (one count, log never overwritten),
             run_c3.sh (C3), run_ell3.sh, run_ell3_planted.sh (D1, D1b, D2), run_ell3_diag.sh (D5, D6, D7),
             diag_lucheck.py (LU-phase noise diagnostic), diag_cond.py (D8), table_d6.py (D6 and D7 tables),
             graph_l3_offset.py + data_graphs.py (graph)
  graph/         l3_offset_vs_L.svg: l = 3 offset from #6's value against L, and the conditioning against L
  logs/dev/      development runs (planted and synthetic)
  logs/synth/    suite A run with ec70e0f;  logs/synth_r2/  suite A of record (cb62618)
  logs/planted/  suite B run with ec70e0f;  logs/planted_r2/  suite B of record (cb62618)
  logs/real/     suite C of record
  logs/ell3/     suite D of record (D1, D1b, D2, D5, D5b, D5c, D6, D7, D8) and the D6/D7 tables
```

## Development runs (before this file was final; none read a real-star count)

All at the planted mini boson star (L = 50, N = 441) or synthetic, with the script of branch commit ec70e0f or the
working-tree version just before it.

* `dev_mini_L50_N441`: B_mini, count +1.000000, 84 points, max step 0.425, 91 s.
* `dev_mini_empty_up`, `dev_mini_empty_dn`: count 0, max step 0.014 and 0.006.
* `dev_mini_qsign`: count 0, exit 1. `dev_mini_ell`: count 0, exit 1, max step 0.004.
* `dev_mini_lucheck`: count +1, LU check 7.44e-3 rad at 12 points (draft bar 1e-3 failed; see above).
* `dev_mini_trace`: trace count on B_mini, running when this file was written.
* `syn*` without suffix: the first synthetic runs, before the acceptance rule (both half steps <= dmax and the guard) was
  introduced. `syn*_v2`: the second version. In v2 the names `syn_in1e-9_v2` and `syn_out1e-9_v2` are swapped:
  `syn_out1e-9_v2` is the zero 1e-9 inside (count 2) and `syn_in1e-9_v2` the zero 1e-9 outside (count 1); the script
  has the right names from v3 on. `syn*_v3`: the suite with lucheck and nosign; all lines as declared.
* Synthetic trace runs of the development session were interactive, not logged: syn3 gave 2.994887 (zero 1e-5 from an
  edge), syn2close 2.000000, syn0 0.000000, syn_out1e-9 1.499869 (the declared limit, A5), tsign -2.000000, tcoarse
  0.573726. Suite A repeats them as logged lines.
