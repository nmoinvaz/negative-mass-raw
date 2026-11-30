# I365-mac: independent check of the l >= 1 ghost modes of Choptuik's solution, own solver and own series

Machine: the coordinator's Mac (Apple M5, 32 GB, shared), runner negative-mass-mac-i365-me. Issue:
https://github.com/nmoinvaz/negative-mass/issues/365. Branch `wip/i365-ghost-indep` of nmoinvaz/negative-mass; scripts in
`notes/wormhole_next/ghost_indep*`. This file was written after the development runs listed in section 7 (they touch the
background and the equations only, no l >= 1 reading) and before every run of record (section 8). Amendments are dated and
listed in section 9; no bar is changed after a reading it governs.

Final state of the branch: scripts at 325f17e (table and its output) and the note `ghost_indep.md` at 869769f. The acceptance table
is `notes/wormhole_next/ghost_indep_output.txt`; it is regenerated from this folder by `python3 ghost_indep_table.py` and exits 1 while
three rows fail.

## 1. What this is and what it must not share

Task: check #36's and #350's l >= 1 ghost-sector results with a solver that shares none of their machinery. The test field
is psi ~ Y_l on the fixed background, box psi = 0, psi = e^{mu tau} x (periodic in tau), regular at the centre and analytic at
the past light cone x = 1. A zero of the matching determinant is a growth rate mu.

- **Not opened before my own zeros exist:** `ghost_l1*.py`, `ghost_dd*.py`, the `ghost_dd` crate. #350's zero table (its issue
  comment) is read only at the end, for the comparison (acceptance 3).
- **Disclosure.** Before this file I read the notes `wormhole_next.md` (sections 1.1 to 1.3, including the l = 0 reference
  values), `ghost_l1.md` (its text only: equations, results, coordinator's review), CLD's README (problem statement and "How the
  points are computed"), the header of CLD's `hp/src/model.rs`, and two auto-memory handover summaries (#36, #350). Their result
  lines are known to me: #36 found no l = 1, 2 count in B0 at D = 5, 6 and a truncation-dependent count at D = 4 (brackets
  l = 1 Re in (-2.0, -1.2), l = 2 pairs in (-0.65, -0.445) and (-2.0, -1.2)); #350 located 15 zeros in double-double. I used the
  summaries for paths only, not for method or for where to look. I did not read #350's zero table.
- **Shared with #36 and #350, recorded:** (i) the background states, CLD's stored f64 sums zh + zl of the double-double solves, read-only (sha1 below; the
  D = 4 and D = 10 files were last committed in CLD b9983e71, 2026-10-22, the checkout read is 2b479fcf):
  `choptuik-large-d/hp/data/lowD_states/lowDn_D4.0000_M64.npz` 4dcd5156 (node grid 0.01 ... 0.7, 11 nodes, M = 64),
  `negative-mass-i350-cld/states/down_D5.0000.npz` 221f28c3, `down_D6.0000.npz` ddbf740c (both M = 48, from its MANIFEST),
  `choptuik-large-d/hp/data/states/up_D10.0000.npz` 7bcfbff9; (ii) the background equations as written in CLD's README and
  `model.rs`, which I re-implemented and validated (section 4, K1); (iii) the half-period grid convention (M points, odd fields
  antiperiodic, even fields period pi, d/dtau = omega d/dtheta); (iv) the l = 0 reference values of section 1.3 of
  `wormhole_next.md`, produced by CLD's code; (v) the test-field equations in their p, m form as written in the notes: I do not
  use them, but derive the equation from the covariant wave equation (K3) and compare the two forms.
- **Not shared:** no import and no copied code. My own: spectral derivative matrices, background centre and light-cone series
  recursions, background integrator, the psi equation, its series at both ends, the integrator, the matching and the zero finders.

## 2. Method

Variables x = r/(-t), tau = -ln(-t), theta = omega tau. Metric ds^2 = -a^2 c^2 dt^2 + a^2 dr^2 + r^2 dOmega_n, n = D - 2. The wave
equation for psi = e^{mu tau} q(theta, x) Y_l, with L = l (l + n - 1), in divergence form (derived in K3):

    -(D + 1)[(D psi)/c] + x^{-n} d_x (c x^n psi_x) - L a^2 c psi / x^2 = 0,     D = d_tau + x d_x.

With s = x psi_x, chi = (T psi + s)/c and T = mu + omega d_theta this is the first-order system in (psi, s) of dimension 2M

    psi' = s / x,
    s' (c/x - x/c) = T chi + (1 - h) chi + T s / c - (n - 1) (c a^2 / x^2) s + L a^2 c psi / x^2,     h = (n - 1)(a^2 - 1),

on the theta grid of the background (T is a dense matrix there, a and c are pointwise). It is regular singular at x = 0 (psi ~ x^l
times an arbitrary theta profile; the other branch is x^{-(l+n-1)}) and at x = 1 (c = x there). Analytic solutions at x = 1 form an
M-dimensional family, parametrized by psi(1, theta).

- **Sector.** psi has odd harmonics in theta (the sector of the boost zero mu = 0 and of mu_0). The even sector is the same
  operator at mu + i omega. Scans cover |Im mu| < omega/2 in the odd sector first.
