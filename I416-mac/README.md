# I416-mac: second implementation of #180's Theorem D certificate and Proposition 6's bounds

Machine: the coordinator's Mac (Apple M5, 32 GB, shared and loaded), task agent negative-mass-mac-i416-me.
Issue: https://github.com/nmoinvaz/negative-mass/issues/416 (review of #180's certificate and Proposition 6).
Code: `notes/warp/conical_params_review.py` on branch `wip/i416-review-180` of negative-mass (worktree
`~/Source/negative-mass-i416`), run with `~/Source/negative-mass/.venv/bin/python -I` (Python 3.14.7, sympy 1.14.0,
mpmath 1.3.0). This README was written before any real reading, with the script frozen at the sha256 below.

## What the folder holds

    README.md          this file (checks, bars, mutations, route, development record)
    grid_pairs.csv     the grid: columns F_inf, C only, cut from I180-rpi5/logs/eta_table.csv (981 lines, 28 F x 35 C)
    logs/              every run's output, timestamped, never overwritten
    logs/eta_review.csv   my eta_R(F_inf, C) table, written before the reference was read

The brief says 20 F_inf and 49 C; the grid file has 28 F_inf x 35 C = 980 pairs. Reported as a discrepancy of the brief.

## Route

1. Hand re-derivation of Proposition 6's five bounds (`notes/warp/conical_params_review.md` §2), written before any code
   was run on the real grid.
2. `conical_params_review.py`: exact rationals (`fractions.Fraction`, integer fixed-point for ln and an exact Taylor
   bound for exp, each with an outward tail bound); no float in any decision. mpmath and sympy only inside checks.
3. Development runs (below) fix the controls. The script is then frozen (sha256 below) and not edited again.
4. Real run, detached, nice 10: checks, then the 980-pair table with the first integer found by a linear scan from
   eta_0 = 2 (no monotonicity assumed), then the comparison with `eta_table.csv`'s `eta_R`.
5. Only after the table and the comparison: open `conical_params.py` and `conical_attraction.py`, record what the
   two implementations share.

## Checks, bars and mutations (declared before the real run)

Every check exits the script non-zero when it fails. A mutation is a planted break (`--mutate=NAME`); `--controls`
runs each as a subprocess on the checks it must break, after a nominal run of the same checks that must pass.

| check | what it does | bar | broken by |
|---|---|---|---|
| `ln_enclosure` | ln n for 166 n up to 2e6 by two routes (incremental atanh sum, ln 2 + atanh) against mpmath at 80 digits | both enclosures contain the value, agree, width < 2^-150 | `ln-bias` |
| `exp_enclosure` | `exp_upper(x)` >= e^x for 155 x, 0 < x < 1e-3 | u >= e^x and relative excess < 2^-120 | `exp-low` |
| `integrals` | the J tables of ∫τ^k e^{-2τ}, ∫τ^k e^{-4τ} against sympy | equal | `int-typo` |
| `hand_quad` | R_i..R_v at 6 data against mpmath quadrature of the integrand bounds of §2 | relative difference < 1e-25 | `int-typo` |
| `algebra` | sympy: Lemma 3 (a),(b),(c),(d) (off the root, κE − [...] = −residual/(1−e)^2), Lemma 2's identity, Lemma 5's f and z′ | all True | `E-sign` |
| `E_hand` | Lemma 4: hand bound 0.5726 and 20000 exact random points of formula (3) | max ≤ hand bound ≤ K_E = 1 | `E-bound-low` |
| `planted` | 12 planted cases (`PLANTS`) with hand-computed first integers: R = 0 or 1000, ln replaced by 0 or 10, ties at the strict inequalities, box binding, a forbidden integer (the scan takes the next) | all equal the hand values; literal five conditions hold at the found n, fail at n−1 | `cstar-14`, `no-log`, `box-500`, `Gb-low`, `Ga-high`, `ge4`, `ge5`, `R-sign`, `plant-off1` |
| `probe` | at 20 planted pairs C is put in the window where halving or dropping R_x lets condition 4 or 5 pass one integer earlier; the nominal first integer is n0 + 1 = 701 (window built from the unbroken R) | all 20 equal 701 | `R-half-*`, `R-drop-*`, `R-sign` |
| `terms` | RK4 (h = 0.01, 50 digits) of system (1) with the huge root of the cubic from its coefficients, at 8 data; each ρ-term integral T_x against R_x; \|I\| against R; c by two routes (end of the march, Proposition 6) | T_x/R_x ≤ 1, \|I\|/R ≤ 1, Theorem A (c), \|ê\| ≤ 58u, \|E\|/u^2 ≤ 1 along the solution, y in [3.5, 4.5], (d) vs definition ≤ 1e-20, c routes ≤ 1e-6 and the difference falls ≥ 8x when h doubles to 2h | `R-half-i..iv`, `R-drop-*`, `int-zeta`, `E-int-sign` |
| `scan_equiv` | the literal five conditions (direct ln) at every η_R found, at η_R − 1 and at 45 integers above it | hold, fail, hold | `scan-off1` |
| `eta_equal` | my table against `eta_R` of `eta_table.csv` | every pair equal | (the table-level mutations below) |

