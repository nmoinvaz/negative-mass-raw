# I170-rpi5: logs of notes/warp/planar_equal_limits.py (equal limits for closure-passing planar shifts)

Machine rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores, shared with choptuik-large-d), one process, one thread, nice 10.
Issue: https://github.com/nmoinvaz/negative-mass/issues/170. Branch `wip/i170-planar-equal-limits`, worktree
`~/Source/negative-mass-i170` (main d61238c). Python `~/Source/negative-mass-venv314/bin/python` (3.14.10, numpy 2.5.4,
scipy 1.18.1, sympy 1.14.0, mpmath 1.3.0). Written 2026-11-28, before the first run of record. Stop condition: a check
run not finished after 1 h of wall time, or the full run with controls not finished after 3 h, is stopped and reported.
Memory is reported, never a stop condition.

## Question

#161 (`planar_closure.md` section 3) showed that closure-passing planar shifts exist with a Painleve-Gullstrand (PG)
chart when H' J' >= 0 (Theorem E), and that then b_+ - b_- = -L' != 0 once the lump is crossed. Section 4 left open
whether a closure-passing metric g2 = -2 exp(2 H(p) J(q)) dp dq with H' or J' of both signs has a PG chart
-dt^2 + (dx + b dt)^2 with b_+ = b_- at every t of an interval, i.e. a planar bubble that passes closure. (a) Under what
conditions on H, J do the normal geodesics of a spacelike line not focus (A > 0), so that the chart is global? (b) Can
the integral of K dx vanish on every slice of an interval?

Acceptance (each can fail): (1) planted: Theorem E's K >= 0 example gives L' > 0 after the lump and reproduces
L'(10) = 2 H1 J1 = 4.5 for h = j = 3/2, through the same code; (2) either a chart with L' = 0 on an interval, verified
below a tolerance fixed here, or a proof that none exists with hypotheses named; (3) if A reaches 0 for some data, the
focusing time against a closed-form bound; (4) a `--mutate=` for every check with its effect computed before it is
declared.

## What was explored before this README (not of record)