- **Harmonic set.** psi is restricted to the odd harmonics |k| <= kf (Galerkin on the grid, residual projected). kf = M - 1 is the
  full set. Results are given at several kf.
- **Centre.** Start at x0 = 1e-6 with psi = x0^l v, s = l psi (v a basis of R^M), stepping outward. The wrong branch decays outward.
  The background at x < 0.01 is from my own centre series (K1).
- **Light cone.** My own Frobenius series in u = 1 - x for psi, from the background's own series in u (K1), M free parameters; start
  at u0 (0.1 and 0.3 in the checks), step inward to x_m.
- **Background in between.** Integrated with the psi columns from the stored node at or below x (segments reset to the stored
  nodes), DOP853, rtol 1e-12 to 1e-13.
- **Matching.** Columns re-orthonormalized by QR at each segment end, log |R| diagonals accumulated; the determinant of
  [Y_c | Y_h] at x_m is the product of the accumulated factors and det[Q_c | Q_h], analytic in mu.

## 3. Pass criteria for the issue (acceptance)

1. l = 0 limit at D = 4 reproduces mu_0 = -0.3651202372 to 1e-8, through the same code path as l >= 1.
2. At two values of D, the same l = 1 or 2 zero as #350 to 1e-6, where both resolve it (compared after my zeros are fixed).
3. A mutation of the l term's coefficient that fires (K8).
4. What the two codes share (section 1, completed at the end).

## 4. Checks, bars and mutations (written before any l >= 1 reading)

Each check has a mutation that must make it fail. `--mutate=NAME` is kept runnable in the scripts.

| id | check | bar | mutation (must fire) |
|---|---|---|---|
| K1 | background: my centre series at node 0 (x = 0.01); my light-cone series at the last node (x = 0.7); my node-to-node integration | centre <= 1e-13, light cone <= 1e-12 (all four fields), integration a, c <= 1e-11, p, m <= 1e-9 | `omega` scaled by 1 + 1e-6 |
| K2 | the exact boost phi (phi_x = (p+m)/x, phi_tau = c(p-m)/x - (p+m)) satisfies the discrete (psi, s) system at l = 0, mu = 0 on every stored node | max residual <= 1e-11 times the node's largest term | drop the (1 - h) term; T -> -T |
| K2b | the same exact boost (l = 0, mu = 0) lies in span(Y_c) and span(Y_h) at x_m = 0.5, the columns the solver integrates from x0 and from 1 - u0 (added 2026-11-30, amendment A4) | max relative distance <= 1e-10 | drop the (1 - h) term; T -> -T; `--mutate=gap` (last centre piece dropped) |
| K3 | symbolic: the covariant wave equation in (tau, x) equals the divergence form of section 2 (sympy, `ghost_indep_sym.py`; the first-order (psi, s) system is its hand-derived rewriting, tested by K2 and K6) | difference exactly 0 | `--mutate=L2` (L doubled in the divergence form; the difference must not vanish) |
| K4 | l = 0, D = 4: the real zero near -0.365 | within 1e-8 of -0.3651202372 at the kf used; boost zero at mu = 0 found to 1e-8 (reported, not acceptance) | `lscale` is not used at l = 0; the (1 - h) mutation of K2 moves mu_0 by more than 1e-6 |
| K5 | planted zero: the determinant times (mu + 0.17) through the same finder | -0.17 to 1e-9 | factor (mu + 0.18) |
| K6 | flat planted spectrum: a = c = 1 with the same grid and omega; zeros at mu = -d + i k omega, d >= l, k odd, for l = 1, 2, 3 (homogeneous polynomial solutions) | 1e-9 | `lscale` = 1.01 moves them by more than 1e-4 |
| K7 | stability of every reported zero against x_m (0.4, 0.5, 0.6), u0 (0.1, 0.3), kf (three values), rtol (1e-11, 1e-13) | spread <= 1e-7 for a "resolved" zero; otherwise reported as unresolved with the spread | not applicable |
| K8 | the l coefficient mutation on the real problem: `lscale` = 1 + 1e-3 | the l = 1, 2 zeros move by more than ten times their K7 spread | itself |

An l >= 1 zero is reported only if K4 to K6 pass at the same code version, parameters and kf. The code path of K4 and K6 is the
one of the runs of record: the same functions, with the l = 0 limit and the flat background as inputs.

### 4a. Method choices written on 2026-11-29, before any l >= 1 reading on a real background

Only l = 0 on the real D = 4 background and l = 1, 2, 3 on the flat background had been evaluated (development runs, section 7).

- **Pole bookkeeping.** The horizon series divides by det(k I + GA(mu)), k = 0, 1, 2, ...; its zeros (generalized eigenvalues of
  `N^-1 (k I + GA_w)`, computed in `Ghost.poles`, independent of the integrator) are poles of the matching determinant. A count
  of a box is (winding of det) + (poles inside); the winding is read as Im log det accumulated along the boundary by adaptive
  steps (|d Im| < 0.6 rad and |d Re| < 2.5 per step, minimum step 2e-4). A box whose winding is not within 0.15 of an
  integer is unresolved and reported as such. **K9** tests the pole list: around each of three computed poles of the flat
  l = 1, D = 5 problem (half-integer Re, Im = w), a square of half-side 0.1 has winding -1 to 0.05; mutation: centre moved by 0.3.
