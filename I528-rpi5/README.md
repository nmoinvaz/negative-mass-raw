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
| B5 | `--trace` on B_mini at (50, 441) | count 1 within 0.02, exit 0 | run in progress (unit `nm-i528-dev-trace`) |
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

## Layout

```
I528-rpi5/
  README.md
  scripts/   run_synth.sh (suite A), run_count.sh (one count, log never overwritten)
  logs/dev/      development runs (planted and synthetic)
  logs/synth/    suite A of record
  logs/planted/  suite B of record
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