Development runs of the same script and of scratch scripts, logs in this folder under `dev/`. They gave: the planted
Theorem E value (L'(10) - 4.5 = 3.6e-14); the identities of the next section on K of both signs; a first live-interval
data set with lobe spacing 1.5 whose window had a dead dip (changed to spacing 1.0, window c in (6.6, 8.4)); a
P2 tolerance of 1e-6 that failed because the fourth-order stencil truncates (3.8e-4, 2.4e-5, 1.5e-6 at delta = 0.01,
0.005, 0.0025: redesigned to 1e-5 at the finest delta plus an order check); a P5 cancellation test that failed at 6e-10
on 64 panels (now 256 panels, relative 1e-16); a correction basis of wide bumps that needed an amplitude 0.66 eps and
stalled at 1.5e-8 (now 44 bumps of width 0.2, amplitude 0.05 eps); and a P7 verification at 48 against 96 panels whose
spread was 2.8e-9 (now 96 against 144, 8.7e-12). Controls were run once each to compute their effects, listed below.
Everything below is fixed before the first run of record and is not changed after it, except by a dated amendment
written before the run it concerns. Thresholds were chosen from error estimates and from these development runs of the
same code, and the changes above are the ones made after seeing development values.

## Notation and facts used (by hand; the checks test them)

sigma = H(p) J(q), g2 = -2 e^{2 sigma} dp dq, K = 2 H' J' e^{-2 sigma} (R = K g2, closure holds for every H, J).
H = J = 0 on (-inf, 0], H' and J' of compact support. S0 = {p + q = -2}: p = -1 - s/sqrt2, q = -1 + s/sqrt2 on S0,
sigma = 0 near S0. The unit normal geodesics have proper time tau = t and Jacobi field A (A_tt = K A, A(0) = 1,
A_t(0) = 0). With w = 1/pdot: pdot = 1/w, qdot = w e^{-2 sigma}/2, wdot = 2 H'(p) J(q), w(0) = sqrt2, and
A = -p_s w (the printed `planar_closure.md` section 3 has A = p_s/pdot and a Jacobian -A e^{-2 sigma}; both signs are
reversed in the orientation p_s < 0 used there; P2 tests A = -p_s/pdot). L(t) = int A ds, L' = int A_t ds = b_- - b_+,
L'' = int K A ds = int K dx. Equal limits on an interval means L' = 0 on it. c = p + q = sqrt2 t - 2 on the flat part.

- F1 (proved). w = sqrt2 exp(2 int H'(p) J(q(p)) dp) > 0, so pdot, qdot > 0 for all tau. Late time: A_t(infinity, s) =
  2 Phi'(s), Phi(s) = int H'(p) J(q_s(p)) dp, Phi(-inf) = 0, Phi(+inf) = DH DJ (DH = H(+inf), DJ = J(+inf)). So
  int A_t(infinity, s) ds = 2 DH DJ. (P3.)
- F2 (proved). If A > 0 on [0, t] x R, the slices are graphs q = Q_t(p) strictly increasing in t, and
  L'(t) = 2 int H'(p) J(Q_t(p)) dp. At linear order Q_t(p) = c - p and L'(c) = 2 (H' * J)(c), L''(c) = 2 sqrt2 (F * G)(c)
  with F = H', G = J'. (P1, P5.)
- F3 (proved). If K >= 0 for tau < tau_a and K >= -kappa afterwards, A >= A(tau_a) cos(sqrt(kappa)(tau - tau_a)) > 0 for
  tau - tau_a < pi/(2 sqrt kappa) (Sturm comparison). With kappa_cf = 2 max (H' J')_- exp(2 max (H J)_-), the first
  focusing time is >= pi/(2 sqrt kappa_cf). (P4.)
- F4 (proved). H = H1(p) - H1(p - D), J = J1(q) + J1(q - D) give F * G = Psi(c) - Psi(c - 2D) with Psi = F1 * G1, so
  F * G = 0 on the gap between the supports although the cross rectangles carry K != 0 for c in (D, D + 3). (P5.)

## Data sets

S(x) = f(x)/(f(x) + f(1 - x)), f(x) = exp(-1/x) for x > 0 and 0 otherwise (C-infinity step, S = 0 for x <= 0, S = 1 for
x >= 1). Geodesics and Jacobi field by DOP853 (rtol 1e-12, atol 1e-13) on (p, q, w, A, A_t [, Phi]); integrals over s by
composite 10-point Gauss-Legendre with the stated number of panels over the band where K != 0 can occur. Error
estimates are spreads over two panel counts, not enclosures.

- PLANT (P1): H = (3/2) S(p), J = (3/2) S(q); t = 0, 2, 4, 6, 8, 10.
- RICH (P2): H steps (0.5 at 0, -0.9 at 1.1, 0.6 at 2.0), J steps (0.4 at 0, -0.7 at 0.8, 0.5 at 1.9), all of width 1.
- MIX (P3): H steps (0.30 at 0, -0.15 at 1.2, 0.25 at 2.4), J steps (0.25 at 0, -0.10 at 1.5, 0.20 at 3.0); DH = 0.4,
  DJ = 0.35; T = 13.
- NEG, DIP (P4): NEG has H = 0.8 S(p), J = -0.8 S(q) (K <= 0). DIP is the live data of P5 at eps = 0.5.
- LIVE (P5-P7): with step_a(x) = S((x - a)/1), eps the amplitude, d = 1.0, D = 6.0:
  H = eps [step_0 - step_d](p) - eps [step_D - step_{D+d}](p), i.e. H1(p) - H1(p - D) with DH = 0;
  J = eps step_0(q) + eps step_D(q), DJ = 2 eps. P7 adds eps^3 sum_j x_j phi_j(p) to H, 44 bumps phi_j(p) = S(u) S(1 - u),
  u = (p - a_j)/0.2, a_j tiling [5.0, 9.0].
- Windows: WINDOW c in (6.6, 8.4) (t in (6.08, 7.35)); DEAD c in (3.9, 5.7) (control only, K = 0 there).

## Checks (each is a `check(name, ok, detail)`; the script exits 1 if any fails)

| check | statement | tolerance | development value |
|---|---|---|---|
| P0.deriv | `Prof.d` against a central difference (h = 1e-5) for a step and bumps with Chebyshev T_0, T_1, T_3, T_8, 4001 points | 1e-8 | 7.5e-10 |
| P1.value | PLANT: L'(10) - 4.5 | 1e-9 | 3.6e-14 |
| P1.spread | PLANT: max over t of \|L'(48 panels) - L'(96 panels)\| | 1e-10 | 6.9e-14 |
| P1.monotone | PLANT: L' nondecreasing in t | -1e-12 | 0 |
| P1.Amin | PLANT: min A >= 1 | 1e-12 | 0 |
| P2.jacobian | RICH: max \|A - (-p_s/pdot)\|, p_s by a fourth-order stencil in s, at delta = 0.0025 (9 geodesics, t = 1..6) | 1e-5 | 1.5e-6 |
| P2.order | the same error at delta = 0.005 over delta = 0.0025 | 12 to 20 | 16.15 |
| P3.sum | MIX: L'(13) - 2 DH DJ (A < 0 occurs: signed Jacobi solution) | 1e-9 | 1.3e-14 |
| P3.theta | MIX: max over 9 geodesics of \|A_t(13, s) - 2 Phi'(s)\| (stencil delta = 0.01) | 1e-6 | 1.75e-7 |
| P4.estimator | first-zero routine on cos(sqrt(3.7) t), t step 0.01, against pi/(2 sqrt 3.7) | 1e-8 | 3.7e-13 |
| P4.closed | NEG and DIP: first focusing time >= pi/(2 sqrt kappa_cf) (1 - 1e-3) | ratio >= 1 | 6.7, 5.8 |
| P4.geodesic | NEG and DIP: each focusing geodesic has T_f >= (tau_a + pi/(2 sqrt kappa_s))(1 - 1e-3) | ratio >= 1 | 1.160, 1.069 |
| P5.cancel | LIVE (eps 0.1), 201 points of WINDOW: max \|F * G\| <= tol max int \|F\|\|G\| dp, 256 panels | 1e-12 rel. | 2e-16 rel. |
| P5.live | the same data: min over WINDOW of int \|F\|\|G\| dp >= tol eps^2 | 0.1 eps^2 | 0.729 eps^2 |
| P6.slope | LIVE without correction, eps = 0.05 and 0.1, 41 points of WINDOW: log2 R(0.1)/R(0.05), R = max \|L'\| | 3.8 to 4.2 | 4.0055 |
| P6.nonzero | R(0.1) >= tol (the linear data are not an exact chart) | 1e-7 | 7.0e-4 |
| P7.residual | LIVE eps = 0.05 with the correction x from 4 Gauss-Newton steps (frozen linear response, Tikhonov 1e-3 relative to the largest singular value, 41 fit points, 96 panels): max \|L'\| over 101 fresh points of WINDOW, 144 panels | 1e-7 | 2.8e-9 |
| P7.spread | the same, \|L'(96 panels) - L'(144 panels)\| | 1e-10 | 8.7e-12 |
| P7.lpp | the same points: max \|L''\| = max \|int K dx\| | 1e-6 | 1.849e-7 (uncorrected 1.510e-4 on the fit grid) |
| P7.live | min over those points of int \|K\| A ds >= tol eps^2 (the interval is not the dead gap) | 1e-3 eps^2 | 2.03 eps^2 |
| P7.amp | max \|eps^3 x_j\| <= tol eps (the correction stays a perturbation) | 0.25 eps | 0.052 eps |
| P7.chart | the corrected data on t in [0, 13]: min A > 0, \|L'(13)\| <= 1e-9, max_s \|K(13)\| = 0 | as stated | 0.8999, 5.8e-13, 0 |

Tolerance rules fixed before the run: P7.residual at 1e-7 is about 400 times below the uncorrected 4.4e-5 and 1.4
orders above the development floor of the fit (3e-9). P7.lpp at 1e-6 was fixed before L'' was measured in any run; the
development run then gave 1.849e-7 corrected and 1.510e-4 uncorrected (the tolerance is 150 times below the uncorrected
value). The P5-P7 windows and the P7 design constants (N 44, hw 0.2, Tikhonov 1e-3, 4 steps, 96/96/144 panels, eps
0.05) are fixed here. A failed check is reported, not repaired by changing it. Error estimates in the output are
spreads over two resolutions, not enclosures.

## Controls (`--mutate=NAME`; effect computed in a development run before it is declared here)

A control is FIRED iff its run exits nonzero and every target check prints `[FAIL]`. Other failing checks are extras:
they are recorded, not predicted away, and do not undo the firing. The development logs are in `dev/` (first round
`dev_mut_*.log`, second round `dev2_mut_*.log`).

| `--mutate=` | change | target | dev effect: checks that fail | log |
|---|---|---|---|---|
| `bump-deriv` | `Prof.d` drops the Chebyshev-derivative term of bumps with k >= 1 | P0.deriv | P0.deriv | `dev_mut_bump-deriv.log` |
| `plant-h` | planted data h = 1.4, target stays 4.5 | P1.value | P1.value | `dev_mut_plant-h.log` |
| `kernel-sign` | K -> -K in the Jacobi equation | P1.value, P1.monotone, P1.Amin | the same three | `dev_mut_kernel-sign.log` |
| `coarse-quad` | P1 compares 4 and 8 panels in s | P1.spread | P1.value (1.4e-7), P1.spread (9.7e-5) | `dev2_mut_coarse-quad.log` |
| `kernel-exp` | factor exp(-2HJ) dropped from K | P2.jacobian | P2.jacobian, P2.order (extra) | `dev_mut_kernel-exp.log` |
| `jacobi-factor` | K = H' J' exp(-2HJ), factor 2 dropped | P2.jacobian | P2.jacobian, P2.order (extra) | `dev_mut_jacobi-factor.log` |
| `stencil-2nd` | second-order central difference for p_s | P2.order | P2.jacobian (extra), P2.order (ratio 3.99) | `dev2_mut_stencil-2nd.log` |
| `theta-half` | theta tested as Phi' | P3.theta | P3.theta | `dev_mut_theta-half.log` |
| `sum-rule-half` | L'(inf) tested as DH DJ | P3.sum | P3.sum | `dev_mut_sum-rule-half.log` |
| `zero-linear` | first zero by linear interpolation | P4.estimator | P4.estimator (4.5e-8) | `dev2_mut_zero-linear.log` |
| `bound-pi` | geodesic bound pi/sqrt(kappa) | P4.geodesic | P4.geodesic (both data sets); P4.closed passes (the closed-form bound is loose) | `dev_mut_bound-pi.log` |
| `kappa-scale` | kappa_cf times 0.01 | P4.closed | P4.closed (both data sets, ratios 0.67, 0.58); P4.geodesic passes | `dev2_mut_kappa-scale.log` |
| `shift-D` | second J lobe at D + 0.3 | P5.cancel | P5.cancel | `dev_mut_shift-D.log` |
| `lin-asym` | second J lobe amplitude 1.2 eps | P5.cancel | P5.cancel | `dev_mut_lin-asym.log` |
| `dead-lin` | window c in (3.9, 5.7), where K = 0 | P5.live | P5.live; P5.cancel passes (0 = 0) | `dev2_mut_dead-lin.log` |
| `eps-flat` | second J lobe amplitude 1.2 eps (residual O(eps^2)) | P6.slope | P6.slope | `dev_mut_eps-flat.log` |
| `dead-nonzero` | P6 grid c in (3.9, 5.7) | P6.nonzero | P6.slope (extra), P6.nonzero (R = 2.3e-14) | `dev2_mut_dead-nonzero.log` |
| `no-correction` | the corrected solve uses N = 0 | P7.residual, P7.lpp | P7.residual (4.4e-5), P7.lpp (1.5e-4); the line "uncorrected nan" printed in this run is the unset `lpp0` (cosmetic) | `dev2_mut_no-correction.log` |
| `dead-window` | verification window c in (3.9, 5.7), K = 0 | P7.live | P7.live (0) only | `dev2_mut_dead-window.log` |
| `lam-zero` | Tikhonov 1e-9 in place of 1e-3 | P7.amp | P7.amp (9.1 eps), P7.lpp (2.6e-6, extra); P7.residual passes (4.4e-8) | `dev2_mut_lam-zero.log` |
| `coarse-b` | verification quadratures 24 and 36 panels | P7.spread | P7.spread (2.5e-7), P7.lpp (4.3e-6, extra) | `dev2_mut_coarse-b.log` |
| `chart-early` | chart examined at t = 6.5, inside the cross rectangles | P7.chart | P7.chart (max K(6.5) = 1.8e-2) only | `dev2_mut_chart-early.log` |

Every check has at least one control: P0.deriv (bump-deriv), P1.value (plant-h, kernel-sign), P1.spread (coarse-quad),
P1.monotone and P1.Amin (kernel-sign), P2.jacobian (kernel-exp, jacobi-factor), P2.order (stencil-2nd), P3.sum
(sum-rule-half), P3.theta (theta-half), P4.estimator (zero-linear), P4.closed (kappa-scale), P4.geodesic (bound-pi),
P5.cancel (shift-D, lin-asym), P5.live (dead-lin), P6.slope (eps-flat), P6.nonzero (dead-nonzero), P7.residual and
P7.lpp (no-correction), P7.spread (coarse-b), P7.live (dead-window), P7.amp (lam-zero), P7.chart (chart-early).
The controls were computed one at a time in development; each ran the script with the mutation as a subprocess.

## Runs

Script of record: `notes/warp/planar_equal_limits.py` at commit c220346 (branch `wip/i170-planar-equal-limits`), pushed before
the first run of record; constants as in the tables above.

All runs: `cd ~/Source/negative-mass-i170 && OMP_NUM_THREADS=1 nice -n 10 ~/Source/negative-mass-venv314/bin/python -I
notes/warp/planar_equal_limits.py <args>`; runs over 10 min start detached with `systemd-run --user
--unit=nm-i170-<name>` and `bash -c '... > log 2>&1'` inside the unit. Logs are kept, reruns numbered.

1. `run_01_P1`: `--only=P1 --no-controls`, the planted check first; result posted on the issue.
2. `run_02_full`: no argument: checks P0 to P7, then every control as a subprocess.

Development logs of the same script are in `dev/` (not of record).


## Amendment A1 (2026-11-28, written after run_02 and before any run of the unmutated P8)

Gap found while writing the note: every L' of P1 to P7 integrates s over the band [(a_J - b_H)/sqrt2 - 0.05,
(b_J - a_H)/sqrt2 + 0.05], the leading-order range of geodesics that meet supp H' x supp J' (a, b the ends of the
supports; q - p = sqrt2 s on a flat geodesic). At finite amplitude q - p drifts by O(eps^2), so a geodesic just outside
the band could enter the support at its corner. No check of run_02 enlarges the band. One check is added, under this
rule, fixed before its first run:

- **P8.band**: the corrected data of P7 (the same fit: N = 44, Tikhonov 1e-3, 4 steps, 96 panels, eps 0.05, window
  (6.6, 8.4)); L' at the 101 verification points of P7 with the band margin 0.05 (144 panels, as P7.residual) against the
  margin 0.5 (panels scaled by the band width, rounded up, so the panel width is not larger). Pass iff the max
  difference is <= 1e-10 (the tolerance of P7.spread).
- Control **`band-narrow`**: the wide side uses the margin -0.3 (the band shrinks inside the supports). Its effect is
  computed in a development run before it is declared.
- To run P8 without re-implementing the fit, the fit block of P7 is moved into a function `fit_x` that P7 calls
  (same arithmetic, same constants), and `Lprime`/`window_Lp` take a `margin` argument whose default is 0.05. Because
  that touches P7's code, P7 and P8 are rerun together on the final script (`run_03`); P0 to P6 are untouched (a diff
  against c220346 is stored as `script_diff_A1.patch`) and stand as run_02. Both runs are reported.
- A failed P8 is a result to report, not a threshold to move.
- Order slip: a development run of `band-narrow` (`dev/dev3_mut_band-narrow.log`, script copy `dev/scratch/peqA1.py`) was
  started before this amendment was committed, against my own plan. It computes only the control's effect. No value of
  the unmutated P8 has been seen. TOL_BAND = 1e-10 and the wide margin 0.5 were fixed before any P8 code ran.