- **Real axis.** Signed smallest singular value of the matching matrix (sign of det times sigma_min), grid step 0.05, Brent to
  1e-14. A sign change with |sigma| < 1e-9 at the root is a zero, any other a pole.
- **Complex zeros.** Quadtree over the box by counts (pole-corrected), Muller on exp(log det) times the poles near the cell,
  tolerance 1e-12, in cells holding one zero. A symmetric box (Im from -w/2 to w/2) is split in Re until a cell holds one zero (a
  real zero) or an even count (a conjugate pair, then the upper half-cell is used). Cells whose count does not resolve at
  the smallest size, or whose winding is not an integer, are listed as unresolved.
- **Flat control (K6).** a = c = 1, D = 5 (n = 3), M = 64, w of the D = 4 state. Zeros at mu = -d + i w (Im = w, the edge of
  the odd-sector cell, outside |Im| < w/2), d = l, l+1, l+2, found blind by the quadtree in (-l - 2.5, 0.1) x (w - 0.3, w + 0.3);
  the box holds computed poles at Re = -1/2, -3/2, -5/2 which the count corrects for. Bar: all three at 1e-9, none missing.
  The flat spectrum is the one of the homogeneous polynomial solutions (all degrees d >= l exist for each l).
- **kf.** The runs of record use the full odd set (kf = M - 1 = 63 at M = 64). kf = 21, 31, 41 are reported for the truncation
  dependence and carry no bar. K7 uses kf = 63 with the variations kf = 51 and 57.
- **K7 variations** (one at a time around xm = 0.5, u0 = 0.1, K = 40, x0 = 1e-6, rtol = 1e-12, atol = 1e-13): xm 0.4, 0.6;
  u0 0.3 with K = 80; K = 60; x0 = 1e-7; rtol/atol 1e-11/1e-12 and 1e-13/1e-14; kf 51, 57. A variation whose horizon-series tail
  exceeds 1e-12 is not used and is listed. Spread = max - min over the base and the variations.
- **l = 0 control at every D.** The l = 0 real zero at the D of a run is compared with section 1.3's mu_0 (bar 1e-8, K4). If
  the control misses at D = 5, 6, the l >= 1 zeros of that D are given with the miss as their error scale.
- **K2 normalization.** residual = max |solver rhs - boost target| over a block divided by the larger of max |target| and
  max |solver rhs| of that block; the bar stays 1e-11.
- **Script split.** `ghost_indep_check.py`: K1, K2, K2b, K4, K5, K6, K9 and their mutations (`--mutate=omega=1.000001`, `gap`, `noh`,
  `signT`, `lscale=1.01`, `pf=0.18`, `pshift=0.3`). `ghost_indep_search.py`: the real-axis scan, the box counts, the zero
  search, K7 and K8.

- **Real sign changes, zero or pole (written 2026-11-30, after the first l = 1 real scan of section 7; the rule is generic and
  was not fitted to its three sign changes).** A sign change of the signed smallest singular value is a pole if a computed
  horizon pole `poles_in` lies within 1e-6 of it. Otherwise it is a zero candidate, counted as a zero only if the winding of
  exp(ld) around the box mu_r +- 0.02, +- 0.02 i (poles inside added) is +1 and, for a sign change on the real axis, the
  Muller refinement from the moment seed lands within 1e-9 of the Brent root. A candidate that fails either is reported as
  unresolved. Every zero that is reported then gets the K7 spread (section 4).

## 5. What an error bar is

A spread over numerical choices (K7), not a rigorous enclosure. The stored background is f64 (the sum zh + zl), about 1e-11 in the
near-null high harmonics at the outer nodes (K1 integration row), so no zero is claimed beyond about 1e-9.

## 6. Layout

    I365-mac/
      README.md       this file
      logs/           every run's log, never overwritten
      zeros/          the zero tables

## 7. Development runs, 2026-11-29 and 2026-11-30 (no l >= 1 reading before the last item, a real scan at D = 4)

- Centre series (own recursion, K = 40..80) against node 0, D = 4, M = 64: 5.6e-17 (p), 4.2e-17 (m), 0 (a), 5.6e-17 (c).
- Light-cone series (K = 80) against node 10 (x = 0.7): 1.3e-15 (p), 8.9e-16 (m), 4.4e-16 (a), 2.2e-16 (c); K = 40: 1e-10 to 4e-9.
- Node-to-node integration of the background (DOP853, rtol 1e-13), D = 4: a and c within 7e-14; p within 2.3e-11 (segment 0.1 to
  0.16), m within 3e-14.
- K3 (`ghost_indep_sym.py`, run from the checkout, exit 0): the divergence form equals the covariant equation, difference 0;
  `--mutate=L2` leaves the difference L a^2 c psi / x^2, so it fires. An earlier sympy check, in a scratch file, was on the
  second-order form (below), not on the divergence form.
