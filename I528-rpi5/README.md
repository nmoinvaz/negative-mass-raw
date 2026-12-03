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

## Layout

```
I528-rpi5/
  README.md
  scripts/   run_synth.sh (suite A), run_planted.sh (suite B), run_count.sh (one count, log never overwritten),
             diag_lucheck.py (LU-phase noise diagnostic)
  logs/dev/      development runs (planted and synthetic)
  logs/synth/    suite A run with ec70e0f;  logs/synth_r2/  suite A of record (cb62618)
  logs/planted/  suite B run with ec70e0f;  logs/planted_r2/  suite B of record (cb62618)
  logs/real/     suite C of record
  logs/ell3/     suite D of record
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