- Runs added: `run_03_P7P8` (`--only=P7,P8 --no-controls`, the amended script; P7 must reproduce run_02's numbers
  exactly, which tests the refactor) and `run_04_band-narrow` (`--mutate=band-narrow`). The script commit of record for
  these two is named below once it is pushed.

- Control effect computed (`dev/dev3_mut_band-narrow.log`, exit 1): `band-narrow` fires P8.band, max |L'(margin 0.05,
  144 panels) - L'(margin -0.3, 136 panels)| = 1.425e-05 against the tolerance 1e-10 (the bands are s in [-6.226, 5.000]
  and [-5.876, 4.650]). The same run reproduced P7's fit history (4.37e-05, 5.24e-08, 2.80e-09, 2.85e-09, 2.86e-09) and
  max |L'| = 2.762e-09, so the `fit_x` refactor leaves P7's numbers unchanged there.
- Script of record for `run_03_P7P8` and `run_04_band-narrow`: commit 1e59af0 (branch `wip/i170-planar-equal-limits`),
  `script_diff_A1.patch` is its diff against c220346. P0 to P6 and the other 22 controls stand as run_02 (script c220346).
- Results: `run_03_P7P8` 7 of 7 passed, exit 0 (1119 s), P7 identical to run_02; P8.band = 3.681e-12 against 1e-10 (margin 0.5:
  156 panels, s in [-6.676, 5.450]). `run_04_band-narrow` exit 1, P8.band FAIL 1.425e-05: fired, as in `dev/dev3`.
  Total: 25 checks passed, 23 of 23 controls fired. Note and output: `notes/warp/planar_equal_limits.md` and
  `planar_equal_limits_output.txt` at commit 5e513a0 of `wip/i170-planar-equal-limits`.