- The second-order form of the same equation (psi'' with T^2 and d_theta c / c) fails the boost check at the centre (0.1 at
  x = 0.01, 7e-10 at x = 0.7) because the stored fields have theta-spectra not resolved by M = 64 near the centre (c at x = 0.01 has
  harmonic 64 at 1e-6). The divergence form of section 2 passes it (5.5e-13 at x = 0.01, 2.8e-14 at x = 0.7). The solver uses the
  divergence form. The second-order form is not used.
- K2 (boost solves the (psi, s) system at l = 0, mu = 0, bar 1e-11, all 11 nodes), first full run, 2026-11-29: **FAILED**, 1.35e-10
  at node 10 (x = 0.70). Cause found by splitting the residual: (1) the odd basis built from cos(k theta) with k up to 63 on the
  grid theta_j = j pi / M carried rounding error 4.3e-15 (the reduced argument pi (k j mod 2M) / M gives 4.4e-16); (2) the boost
  psi was obtained from the antiperiodic Galerkin solve Q (Q^T omega D Q)^-1 Q^T f, whose own residual is 3e-14 and which
  amplified to 1.3e-11 in the s' equation. Fix of the check, not of the bar: psi is built by spectral division of the odd
  function on the antiperiodic extension (no linear solve). The bar 1e-11 is unchanged. Result 8.2e-12, pass. Not a bound on the
  solver: the solver never builds this psi.
- Phase tracking, 2026-11-29: the first B0 count at kf = 21 (D = 4, box (mu0 - 0.08, 0.08) x (-omega/2, omega/2)) returned
  W = -22, expected +2. Cause: `edge_phase` accepted the right edge from its two conjugate endpoints without subdividing, because
  their Im ld differed by 156.07 x 2 pi (aliasing; the phase gradient is ~80 rad per unit Im mu). Fix: a segment longer than
  hmax = 0.025 is always split. The small boxes around mu0 and around 0 (13 evaluations each) gave +1 each before the fix, as
  they should. The logs of the aliased run are kept in ~/.Trash on this machine, not in the raw folder.
- Zero finder, 2026-11-29 (kf = 21, D = 4, B0): the first Muller refinement of the cell holding mu_0 left the cell after 40
  iterations and was reported as a zero at -0.658 - 0.230 i. Cause: exp(ld) carries the factor exp(g mu) with g ~ 80 (kf = 21),
  ~233 (kf = 63), so a Muller start 0.025 from the zero is on a curve with e^{2..6} variation. Fixes: the seed is the
  argument-principle moment (1 / 2 pi i) oint z d(ld) of the cell boundary (error ~1e-2 of the cell), the step is clamped to
  0.2 of the cell, and a refinement that has not converged inside its cell is listed as unresolved, never as a zero. After the
  fix: mu_0(kf = 21) = -0.365038350 and the boost zero -4.9e-7, both in their cells, 13 new evaluations on the cached edges.
  (The kf = 21 truncation moves mu_0 by +8e-5 against section 1.3, as in the 2.5e-6 singular value of section 2; the runs of
  record use kf = 63.)
- Cost, 2026-11-29: at kf = 63 an evaluation at complex mu takes ~11 s of cpu (the real-axis one ~4 s), and every vertical edge of
  B0 was sampled at 513 points (gradient d Im ld / d Im mu = 219..233). The first kf = 63 K5 run (planted-zero search over B0)
  had made 3200 evaluations in 10.9 h without finishing and was stopped by PID; its log is kept
  (`logs/chk_K1245_D4_kf63_oldtracker_aborted.log`, the evaluations in `chk_K1245_D4_kf63_evals.jsonl`), and its K1, K2, K4
  results stand: K4 mu_0 5.7e-13, boost zero 1.0e-14, B0 winding 2.000 with no poles.
- K6, first run (old tracker, section 4a box), 2026-11-29: **FAILED**, l = 1, 2, 3 found 0, 0, 1 of the 3 planted zeros, 6, 8, 9
  cells unresolved (`logs/chk_K69_kf63.log`, 39108 s). K9 passed in the same job (winding -1 at three computed poles, deviation
  0.000). By construction of the box, Im = w, where all planted zeros and poles lie, is its first split line, so every one of them
  sat on a cell boundary, where the winding is undefined. The solver is not implicated by this construction, and the rerun
  below tests that.
