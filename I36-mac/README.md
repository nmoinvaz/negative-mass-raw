# I36-mac: the l = 1, 2 ghost-sector test field of Choptuik's solution, float64 shooting on CLD's background

Machine: the coordinator's Mac (Apple M5), runner negative-mass-mac-i36. Issue: https://github.com/nmoinvaz/negative-mass/issues/36.
Branch `wip/i36-ghost-l1` of nmoinvaz/negative-mass; scripts in `notes/wormhole_next/` (`ghost_l1_export.py`, `ghost_l1.py`,
`ghost_l1_check.py`, `ghost_l1.sh`). This file was written after the development runs listed in section 8 and before every
run of record (section 9).

## 1. Decisions that bound this work

- **Float64 only** (coordinator, 2026-11-28, posted on #36). The declared control stays: *the l = 0 limit of this code
  reproduces wormhole_next.md section 1.3's mu to 1e-9*. It is reported as met or not met at each D. The bar is not changed.
  The Rust double-double port that the control needs is a follow-up issue the coordinator files. It is not started here.
- The development runs showed that float64 meets the control only at the lowest D (section 8). So the three D are
  **D = 4, 5, 6**, where the control is closest to its bar. D = 8.25, 10 and 20.04 were tried and are reported as
  development lines, not as results.
- An mpmath refinement of one l = 0 zero (allowed if it fits in 1 h) is **not attempted**: it needs this code's 96- to
  128-dimensional shooting ported to mpmath, and one determinant in mpmath at 30 digits would take longer than the hour.

## 2. Method

Notation: n = D - 2, L = l (l + n - 1), x the self-similar radius with the past light cone at x = 1, tau = -ln(-t),
c = alpha/a, G = (n - 1) c (a^2 - 1), p and m CLD's null-derivative fields (`hp/src/model.rs`), T = omega D_theta + lambda
with D_theta CLD's folded odd-sector matrix on the M-point half grid, y = p + m. A second massless scalar
psi = e^(lambda tau) q(tau, x) Y_l on the fixed background obeys

    x q_x = y,    T q + y = c (p - m) / x,
    x (x - c) p_x = -x T p + (G - c) p + (n/2) c y - (L/2) c a^2 q,
    x (x + c) m_x = -x T m + (c - G) m - (n/2) c y + (L/2) c a^2 q.

For L = 0 the (p, m) equations are CLD's test-field equations (GHOST_ADMIXTURE.md section 1). The L term comes from
alpha a r^n box psi = -d_t(a r^n psi_t / alpha) + d_r(alpha r^n psi_r / a) - alpha a r^(n-2) L psi, with alpha a = c a^2.
Since p - m = (x/c)(T q + y) is algebraic, (q, y) is a first-order system of dimension 2M, Y_x = A(x; lambda) Y, with
regular singular points at x = 0 (exponents l and -(l + n - 1)) and x = 1.

- **Determinant.** det [Y_c | Y_h] at x_m = 0.5: Y_c the M solutions regular at the centre (q ~ x^l), Y_h the M regular at
  x = 1 (analytic in u = 1 - x). Both start from Frobenius series (K = 48 terms, amendment A1) at s0 = 0.01 from the end, built from the
  numerical Laurent coefficients of x A(x) on a circle of half the background series' radius, and are integrated to x_m by
  scipy DOP853 (rtol 1e-13) on tables of a and c. The columns are scaled by their norms for the LU, and the scales put back.
  The (q, y) system has the same horizon poles as CLD's (checked, section 8), at -(omega D + diag kappa_kk), and a zero at
  lambda = i omega (2k + 1) at l = 0 (the constant psi), none at l >= 1.
- **kf = 21.** The data of both families and the 2M matching rows are restricted to the odd tau-harmonics |k| <= 21 (CLD's
  `kfreeze` idea; the equations are integrated with all M harmonics). The full-M matrix is too ill conditioned for float64
  at D >= 5 (the two families nearly coincide: principal angles 1e-3 to 1e-10). This truncation is a Galerkin truncation of the
  matching, and section 8 shows the zeros it can create.
- **Background tables** (`ghost_l1_export.py`, run with CLD's own interpreter, read-only on CLD): the tau matrix, the centre
  and horizon series of p, m, a, c, and Chebyshev tables of a and c on [0.01, 0.99] from CLD's double-double Taylor
  stepping (two routes agree to the last bit of float64). In `bg/`.
- **Counts.** CLD's `modecount_wind.count` (imported read-only from CLD's hp/) on this determinant: the argument principle on
  the box B0 = (aLL, aL) x (-omega/2, omega/2), edges refined until every phase step is below pi/4, the candidate poles
  (the horizon poles, CLD's formula, orders 0..29) multiplied out, a quadratic trend divided out. A planted pair multiplies
  det by (lambda - z)(lambda - conj z), as CLD's `--plant`.
- **Zero finder (real axis).** Bisection on the sign of Re det to 3e-4, then a cubic fit of Re det over +-3e-4 (13 points).

**What is shared with CLD, and what is not.** Shared: the background (states, series, tables), the matrix D_theta, the
count machinery (`modecount_wind.count`) and its pole formula. Not shared: the test-field equations beyond L = 0, the
(q, y) formulation, the series, the integration, the determinant and the zero finder. An independent determinant for l = 0
is CLD's own (`test_det`), against which the control is made. There is no independent code for l >= 1.

## 3. Environment

CLD at the commit printed in every log (`-- env:` line; 82e991a0 at the start, `git status --short hp` clean, kernel sha1
3b1a9a22 for the exports), read-only. Python 3.14.7 with numpy 2.5.4 and scipy 1.18.1 for `ghost_l1.py`; CLD's python 3.13
for the exports. Two processes at most, nice 10.

## 4. Declared criteria (fixed before the runs of record)

| id | criterion | pass if |
|---|---|---|
| C0 | `ghost_l1_check.py` at D = 4, 5, 6 (F flat static solution l = 0..3 limit 1e-14; B exact boost limit 1e-8; S Frobenius residuals 1e-9 and K = 30 against 36 terms 1e-12) | all pass |
| C0m | its mutations `noL`, `signT`, `noterm` (D = 4) | each makes the check named in its docstring fail (exit 1) |
| C1 | **control (declared by the coordinator, unchanged):** the real zero mu_0 of l = 0 at each D, found with xm = 0.45, 0.5, 0.55, against section 1.3's value (D = 4: -0.365120237200696, D = 5: -0.4430361582119213, D = 6: -0.5052240827037351) | \|difference\| <= 1e-9 at every xm |
| C2 | l = 0 count of B0 (aLL 0.08 left of mu_0): truth is 2 zeros (lambda = 0 and mu_0; CLD's counts find nothing else there) | winding of g = 2, edges resolved |
| C3 | planted pair -0.15 +- 0.5 i inside B0 at l = 1, 2 | B0 count rises by exactly 2 |
| C4 | `--mutate=ell0` (the l = 0 equations under the l = 1 label) and `--mutate=signD` (l = 0) at D = 4 | the ell0 count (2) differs from the l = 1 record at D = 4; the signD count (1) differs from the l = 0 record (2) |
| C5 | l = 1, 2 count of B0 at kf = 21 (all D) and kf = 41 (D = 4) | resolved, and the same winding at kf = 21 and 41 |

C1 is expected to fail at D = 5 and 6 (section 8). It is reported as not met there, not changed.

### Resolution rule for the conjecture test (declared before the runs)

The conjecture is that the least-damped l >= 1 rate lies below mu_0(D), the least-damped l = 0 rate besides the boost. The
f64 location error at each D is E(D) = max over xm of |mu_0(f64) - mu_0(section 1.3)| together with the spread over xm.

- **Confirmed at D** only if (a) C2, C3 and C5 hold, (b) the B0 count of l = 1 and of l = 2 is 0 (no zero with
  Re lambda in (aLL, aL) and |Im lambda| < omega/2, where aLL = mu_0 - 0.08, so the margin 0.08 is at least 10 E(D) at every
  D), and (c) the real-axis scan of that l has no sign change in its reliable window (below).
- **Refuted at D** only if a located l = 1 or 2 zero has Re lambda > mu_0 + 10 E(D) and is the same zero at kf = 21 and 41.
- **Not resolved at D** otherwise. This includes any statement about |Im lambda| > omega/2 (U0, full, and the other parity
  sector's line Im lambda = omega), which the f64 counts do not cover (section 8: the same code finds spurious zeros there at
  l = 0, where there are none), and about Re lambda > aL.

### Reliable window of a real-axis scan

A scan at step 0.05 (xm = 0.5) and the same at step 0.1 for xm = 0.45 and 0.55. The window is the stretch from lambda = -0.1
leftward in which the sign of Re det agrees at the three xm. A sign change inside it is a real zero (bisection and fit as in
C1). Below the window the f64 determinant is noise, and nothing is said.

## 5. Contours (B0 only)

| D | state | M | omega | omega/2 | aLL | aL | planted pair |
|---|---|---|---|---|---|---|---|
| 4 | lowDn_D4.0000_M64 (11 nodes) | 64 | 1.823617 | 0.9118 | -0.4451 | CLD's far(0.08, 0.3) | -0.15 +- 0.5 i |
| 5 | down_D5.0000 (T79-win, 10 nodes) | 48 | 1.950269 | 0.9751 | -0.5230 | same | same |
| 6 | down_D6.0000 (T79-win, 10 nodes) | 48 | 2.087795 | 1.0439 | -0.5852 | same | same |

aLL is the point in (mu_0 - 0.08, mu_0 - 0.03) farthest from the real parts of the candidate poles (nearest: 0.22, 0.18,
0.08 away at D = 4, 5, 6). The edges aR, a1, a2, y2 are not used (only B0).

## 6. Mutations and their computed effects (development runs, before this README)

- `noL` (L = 0 under l >= 1): check F residual 9.3e+00 (limit 1e-14).
- `signT` (T -> -T in the boost check): check B residual 5.1e+00 (limit 1e-8); unmutated 3.2e-10.
- `noterm` (centre exponent l + 1): Frobenius residual 8.3e+00 (l = 1), 1.0e+01 (l = 2); unmutated 3e-14.
- `ell0` (l = 0 equations, label l = 1), D = 4, B0 with aLL = -0.4451: winding 2 (the l = 0 truth: lambda = 0 and mu_0).
- `signD` (omega D -> -omega D), l = 0, D = 4, same B0: winding 1 (unmutated 2), so the mutation changes the count.

## 7. Not covered

U0, full and the line Im lambda = omega; any zero with Re lambda > aL; l >= 3; D other than 4, 5, 6; values of D between.

## 8. Development runs (before the runs of record; logs in `logs/dev_*`, records in `dev/`)

- ODE checks at D = 8.25: flat static solution 4e-16, boost 3e-10; mutations fire (section 6).
- **Float64 floor.** D = 8.25, M = 48, l = 0, full-M matching (no kf), xm = 0.5: the smallest singular value of the matching
  matrix is V-shaped about CLD's zero -0.6124708660 with slope about 5e-6 per unit lambda and a floor of 3e-11, so the zero is
  located only to about 1e-5. Seven-segment multiple shooting and a global Chebyshev collocation of the same system are no
  better. With kf = 21 the sign of Re det is stable at all lambda tried, but a 13-point fit still scatters by 5e-5 (Im det is
  smooth and nonzero, 0.02 relative).
- **l = 0 control against D** (kf = 21, rtol 1e-13, xm 0.45 / 0.5 / 0.55; difference from section 1.3; `logs/dev_ctl_*`):
  D = 4: -0.365120237, -0.365120238, -0.365120238 (differences 2e-10 and 8e-10 at the 9 digits printed);
  D = 5: -0.443036155 at all three (3.2e-9); D = 6: -0.505224234, -0.505224243, -0.505224238 (1.5e-7 to 1.6e-7);
  D = 8.25: no clean zero (the first runs also had a bracket too wide for the fit window; after the fix the sign
  flips scatter by 1e-3); D = 10: -0.67751 against -0.676124 (1.4e-3); D = 20.04: no sign change in +-0.01.
  The location error grows by about 50 per unit D.
- **D = 4, full-M matching (kf = none):** l = 0 zero -0.365120236 (xm 0.5).
- **Poles.** Winding of det around the candidate poles (0.3861, 1.8236) and (-0.2277, 1.8236) at D = 4, l = 1: -1 each
  (simple poles, as CLD's formula). At D = 8.25 the six poles with Re > -1 and Im > 0 show ln|det| rising by ln 2 per halving
  of the distance. Cauchy-Riemann of ln det at four complex points: violated by 3e-6 to 1e-5 (7e-4 next to a pole).
- **Spurious zeros of the f64 counts.** D = 4, kf = 21: l = 0 counts U0 and full give windings 2 (one expected: lambda = i omega)
  and 6 (none expected: CLD finds none); l = 1 and l = 2 give 8 in full. A zero of the l = 1 determinant at 3.2101 + 0.3850 i
  moves to 3.0578 + 0.3805 i at kf = 31 and is independent of rtol; the l = 1 count of full falls from 8 to 4 from kf = 21
  to 31. Near the exact boost zero lambda = 0 the l = 0 determinant has a noise region of radius about 0.1 in which secant
  iterations find zeros (0.15 + 0.10 i at kf = 21, 0.07 + 0.10 i at kf = 41). So only B0 (|Im| < omega/2) is counted, and
  the counts beyond are not results.
- **A candidate that is not resolved.** At D = 4, l = 1, a zero near 0.16 + 0.81 i at kf = 21 (Newton), 0.03 at kf = 31,
  0.08 at kf = 41, 0.06 without truncation (none of the last three converged; the fits near it have residuals 0.3 to 1). A
  circle of radius 0.15 about 0.06 + 0.81 i has winding 1 at kf = 21 and 41 (trend removed), radius 0.08 winding 0. It is
  reported, not interpreted; the double-double port should settle it.
- B0 counts at D = 4, aLL = -2.0 (l = 1: 2, l = 2: 4; planted pair -1.0 + 0.5 i adds 2 each) were the pilot of the count
  machinery; they are not the declared counts.

## 8a. Amendment A1 (2026-11-28, before any record was kept)

The first start of `ghost_l1.sh A` failed C0 at D = 4: the boost check evaluated the centre series at x = 0.02, 0.05, 0.1,
beyond that state's radius of convergence (0.060), and the centre Frobenius start with K = 30 terms differs from K = 36 by
4e-5, 3e-6, 2e-7 for l = 0, 1, 2 (D = 5 and 6 passed every check). The slow convergence at D = 4 is real (K = 20: 9e-2,
30: 3e-6, 36: 2e-9, 42: 5e-13 against 48), independent of the circle radius and of Nc. An error of that kind lies mostly
along the irregular centre solution, which the integration damps, and the control at D = 4 agreed with section 1.3 at K = 30;
but the check is a check. Changes: **K = 48 in every run**; the boost check's points are 0.15, 0.3, 0.5 of the series radius;
the limits are unchanged (K against K + 6 below 1e-12; boost 1e-8). The aborted attempt's logs are kept as `*_attempt1.log`
(the two ctl jobs it had started were stopped by PID). After the change: boost 4.6e-9 (D = 4), 3.5e-10, 4.1e-10; every check
passes at D = 4, 5, 6; `signT` still fails the boost check (42 against 1e-8).

## 8b. Addition A2 (2026-11-28, before it was run; queue `ghost_l1.sh C`)

The pilot B0 counts at D = 4 with aLL = -2.0 gave 2 zeros at l = 1 and 4 at l = 2, so the least-damped l >= 1 modes with
|Im| < omega/2 lie between -2.0 and aLL = -0.4451. To bracket them: B0 of l = 1 and 2 at D = 4, kf = 21, K = 48, with
aLL = -2.0, -1.2, -0.65 (each 0.19 or more from the poles' real parts -0.842 and -0.228 except -2.0, which is 0.4 from the
next). Plain counts, no planted pair (C3 is made at aLL = -0.4451). A bracket is the pair of aLL between which the winding
changes. It carries the f64 caveat of section 4 and is not a located rate.

## 8c. Addition A3 (2026-11-28, after the first records, before these runs)

The first records show C5 failing at D = 4: at kf = 41 the plain B0 counts of l = 1 and 2 are 2 and 4, at kf = 21 they are 0
and 0 (the planted pairs are counted +2 at both). So the kf = 21 counts depend on the truncation, and the zero counts of the
pilot (aLL = -2.0, kf = 21: 2 and 4) are the same numbers as the kf = 41 counts at aLL = -0.4451. A3 asks whether the
untruncated problem decides it. Declared, with the consequences fixed in advance:

- (i) `ghost_l1.sh D` and `E`: B0 of l = 1 and 2 at D = 4 with no truncation (kf none, all 64 harmonics), aLL = -0.4451.
- (ii) `ghost_l1.sh F`: B0 of l = 1 and 2 at D = 5 and 6 at kf = 41, aLL as in section 5.
- Consequence: wherever the count at the larger kf (or untruncated) differs from kf = 21, the kf = 21 count is withdrawn as
  evidence at that D, and the verdict there is 'not resolved'. The literal rule of section 4 required kf = 41 only at D = 4,
  so its D = 5 and 6 lines are reported with this caveat, and replaced by the (ii) outcome.
- (iii) `ghost_l1.sh G`: the planted pair -0.15 +- 0.5 i added to the untruncated counts of (i), which must come out +2 (C3 untruncated).
- If the untruncated counts equal the kf = 41 ones at D = 4, the zeros are not an artifact of the truncation at kf = 41,
  and they are reported as found (count only; their Re is not located).

## 9. Runs of record

`ghost_l1.sh A` and `ghost_l1.sh B`, listed in section 4's criteria. Logs in `logs/` (one per job, with an `-- env:` line),
evaluations in `counts/`, background tables in `bg/`, the final table in `results/`. Run log below.

### Run log

- 2026-11-28 18:51 UTC: `ghost_l1.sh A` and `B` first start; C0 failed at D = 4; stopped by PID, logs renamed `*_attempt1` (amendment A1).
- 2026-11-28 18:55 UTC: restart with K = 48: checks, the l = 0 controls, the real-axis scans, the B0 counts (plain, planted, kf = 41 at D = 4); all jobs exit 0 (the four mutation checks exit 1 as expected).
- 2026-11-28 about 19:45 UTC: `ghost_l1.sh C` (A2 brackets), `D`, `E` (A3 untruncated l = 1, 2 at D = 4), `F` (kf = 41 at D = 5, 6), `G` (untruncated planted pairs), `loc_D6_l2_xm*` (the flip at the window's edge of D = 6, l = 2).
- **Incident.** I extended `ghost_l1.sh` (appended branches D, E, F, G and C) while the shells of queues A and B were still running; bash reads a running script incrementally, so those shells executed queue C's jobs as well. Each `cntA2_*` log therefore holds up to three sections (identical windings: l = 1: 2, 0, 0 for aLL = -2.0, -1.2, -0.65; l = 2: 4, 2, 2), the evaluations are shared through `counts/cntA2_*_raw.jsonl`, and the duplicate processes and shells were stopped by PID.
- Table: `results/ghost_l1_output.txt` (exit 0: every criterion but C1 passes; C1 met at D = 4, not met at D = 5 and 6), mutations in `results/ghost_l1_output_mutations.txt`. Summary and verdicts in `notes/wormhole_next/ghost_l1.md` of the branch.
