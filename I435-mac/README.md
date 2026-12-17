# I435-mac: logs of notes/warp/planar_phi435.py (finite-amplitude Phi' = 0 for planar closure data)

Machine: the coordinator's Mac (Apple M5, macOS 27.0.1), shared with other projects; every run at nice 10, at most two
processes of this task at a time. Issue: https://github.com/nmoinvaz/negative-mass/issues/435. Branch
`wip/i435-planar-phi`. Python `~/Source/negative-mass/.venv/bin/python` (3.14.7, numpy 2.5.4, scipy 1.18.1,
sympy 1.14.0, mpmath 1.3.0). Written 2026-12-17, before the first run of record. Stop condition: a run not finished
after 15 min of wall time is stopped and reported. Memory is never a stop condition.

## Question

#170 (`planar_equal_limits.md`, Corollary A2) proved that Phi' = 0 forces K = 0 for a family (eps H, eps J) at small
eps, and left finite amplitude open. Decide at finite amplitude whether Phi' = 0 (which needs Delta H Delta J = 0) forces
K = 0, and whether L' = 0 on an interval is exactly attainable. Acceptance: a proof either way, or a construction with an
enclosure of its residual; each step with a check that can fail.

## What is proved by hand (note section 2, 3), and what the script tests

Theorem C: near the corners (h1, j0) and (h0, j1) of supp K, Phi (resp. Phi - DH DJ) is an integral over the corner
square only, and has a sign fixed by the data where the data keep one sign there. Proposition H: with q as time the
geodesics are trajectories of the Hamiltonian -exp(2 H J)/Z, Z = e^l, and the signed area
B(q) = int (e^l - 1) dP/dp0 dp0 equals int^q (exp(2 DH J) - 1) dq', with no assumption on focusing.

## Criteria (fixed here, before the run of record)

| check | what | pass if | control `--mutate=` (expected to fail the check) |
|---|---|---|---|
| S1 | Christoffel symbols of -2 exp(2 sigma) dp dq and the p- and q-time geodesic systems (sympy, undefined H, J) | all residuals 0 | `metric-exp1`: Christoffels of -2 exp(sigma) dp dq |
| S2 | Hamilton equations of -exp(2 sigma)/Z, flux identity, end values, dB/dq | all residuals 0 | `ham-sigma`: Hamiltonian -exp(sigma)/Z |
| S3 | d[H J(Q)] = H'J dp + H J' dq, late-region l = 2 Phi + 2 DJ (H - DH) and its limit, Z on the late curve | all residuals 0 | `late-sign`: l = 2 Phi - 2 DJ (H - DH) |
| N0 | S'' against a fourth-order difference of S' (step 1e-4) on 499 points of (0, 1) | max error <= 1e-8 | `d2-drop`: second term of S'' dropped |
| N1a | planted: B_num against B_exact for Theorem E's data H = J = 3/2 S (right side nonzero), q_f = 0.5, 1, 2; 128 and 256 panels in p0 | max \|B_num - B_exact\| / max(1, scale) <= 1e-9 and the panel spread <= 1e-10 | `area-noflux`: right side 0 |
| N1b | planted: the same for the bump H = S(p) - S(p - 1), J = S(q) (Delta H = 0, right side 0; the geodesics focus, dP/dp0 down to -80), q_f = 0.5, 1.5, 3; 800 and 1600 panels | as N1a | `area-exp2`: left side with exp(2 l) - 1 |
| N2 | planted: Phi/eps^2 against Phi_2(s) = int Ht'(p) Jt(p + sqrt2 s) dp (quadrature, no ODE), live data, 61 values of s | relative error <= 1e-3 at eps = 0.005 and log2(err(0.01)/err(0.005)) in [1.8, 2.2] | `lin-shift`: reference with Jt(p - sqrt2 s) |
| N3 | Theorem C on the live data at eps = 0.05, 0.5, 1: Phi at the corner (8, 0) and Phi - DH DJ at (0, 7), distances x = 0.2, 0.3, 0.4, 0.6, 0.8; premise (the geodesic leaves the unit corner square) | where the premise holds, the signs are + and - and the values nonzero; the premise holds at the 3 smallest x for each eps and corner; the two forms of Phi (Lemma 3) agree on 151 values of s to 1e-9 of max \|Phi\| | `corner-flip`: predicted signs reversed |