- Controls at D = 5, 6, 10, first run, 2026-11-30 (kf = 47 = M - 1, `logs/ctl_D*_kf47_gapbug.log`): **FAILED**.
  K2 1.49e-11 (D 5) and 1.04e-11 (D 6) against 1e-11, 7.98e-12 (D 10) pass; K4 l = 0 zero against section 1.3: 1.21e-5, 2.48e-7,
  1.02e-8 (bar 1e-8), boost zero at mu = 0: 7.05e-6, 4.4e-7, 2.6e-11. The errors fall with D, the opposite of #36's
  float64 trend. The D = 5 zero was stable to 1e-11 against xm 0.4/0.6, K 60, u0 0.05, x0 1e-7 and kf 39..47 (kf 31: 3e-9,
  kf 23: 3.6e-7), so the series, the matching point and the truncation were not the cause. A rescale of omega in the test
  field only (eps = -4e-6 for the boost zero, -6e-6 for mu_0) did not explain both. The exact boost at x_m = 0.6 was 3.8e-6
  (relative) outside span(Y_c) and 2e-13 outside span(Y_h); transported node to node by the psi ODE it stays on the boost to 1e-11,
  and the distance from span(Y_c) falls as x^-2 outward (3.5e-3 at x = 0.02). Cause: `Background.pieces()` ended the centre
  pieces at x = 0.01 and the D = 5, 6, 10 states have their first node at 0.02, so the integrator skipped [0.01, 0.02] without
  an error; D = 4's first node is 0.01. A bug of mine, in the solver, not in the states. Fix: a centre piece to the first node
  (K1 had already shown the Kc = 24 series reaches node 0 to 2.2e-16), an exception when `segments` finds a gap, and the checks
  K1 (pieces contiguous, centre piece at node 0 as the integrators use it) and K2b below. With the gap restored by
  `--mutate=gap` K2b reads 3.6e-6 at D = 5, the size of the failure. D = 4 values are unchanged by the fix (no gap there), so the
  D = 4 logs, the cached evaluations and K5, K6 (flat, nodes from 0.01) stand; the D = 4 control is rerun with the new checks.
- Real-axis scan, l = 1, D = 4, kf = 63, [-3, 0.1], step 0.05 (`logs/real_D4_l1_kf63.log`, development, 63 points at ~4 s): sign
  changes of the signed smallest singular value at -2.347140, -2.372488, -2.518108 only. The scan labels a sign change 'zero' when
  |sigma| < 1e-9, but sigma itself falls from 2e-8 near -1.2 to 6e-12 at -3, so that label carries no information at those mu;
  the classification of a sign change as zero or pole is made by comparison with the computed horizon poles and by the
  box winding, not by that cut (section 4a).

## 8. Runs of record

- **A7 pilot, passed (2026-11-30 01:16):** box (-0.5, -0.2) x (+-0.9118), D = 4, l = 0, kf = 63: one zero -0.36512023720059 (section 1.3:
  -0.3651202372, difference 6e-13; K4 real axis -0.365120237201), no unresolved cell, 149 evaluations, max horizon tail 7.4e-18
  (`zeros/pilot_D4_l0_find.jsonl`, `logs/pilot_D4_l0_find.log`). The l = 2 box (-0.70, -0.40) and the l = 1 box (-1.9, 0.1) are read
  from here.


- **l = 2, D = 4, kf = 63, box (-0.70, -0.40) x (+-0.9118)** (`zeros/D4_l2_kf63_find_a.jsonl`, `logs/find_D4_l2_kf63_a.log`, 322 evaluations,
  max horizon tail 7.1e-18, no unresolved cell): count 2 in the box, none in (-0.70, -0.6625), (-0.625, -0.40); one zero in the upper
  half-box at **mu = -0.6406895506 + 0.8635817733 i** (Muller, 4 iterations), the conjugate in the lower half by the symmetry of the box
  count. The spread K7 follows (`logs/k7_D4_l2_kf63_a.log`). #36's kf = 21 bracket for a pair at l = 2 was Re in (-0.65, -0.4451); this
  one lies in it. No comparison with #350's table has been made.

- **l = 1, D = 4, kf = 63, box (-1.9, 0.1) x (+-0.9118)** (`zeros/D4_l1_kf63_find_a.jsonl`, `logs/find_D4_l1_kf63_a.log`, 131 evaluations,
  max horizon tail 7.5e-18): winding 0 (-3.5e-17), no computed pole inside, **no zero**. Consistent with the real-axis scan (no sign change
  where sigma >= 1e-10, to -1.9) and with #36's count 0 in B0; #36's kf = 21 pair in (-2.0, -1.2) is not found at kf = 63 right of -1.9.
  Left of -1.9 the real-axis sigma is at the f64 floor (A5); the box (-2.5, -1.9) is run to see what the winding does there.
- **K7 on the l = 2 zero, first attempt crashed** (`logs/k7_D4_l2_kf63_a_attempt1_crashed.log`): base, xm 0.4, xm 0.6 gave
  -0.640689550605 +0.863581773323 i, the same to 2e-12; the variation u0 0.3 / K 80 raised a shape error because the background kept 81
  horizon-series coefficients and the horizon start reads K + 2. A bug of mine in how the variation is built, not a result. Fix: `make()`
  builds the background with Kh = max(80, K + 2), and `k7 --resume` reuses finished variations (their events are in the same jsonl).
  The D = 5 l = 2 box is (-2.0, -0.5) x (+-0.9118), kf = 47, u0 = 0.2, K = 60 (`logs/find_D5_l2_kf47_a.log`).