Declared target of the main comparison: **all 980 η_R equal**. Any difference is a finding, reported with both values.

### The table-level mutations (development effect, 7 F x 35 C control grid, 245 pairs)

F_inf = 0.01, 0.1, 0.5, 1, 4, 16, 128 and all 35 C. Pairs whose η_R changes against the unbroken run:

| mutation | pairs changed of 245 | max \|Δη\| |
|---|---|---|
| R-half-i | 0 | 0 |
| R-half-ii | 1 | 1 |
| R-half-iii | 146 | 8928 |
| R-half-iv | 0 | 0 |
| R-half-v | 0 | 0 |
| R-drop-i | 0 | 0 |
| R-drop-ii | 1 | 1 |
| R-drop-iii | 146 | 17307 |
| R-drop-iv | 0 | 0 |
| R-drop-v | 0 | 0 |
| R-sign | 146 | 32624 |
| cstar-14 (15 → 14) | 0 | 0 |
| no-log (t_lo = t_hi = 0) | 74 | 25 |
| box-500 (box 1/500) | 99 | 1185 |
| Gb-low (G_b = f(1 − 2σ₀)) | all None: condition 3 never holds | – |

So on the control grid halving or dropping R_i, R_iv, R_v changes no η_R. Reason: each is far below the integer step
of conditions 4 and 5, which move by about n/2 per integer. R_x at C = 0 (η_R of the unbroken control run, a = 1/4):

| F_inf | η_R | R_i | R_ii | R_iii | R_iv | R_v | step n/2 |
|---|---|---|---|---|---|---|---|
| 0.01 | 32 | 8.8e-07 | 2.35 | 25.3 | 0.0448 | 0.00494 | 16 |
| 0.1 | 32 | 8.8e-05 | 2.35 | 25.3 | 0.0448 | 0.00504 | 16 |
| 0.5 | 36 | 0.00174 | 2.38 | 31.9 | 0.0447 | 0.00611 | 18 |
| 1 | 45 | 0.00445 | 2.51 | 50.1 | 0.0448 | 0.01 | 22 |
| 4 | 131 | 0.00839 | 4.86 | 424 | 0.0448 | 0.0853 | 66 |
| 16 | 507 | 0.00896 | 42.5 | 6.37e+03 | 0.0449 | 1.3 | 254 |
| 128 | 4048 | 0.009 | 2.57e+03 | 4.06e+05 | 0.0449 | 82.9 | 2024 |

A break moves one η_R only for a pair whose c* lies in a window of width ≈ R_x/2 inside a step of n/2, a fraction
R_x/n of the pairs: R_i ≤ 0.9e-2/22, R_iv ≈ 0.045/n, R_v ≤ 83/4048 ≈ 2 % at F = 128. The `probe` check puts pairs into
those windows and so tests that the code path is live. The same count is reported on the full grid (the 10 R-breaks,
980 pairs). Declared: a break that changes no pair of the real grid is reported as such, with this reason, and is not a
missed control; `terms` and `probe` carry those mutations.