Order: the planted checks N1a, N1b and N2 before N3. A control that does not fire is reported, not replaced silently.

## What was explored before this README (not of record, `dev/`)

- `dev01`: S1-S3 pass; N0 failed at its first tolerance 1e-7 with step 1e-3 (1.6e-7, truncation of the stencil). Step
  changed to 1e-4 and tolerance to 1e-8 (`dev02`: 1.6e-11).
- `dev03`-`dev06`: N1 at 64 and 160 panels. Theorem E's data agree to 1e-12. The live data at eps = 0.5 focus
  (dP/dp0 down to -14.8) and need fine panels: at q_f = 3.5 on [-3.6, 8.05] the error is 4e-4, 1.6e-5, 1e-8, 1.3e-10
  at 100, 200, 400, 800 panels, the same at rtol 1e-13 (quadrature, not the ODE). The case eps = 1.0 was too slow (stopped
  by hand after 7 min) and was dropped from N1. Panels set to 128/256 (E) and 1000/2000 (live 0.5), one flow for all q_f.
- `dev07`, `dev08`: N2 failed at eps = 0.01 against its first tolerance 1e-3 (2.26e-3, slope 2.0001); amplitudes moved
  to 0.005 and 0.01 (5.65e-4, slope 2.0000). N3 with distances down to 0.05 needed atol 1e-300, then 1e-50, and did not
  finish one case in 3 to 5 min (stopped by hand); with atol 1e-13 the value at x = 0.05 came out -4.2e-37 (noise).
  Distances moved to 0.2 to 0.8 and atol to 1e-24 (`dev09`: all signs as predicted, values 2e-10 and up).
- `dev09`, `dev11`: the two forms of Phi agreed to 9.74e-10 at eps = 1 with rtol 1e-12 (tolerance 1e-9, fixed before);
  with rtol 1e-13 to 3.5e-11, and 3.2e-10 at eps = 0.05. The profile now uses rtol 1e-13.
- `dev10`: N1 at 1000 and 2000 panels for the live data at eps = 0.5 took 11 min of wall time (machine load 100 to
  155): q_f = 0.5, 3.5, 7.5 gave relative differences 6e-17, 1.97e-10, 3.9e-12, and the spread at q_f = 3.5 was
  1.97e-10, above the spread tolerance 1e-10. Because more panels would push one run well past 15 min, the live case was
  replaced by compact bump data with the same features (Delta H = 0, K of both signs, focusing): `dev12` gave relative
  errors about 1e-10 at 600 panels; N1b uses 800 and 1600. N1 was split into N1a (Theorem E) and N1b (bump) so that each
  has its own control.

## Runs of record

| file | what | result |
|---|---|---|
| `run_01_checks.log` | `planar_phi435.py --no-controls`, script 6ffb9aa, 2026-12-17 04:07 UTC, 10 min | exit 1: 7 of 8 pass; **N1b fails** (3.56e-9 at q_f = 1.5 against 1e-9; spread 3.56e-9 against 1e-10) |
| `run_02_controls.log` | the eight `--mutate=` runs, one at a time, script 6ffb9aa | each exit 1 with its target failing; `area-exp2` is uninformative because N1b fails without it |
| `diag_n1b.log` | post hoc diagnosis of N1b at q_f = 1.5 (not a check; criteria unchanged) | rtol 1e-12 vs 1e-13 moves B by 6e-12; panels 800, 1000, 1200 give 3.6e-9, 1.2e-10, 5.0e-12 of the scale: quadrature in p0 where the geodesics focus |
| `run_03_control_exp2_N1a.log` | post hoc: `--mutate=area-exp2 --only=N1a`, script 93b8b11 (check code as 6ffb9aa) | exit 1, N1a fails at 0.86 |

N2 passed at 5.65e-4 (log2 ratio 2.0000), N3 with all corner signs as predicted at eps = 0.05, 0.5, 1 and the two forms
of Phi agreeing to 3.2e-10. The note `notes/warp/planar_phi435.md` section 5 has the tables.