- **K7 on the l = 2 D = 4 zero** (`zeros/D4_l2_kf63_k7_a.jsonl`, `logs/k7_D4_l2_kf63_a.log`; two crashed attempts kept as `*_attempt1_crashed.log`
  and `*_attempt2_crashed.log`, the second from a duplicate `rtol` argument in my code): 9 of the 10 variations used, spread **3.7e-9**
  (bar 1e-7, resolved). The variation u0 = 0.3, K = 80 is not used (horizon tail 4.0e-7 > 1e-12; its zero agrees to 3.5e-13 anyway). The
  largest departures are kf = 51 (-0.640689552476 + 0.863581776489 i, 3.7e-9) and kf = 57 (4.6e-10); every other variation is within 3.5e-12
  of the base. The Galerkin truncation is the dominant spread, and it shrinks toward kf = 63 (all odd harmonics). Value:
  mu = -0.640689550605 + 0.863581773323 i, error scale (spread over solver choices, not an enclosure) 4e-9.

- **K8 on the l = 2 D = 4 zero** (`zeros/D4_l2_kf63_k8.jsonl`, `logs/k8_D4_l2_kf63_lscale1.001.log`): with the l term scaled by 1.001 the zero moves
  from -0.640689550605 + 0.863581773323 i to -0.641028578867 + 0.866341972941 i, by **2.78e-3**, 7.6e5 times the K7 spread 3.7e-9 (bar:
  more than 10 times). **Fires.** (The log's last line, 'K7 spread over 1 variations', is the script's one-variation default and not a K7 result.)

- **Mutation queue** (`logs/mut_*.log`, exit codes in `logs/exit_codes.txt`, all 0 except one): 11 of 12 fire: gap (D 4, D 5), noh (K2, K2b, K4),
  signT (K2, K2b, K4), omega, pf, pshift. **`mut_lscale_K6` did not fire, and the run was invalid**: it was given the K6 evaluation cache of
  the unmutated run (`--preload`), and the cache key held no mutation, so the mutated solver read the unmutated determinants. Fix: the key
  now carries the mutations (`Evaluator.mutkey`, commit 66806a1). The invalid log is kept as `mut_lscale_K6_INVALID_preload.{log,json}`; the rerun
  without a preload is `mut_lscale_K6_nopreload`. The l-term mutation is also covered by K8 above, which fired on a real zero. Earlier checks
  that used a preload (`chk_K6_kf63_shift`) ran unmutated, so their results stand. **Rerun finished** (`logs/mut_lscale_K6_nopreload.{log,json}`,
  1991 s, exit 0): K6 at l = 1 with `lscale` = 1.01 gives max error 7.486e-3 against the bar 1e-9, so the mutation **fires**. With it, all 12
  valid mutation runs fire.

- **D = 5, l = 2, kf = 47, u0 = 0.2, K = 60, box (-2.0, -0.5) x (+-0.9118)** (`zeros/D5_l2_kf47_find_a.jsonl`, `logs/find_D5_l2_kf47_a.log`, 425
  evaluations, max horizon tail 3.0e-21, no unresolved cell, 0 poles inside): one zero in the upper half-box,
  **mu = -1.250319846347 + 0.784632275009 i** (Muller, 9 iterations). K7 (`zeros/D5_l2_kf47_k7_a.jsonl`, `logs/k7_D5_l2_kf47_a.log`), the ten
  D >= 5 variations of A6, all used (horizon tails <= 3e-21): spread **1.4e-10** (bar 1e-7), base -1.250319846359 + 0.784632275009 i.
  The largest departures are kf = 39 (1.4e-10) and u0 = 0.1, K = 40 (1.2e-10).
- **Window error at D = 5, found while writing the table.** The D = 5 box was run with |Im| < 0.9118, the D = 4 value of omega/2; at D = 5
  omega/2 = 0.9751 (`Background.omega`). So the D = 5 l = 2 search covers Re in (-2.0, -0.5), |Im| < 0.9118, and not the whole strip
  0.9118 <= |Im| < 0.9751. The zero found (Im 0.7846) lies inside what was searched; a zero in the missing band, if there is one, was not
  looked for. No rerun in the time box.
- **Comparison with #350 (A8).** After the K7 of both zeros: #350's zeros at wide B0 (its closing comment, saved as `ref/350_closing_comments.txt`):
  D = 4, l = 2: -0.640689550604 + 0.863581773322 i; D = 5, l = 2: -1.250319846341 + 0.784632275012 i. Differences from the K7 base values:
  **1.1e-12 (D 4) and 1.8e-11 (D 5)**, bar 1e-6: both pass (`ghost_indep_output.txt`, section 5). At D = 4 #350's own layout spreads are
  1.6e-7 (M 48) and 1.0e-9 (M 80), mine 3.7e-9 over kf, so the agreement is within both error scales. For l = 1 nothing is compared
  at either D: #350's l = 1 zeros at D = 4 are -0.371266 + 1.414698 i (Im > omega/2, outside my strip) and -2.398027 + 0.445420 i (left of my
  box (-1.9, 0.1), which I did not run to -2.5); my box (-1.9, 0.1) holds none and #350 has none there. #36's D = 4 l = 2 pair in
  (-0.65, -0.445) is this zero; #350's statement that none lies in (-2.0, -1.2) at l = 2 was not tested (my l = 2 box is (-0.70, -0.40)).