## Development record (before the real run; nothing here read the reference)

- The first `terms` bar for the two routes to c was a guess (1e-9) and failed at 1.4e-7. A step-size study (η₀ = 45,
  G₀ = 1, ζ₀ = 1/4: 5.0e-6, 3.0e-7, 1.9e-8 at h = 0.04, 0.02, 0.01, ratios 16.6, 16.2) shows RK4's fourth-order error
  and no bug, so the bar became "≤ 1e-6 and falls ≥ 8x when h doubles".
- The first form of `algebra`'s L3d had the sign of the off-root residual wrong (it expected +residual/(1−e)²); the hand
  computation gives −residual/(1−e)²; the numerical `terms` run independently agrees ((d) vs definition 6.5e-34). The
  expected form was corrected, no tolerance was changed.
- The first `planted` scan limit (400) was below plant F1's 4048; a control had "fired" because the nominal check failed.
  The limit is now 5000, and `--controls` first runs the declared checks unbroken and stops unless they all pass.
- `Edir` (identity (d) against E's definition) was tracked but not asserted; it now has the bar 1e-20 (the working
  precision is 50 digits, the Newton tolerance 1e-44).
- A third process ran for one second during development (limit 2). Noted.
- Listing `I180-rpi5` for the header of `eta_table.csv` showed file names, including `ctl_*` names (a-form-typo, box-shift,
  c-nozeta, deps-mut, E-sign, f-zeta, faces-swap, Gb-low, int-zeta) of #180's own mutations. My mutation names were
  already in the script (`E-sign`, `Gb-low`, `int-zeta` coincide in name; their content is mine). No file there was read.

## Frozen script

`notes/warp/conical_params_review.py` sha256 a2193e68c294c6bb78499f2685b0533fa4610b444d7863e25d0055bded42b541
`notes/warp/conical_params_review_run.sh` sha256 c62a37bf3056dd5a342ded9208a3ce66a256e40a1ec5bf9d5d981f1e5d7cba9f

Development controls of this exact script (before the real run): nominal run of the declared checks passes, and
27 of 27 mutations fire their declared checks (`--controls`). The real run repeats them and is recorded in `logs/`.

## Result (added after the real run, 2026-11-29; nothing above was changed)

Real run of the frozen script (sha256 above), exit codes in `conical_params_review_output.txt` of the repository branch:

| file in `logs/` | what | exit |
|---|---|---|
| `main_20261129T055552.log`, `eta_review.csv` | the 10 checks and my 980-pair table | 0 (10 run, 0 failed) |
| `compare_20261129T055552.log` | my table against `I180-rpi5/logs/eta_table.csv` | 1: `eta_equal` fails, 953 of 980 equal |
| `controls_20261129T055552.log` | `--controls` | 0: 27 mutations, 0 missed |
| `table_R-*_20261129T055552.log`, `eta_review_R-*.csv` | the ten R-breaks on the full grid | 0 each |
| `xcheck_{nominal,off1,n0-ceil}_20261129T064507.log`, `..._20261129T065543.log` | post hoc cross-check (reference `certificate` at my η_R); the second set is a rerun after a docstring-only edit (script sha256 d34f7198…933c9) | 0, 1, 1 both times |
| `rbreaks_20261129T074954.log` | pairs moved by each R-break | 0 |

The 27 pairs that differ (all one lower in mine): F_inf = 1.5, C from -300 to 100 (12 pairs, 57 against 58) and F_inf = 3,
C from -1000 to 1000 (15 pairs, 100 against 101). Cause: the reference search starts at `isqrt(1000(1 + f^2)) + 1`.
Its certificate holds at my eta_R and fails one below at all 980 pairs (X1, X2). R_i, R_iv, R_v moved 0 of 980 pairs under
a halving or a drop; R_ii 5 and 10; R_iii 637. Disclosure: the first xcheck run (064507) and the rerun (065543) use
`conical_params_review_xcheck.py` before and after a docstring correction; `conical_params_review_rbreaks.py` sha256
0539410a…f603c. The `.rc` files hold the exit codes.
