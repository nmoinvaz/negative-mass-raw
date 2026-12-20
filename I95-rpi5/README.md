# I95-rpi5: run logs of notes/warp/tanh_sector_bound.py, the sector bound on the leading |mu| of T1 (#95)

Machine: rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores, shared with choptuik-large-d), one process at a time, `nice -n 10`,
`OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/95
Checkout: `~/Source/negative-mass-i95`, branch `wip/i95-sector-bound`, from origin/main 0931d2b.
Python: `~/Source/negative-mass-venv314/bin/python` (3.14.10, numpy, scipy, sympy 1.14.0, mpmath).

Written 2026-12-19, before the first run of the script of record. Scratch numbers that shaped the design (a 2 000 000 point
grid for A = max r|f'|, and beta against three stored values) were computed in a throwaway session and are not results.
Every command runs from the repository root of the checkout.

## What is run

    python notes/warp/tanh_sector_bound.py                       exit 0 iff every check passes
    python notes/warp/tanh_sector_bound.py --mutate=<name>       one process per mutation, exit 1
    python notes/warp/tanh_sector_bound.py --controls            runs every mutation, exit 0 iff each fails exactly as predicted

The bound under test: for every eigenvalue mu of S^-1 M in the sector J_z = m (so every eigenvalue of T1 there, up to sign)

    |mu| <= beta(m) = min( 1/(sqrt(3) v_c), A / (4 (|m| - 1/2)) ),   A = max_r r|f'(r)|,   |m| >= 3/2 for the second term.

Inputs read from the repository, not retyped: the leading |mu| v_c of every sector in `tanh_spectrum_output.txt` (sigma R
= 2, 4, m = 1/2 to 21/2), `tanh_spectrum_thin_output.txt` (8, 16, same m), `tanh_spectrum_check_high_m_output.txt`
(#120, 2 and 4, m = 23/2 to 41/2) and `tanh_spectrum_highm_output.txt` (#125, four sectors again), and the v_c in their headers.

## Checks and pass criteria, written before the run

| check | what it asserts | pass criterion |
|---|---|---|
| `sym_derivative` | f' = sigma (sech^2 sigma(r+R) - sech^2 sigma(r-R)) / (2 tanh sigma R) | sympy: difference simplifies to 0 |
| `sym_pauli` | (sigma.xi)^dagger (sigma.xi) = |xi|^2 I, so ‖S psi‖ = ‖grad psi‖ | sympy: 0 |
| `sym_jz_commutes` | [J_z, sigma.grad] = 0 on a generic spinor | sympy: 0 |
| `sym_orbital` | J_z = m puts orbital numbers m - 1/2 and m + 1/2 on the two components | sympy: both solve |
| `sym_lagrange` | (x^2+y^2)(|a|^2+|b|^2) - |x b - y a|^2 = |x a + y b|^2, complex a, b | sympy: 0 |
| `sym_trig` | 1/4 - sin^2 cos^2 = cos^2(2 theta)/4, and sin^2 cos^2 = 1/4 at pi/4 | sympy: 0 |
| `sym_tau_rho` | tau_1^2 rho^2 = f'^2 r^2 cos^2 sin^2 | sympy: 0 |
| `cert_A_<sR>` | A enclosed by mpmath.iv branch and bound, tail r > 6 bounded | width (A_hi - A_lo)/A_lo <= 1e-6, A_lo >= grid max of 4e5 points, tail < A_lo |
| `vc_<sR>` | v_c = 2 sqrt(S) / (pi int |f'|^3 r^2)^(1/3) by mpmath.quad (30 digits) against scipy.quad | the two agree to 1e-10 relative and the file's v_c to 2e-6 relative |
| `pointwise_<sR>` | max over an (r, theta) grid of tau_1^2 rho^2 is at most A_hi^2/4 and at least A_lo^2/4 (1 - 1e-6) | both |
| `hardy_planted_<m>` | planted extremal trial psi = (u e^{i l phi}, 0), u = exp(-(ln rho + 16)^2/32) exp(-z^2/2), l = 1, 2, 10 and its mirror (m = -3/2): grad energy / ((|m|-1/2)^2 int |psi|^2/rho^2) lies in [1, 1 + 1/(32 l^2) + 1e-6] | both bounds, by numerical quadrature in t = ln rho and the exact z integrals |
| `parse_counts` | rows read: 22 + 22 + 20 + 8, distinct (sigma R, m) 21, 21, 11, 11 | exact |
| `data_<sR>` | beta(m) v_c >= max(A, B) stored leading |mu| v_c for every sector of that sigma R, with A_hi and the file's v_c | every margin > 1 |
| `m0_<sR>` | m0 = smallest half-integer above m* = 1/2 + (A_hi/4) v_c / line, with beta(m0) v_c < line <= beta(m0 - 1) v_c | both, for lines 0.0830, 0.0969, 0.1045, 0.1128 |
| `closure_<sR>` (2, 4) | m0 <= 41/2, the acceptance of the issue | m0 <= 20.5 |

## Predictions for the mutations, written before the run

Pass criterion: the run exits 1 and the checks that FAIL are exactly the named ones. The unmutated run exits 0.
Scratch numbers behind these predictions: stored/beta at m = 21/2 is 0.81, 0.75, 0.66, 0.52 for sigma R = 2, 4, 8, 16 and
about 0.89, 0.86 at m = 41/2 for 2 and 4.

| mutation | what it breaks | checks that must fail, and no others |
|---|---|---|
| `half` | beta x 0.5 (the issue's required control) | `data_2`, `data_4`, `data_8`, `data_16` (the last at m = 21/2, 0.52 > 0.5) |
| `shift` | the centrifugal constant (|m| + 1/2) in place of (|m| - 1/2) | `hardy_planted_1.5`, `hardy_planted_2.5`, `hardy_planted_10.5`, `hardy_planted_-1.5`; silent on the stored data, since the stored ratio stays under 0.94 |
| `sin8` | sup cos^2 sin^2 = 1/8 in place of 1/4 | `sym_trig`, `pointwise_2`, `pointwise_4`, `pointwise_8`, `pointwise_16`, `data_2`, `data_4` (0.81 x sqrt 2 > 1 at m = 21/2) |
| `vc` | the recomputed v_c scaled by 0.6 | `vc_2`, `vc_4`, `vc_8`, `vc_16` only (the data check uses the file's v_c) |
| `m0down` | m0 rounded down to a half-integer, not up | `m0_2`, `m0_4`, `m0_8`, `m0_16` |
| `bump` | the stored leading value of (sigma R = 2, m = 41/2) times 1.3 | `data_2` only (0.0597 against beta v_c = 0.0513) |
| `dropdata` | the row (sigma R = 16, m = 21/2) not read | `parse_counts` only |
| `Acoarse` | A enclosed to width 0.25 only | `cert_A_2`, `cert_A_4`, `cert_A_8`, `cert_A_16` only (A_hi larger keeps `data_*` true) |

A mutation that fires a check not on its list, or fails to fire one that is, is reported as a discrepancy and not
adjusted away.

## Added after the first run of record, before its rerun

The first run of record passed 34 of 34 and all eight mutations failed. The mean-value enclosure of A uses a hand-derived
g' (through d/dx sech^2 x = -2 sech^2 x tanh x), and no check tested that formula on its own. One check is added,
`sym_dsech2` (sympy: d/dx sech^2 x + 2 sech^2 x (e^(2x) - 1)/(e^(2x) + 1) = 0), and one mutation, written here before it was run:

| mutation | what it breaks | checks that must fail |
|---|---|---|
| `gprime` | the sign of d/dx sech^2 in the enclosure and in `sym_dsech2` | `sym_dsech2`; `cert_A_*` may also fire, and if it does that is reported as a discrepancy against this row |

## Result of the first run of record (a05d7fa)

`shift` failed the four `hardy_planted` checks and also the four `m0` checks: m* uses the unshifted constant while
beta(m0 - 1) uses the shifted one, so beta(m0 - 1) v_c < line. The declared set was incomplete, not wrong about the
planted checks. The script's set for `shift` was extended to all eight after the run, and this section keeps the declared
set above as it was written.

`gprime` failed `sym_dsech2` and also the four `cert_A` checks: the wrong g' makes the branch and bound exceed its cap of
5000 boxes, so A has no finite upper bound and the run stops after the `cert_A` checks. The row above allowed that, and the
script's set for `gprime` lists all five.

## Files

Run of record, from the repository root on rpi5-ubuntu at nice 10 (branch wip/i95-sector-bound):

| file | what it holds |
|---|---|
| `output_of_record_0fa755e.txt` | the unmutated run (35 of 35 checks, exit 0) and `--controls` (9 of 9 mutations as declared, exit 0), script at e3978f3. Same bytes as `notes/warp/tanh_sector_bound_output.txt` at 0fa755e |
| `output_first_record_a05d7fa.txt` | the first run of record (34 of 34, 8 mutations), before `sym_dsech2` and `gprime`; its `shift` row differs from the declared set |

Development logs in `dev/`, kept as they were written, none of them a result:

| file | what it holds |
|---|---|
| `dev/run1_valueerror.txt` | first full run, stopped by `float()` of an `mpmath.iv` interval (ValueError) |
| `dev/run2_34of34.txt` | a full run after the `endpoint()` fix, 34 of 34 |
| `dev/tA.py`, `dev/tA.out` | times of `part_A` and `part_hardy`; the output shows the first `cert_A` rule (lower end at least the grid maximum) failing at sigma R = 2 and 16, which led to the containment rule |
| `dev/controls1_partial.txt` | an early `--controls` run, exit 1, with `shift` failing against its declared set (the discrepancy of the section above) |
| `dev/t1_sympy_scratch.py` | sympy scratch for f' and for [J_z, S] = 0 before they became checks |