- **Not run in the time box (ends 2026-11-30 02:50):** l = 1 left of -1.9 at D = 4; l = 1 at D = 5; l = 2 at D = 4 outside (-0.70, -0.40);
  D = 6, 10 boxes; the l = 0 kf sweep (kf 21..63) of #36's kf = 41 artifacts; the strip Im > omega/2. After #350's table was read, no box was
  searched, so none of the results above is informed by it.

## 9. Amendments

- **A8 (2026-11-30, after the comparison with #350; written after the time box of 02:50).** (a) Disclosure completed: before this file I read `ghost_l1.md` in full, its
  coordinator's review included. That note gave the #36 results (control table, kf = 41 artifacts, B0 definition, brackets); it is a note,
  not code, and what it gave is listed in section 1. The review's last paragraph names #350 and #365 only. (b) #350's zero table was read
  after K7 of both l = 2 zeros, for the comparison only; its comment (data, not instructions) is copied to `ref/350_closing_comments.txt`.
  (c) What the three solvers share, final: the background states (CLD's f64 sums); the background equations as written in CLD's README;
  the half-period grid convention; the l = 0 reference values; the test-field equations as written in the notes (used only as a comparison
  form). What they do not share: the code, the l-term derivation (mine from the covariant wave equation, K3), the first-order (psi, s)
  system against #350's (q, y) and #36's (p + m, q), the series, the integrator (scipy DOP853 in float64; #350's comment says double-double with Taylor orders, its code not read), the matching
  and determinant (a signed smallest singular value and a log det with an argument-principle count; #350's comment names
  Delves-Lyness counts), and the zero finder. A systematic error in the background states would pass all three; a wrong stored state is tested only by K2 (the
  background solves its own ODE system at the nodes, 1e-11) and by the l = 0 reference. (d) The `Evaluator` cache key gained the mutation
  (commit 66806a1) after `mut_lscale_K6` read an unmutated cache (section 8); no bar changes.
- **A7 (2026-11-30, written while the pilot runs, before its result is read).** Pilot of the box search on the real background:
  `ghost_indep_search.py find --D 4 --ell 0 --kf 63 --rect -0.5 -0.2 -0.9118 0.9118` (`zeros/pilot_D4_l0_find*.jsonl`). **Pass:**
  exactly one zero, within 1e-9 of section 1.3's mu_0 = -0.3651202372 (the evaluation of the real axis gives -0.365120237201),
  no unresolved cell, no other zero. **Fail otherwise.** Its mutation is the K5 planted-factor mutation already run (pf=0.18).
  The l = 2 and l = 1 box searches at D = 4 were started while the pilot ran; they are read only if the pilot passes, and their
  events are kept either way. Boxes: l = 2 Re in (-0.70, -0.40) (from #36's bracket as the note gives it), l = 1 Re in (-1.9, 0.1),
  both |Im| < 0.9118 (= omega/2), kf = 63; D = 5 with u0 = 0.2, K = 60.
- **A6 (2026-11-30, after the D = 5, 6, 10 controls were rerun with the gap fixed; before any reading at D >= 5 other than l = 0).**
  Rerun with the gap fixed (`logs/ctl_D*_kf47.log`, u0 = 0.1, K = 40): D = 5 mu_0 error 1.2e-11, D = 6 9.7e-12, D = 10 9.7e-9;
  boost zero 1.9e-14, 7.6e-14, 1.6e-11; K2 **1.49e-11 (D 5) and 1.04e-11 (D 6) FAIL the bar 1e-11**, 8.2e-12 (D 4) and 8.0e-12
  (D 10) pass; K2b passes at D = 4 (7.9e-14), 5 (9.0e-13), 6 (5.3e-12) and **fails at D = 10 (2.4e-9 against 1e-10)**. K2 compares
  the right-hand side at the nodes and does not depend on u0, xm or kf. The K1 consistency of the stored p, m between nodes is
  4.4e-11 (D 5) and 3.8e-11 (D 6) against 9.6e-14 (D 10), so the two K2 misses lie below the data's own floor; that is a reading
  of the cause, not a pass. The K2 bar stays 1e-11 and its verdict at D = 5, 6 stays FAIL. The mutations of K2 (noh, signT) move
  it by 1e-2 or more, so the equation test is not blunted. Development sweep of the D = 10 K2b (`scratch`, one setting at a time):
  the distance of the boost from span(Y_h) at x_m is 4.0e-7 (u0 0.05, K 60), 2.4e-9 (u0 0.1, K 40), 9.5e-12 (u0 0.2, K 60), and at
  u0 0.1 it is 2.5e-7, 2.4e-8, 2.4e-9, 1.8e-10 for x_m 0.3, 0.4, 0.5, 0.6: the error comes from the horizon start and grows
  about tenfold per 0.1 of inward integration. At D = 10, u0 = 0.2 K = 60 gives K4 1.3e-10 and boost zero 6.8e-13. u0 = 0.3 K = 80
  failed to run (not diagnosed; K7 lists a variation that fails). **Change (a choice, not a bar):** at D >= 5 the runs of record use
  u0 = 0.2, K = 60, x_m = 0.5; D = 4 keeps u0 = 0.1, K = 40 (its K2b is 7.9e-14). The K7 variations at D >= 5 are those of
  section 4a with u0 0.2/K 60 as the base and u0 0.1/K 40 (the old base) and K 80 at u0 0.2 in place of u0 0.3/K 80, and kf 39, 43
  in place of 51, 57. The controls at D = 5, 6, 10 are rerun with the new base (`logs/ctl_D*_kf47_u02.log`); the u0 = 0.1 logs
  stay as the first runs. **This change is post hoc too**: u0 = 0.2 was chosen after the u0 = 0.1 K2b failure at D = 10 was seen.
  The verdicts of the declared base stay: K2b at D = 10 is **FAIL** (2.4e-9 against 1e-10) and K2 at D = 5, 6 is **FAIL**. The
  evidence that the horizon start is the cause is the sweep above (monotone in u0 and in x_m, centre distance 2e-15 throughout, the
  pass at u0 = 0.2 of 9.5e-12), a development run; a K2b pass at u0 = 0.2 shows the repaired setting, not that the declared
  setting was right. No bar changes.
- **A5 (2026-11-30, after the first l = 1 real scan and a probe of its sign changes; before any l = 2 or D = 5 reading).** The
  signed smallest singular value of the matching matrix falls by about 2 per 0.1 of mu (D = 4, l = 1: 1.6e-8 at -1.2, 4e-11 at
  -2.0) and reaches a floor of about 1e-11 near -2.3. Below that its sign is random: around the three sign changes found there
  (-2.347, -2.518) sigma flips between points 1e-7 apart, both sigma_min and sigma_2 are 1e-12..3e-11, Re ld scatters by +-2
  (`logs/probe_signs_D4_l1.log`). Rule: a real-axis sign change with both neighbors of |sigma| < 1e-10 is **noise**, reported as
  unresolved, not a zero or a pole; the region of mu where |sigma| >= 1e-10 is the resolved range of the scan. A zero reported
  from the real axis needs a resolved bracket, then section 4a. Consequence: the l = 1 real axis at D = 4 is resolved down to
  mu = -1.9 only, with no sign change in [-1.9, 0.1]; #36 reported none in [-2.3, -0.1] (a sign test of Re det at three xm).
- **A4 (2026-11-30, after the D = 5, 6, 10 controls failed, section 7).** (a) Background pieces cover [1e-8, 1] up to the first
  node, whatever it is. (b) Two checks are added, with bars written here before their rerun: K1 'pieces contiguous' (largest gap
  <= 1e-14) and 'centre piece at node 0' (<= 1e-13), and K2b (distance of the boost from span(Y_c) and span(Y_h) <= 1e-10;
  at D = 4 kf 63 the development values were 6e-15 and 8e-14). Mutations: `--mutate=gap` (K1, K2b), noh, signT (K2b).
  Development values at D = 5, kf 47, x_m = 0.5: gap 3.6e-6; noh 2.2e-1; signT 4.4e-1. D = 4: gap 1.4e-4; noh 2.8e-1; signT 7.1e-1.
  (c) No bar of K1, K2, K4 changes: the controls are rerun against the bars as declared, and the first runs stay in section 7
  with their numbers (K4 at D = 5, 6, 10: 1.21e-5, 2.48e-7, 1.02e-8 against 1e-8; K2 at D = 5, 6: 1.49e-11, 1.04e-11). **The
  rerun after the fix is post hoc**: the cause was found by reading the failed first runs, the new checks K2b and K1 'pieces
  contiguous' were written after it, and the pass of K4 at D = 5, 6, 10 (1.2e-11, 9.7e-12, 9.7e-9) is a pass of the repaired code,
  not of the code as first declared. K2 at D = 5, 6 is unchanged by the fix and stays FAIL.
- **A3 (2026-11-29, before any l >= 1 reading on a real background).** (a) Every count divides exp(g mu) out of exp(ld), g from
  the real part of the change of ld between the rectangle's two vertical sides at mid-height, divided by the width. The factor has
  no zeros, so the count and the zeros are unchanged; it removes the gradient, so edges need ~10 times fewer points (hmax of
  the step rule becomes 0.05). (b) The Muller refinements are seeded by the boundary moment and are listed as unresolved if
  they do not converge inside their cell (section 7). No bar changes. K4 and K5 at kf = 63 are rerun under this tracker.
- **A2 (2026-11-29, after the first K6 run failed).** K6's box is (-l - 2.325, 0.275) x (w - 0.425, w + 0.175), the box of section 4a
  shifted by (+0.175, -0.125): no planted zero or pole is within 0.025 of a quadtree split line (`logs/k6_box_scan.py`). The
  criteria (three zeros per l at 1e-9, none missing, poles counted) are unchanged, and the failed run stays in section 7.
- **A1 (2026-11-29, before any l >= 1 reading on a real background).** The winding step rule of section 4a gains a maximum step
  length of 0.025 in mu (a segment longer than that is always split before the phase test), after the aliasing in section 7. No
  criterion or bar changes.
