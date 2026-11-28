# I176-rpi5: L_K M = 0 for three mixed-sign scalars at lambda != 0 on the wall, arbitrary profile (criteria, runs, logs)

Machine rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB). Issue https://github.com/nmoinvaz/negative-mass/issues/176.
Branch `wip/i176-three-scalars-lambda`, script `notes/warp/three_scalars_lambda.py` (first commit dfdb179, the code the runs of record use).
This README was written before the runs of record. Dev runs are in `dev/` and `logs/dev_*`, and are not records.

## Method

1. M = R - lambda g has rank 3 with lambda != 0. R(e_phi, .) = 0 and R_33 = 0, so M = N (+) (-lambda rho^2 dphi^2) with N = R_3 - lambda
   diag(-1, 1, 1) of rank 2 on the orbit space (t, xi, rho), and the kernel K lies in it (frame K = (k0, k1, k2)).
2. M K = 0 as a field gives M_cb d_a K^c = -K^c d_a M_cb, so (L_K M)_ab = -K^c (d_a M_bc + d_b M_ac - d_c M_ab). It has no dK and no
   dlambda from the implicit function theorem. d_xi lambda, d_rho lambda are unknowns tied by K^b K^c d_a M_bc = 0 (contract d_a (M K) = 0
   with K). Hand lemmas (proved), in the note.
3. The system at one point: unknowns the jets u_k = r^k w^(k) (k <= 3), lambda, (lx, ly) = d lambda, K in P^2. Equations: N K = 0 (3),
   K K d M = 0 (2), L_K M = 0 (10 components, 7 nonzero). Weights r = 1, W_k = -k, lambda = -2: r = 1 loses nothing (check `wall_weights`).
   Saturations: s u1 = 1, t m_ii = 1 with m_ii a principal 2 x 2 minor of N in the chart K_i = 1 (rank N = 2), l lambda = 1. The charts
   K_0 = 1, K_1 = 1, K_2 = 1 cover P^2.
4. Singular 4.4.1, `std` modulo primes p = 32003, 65521, 1000003, 2147483629 (never over Q: `std` over Q of the one-angle ideal did not finish in
   10 min in dev). One angle (c, S) with rational c, S: zero-dimensional, 12 solutions in the dev runs (p = 32003).
5. Angles: c = cos theta, S = sin theta. Generic angles (c != 0, pairwise different c^2): a (3/5, 4/5), b (4/5, 3/5), f (5/13, 12/13),
   h (8/17, 15/17), i (12/13, 5/13), j (7/25, 24/25), k (20/29, 21/29), m (9/41, 40/41), n (28/53, 45/53), o (11/61, 60/61),
   q (33/65, 56/65), r (16/65, 63/65), v (36/85, 77/85), w (13/85, 84/85). g = (-3/5, 4/5) is the mirror of a (c -> -c: same solution set,
   because the system is invariant under c -> -c with k2, lx -> -k2, -lx); e = (0, 1) is the equator, where the dev run is positive dimensional.
6. Pairs: for each angle the elimination ideal in u0..u3 of the ideal (chart 1; chart 0 must equal it) is the set U_theta of jets. A jet with
   u1 != 0 and L_K M = 0 on an interval of theta lies in U_theta for all but finitely many theta of the interval, so in two of them.
7. Generic angle: with k2 = S c kap, lx = c X, ly = S Y every equation is, after dividing out the common power of c and S, a polynomial in
   z = c^2 (parity, asserted). With z a ring variable the variety V(I) in the (u, lambda, X, Y, K, saturation, z)-space has dimension 1 in the dev
   run (chart 1: 456 s). A component of dimension 1 is a curve over the z-line or lies in one fiber z = z0, and only finitely many are of the second
   kind, so the fiber over every other z is finite. The ideal over F_p(z) (`ring (p,z)`) did not finish in dev in 30 min.
8. Profile consequence (by hand). If w is C^3, w' != 0 on a subinterval, and L_K M = 0 on a box in (r, theta) off the axis, then at a
   fixed angle theta_1 of the box with a finite fiber, u(r) lies in the finite set U_theta1 for every r of the box; u is continuous, so constant,
   so u0 = w and u1 = r w' are constant and w' = 0. Contradiction.

## Planted cases (before the wall)

- P2 (cosh warp, lambda = -3): M = R - lambda g in the sheared coordinates of three_scalars.py, K from the adjugate, L_K M = 0 by the Christoffel form
  and by the Lie derivative. D2 (warp off shell): L_K M != 0 by both, equal to each other.
- The wall's system at the exact points of #77 and random jets against `lie_numeric` (finite differences of M as a field at 120 digits): L_K M and K(lambda).
- Two real solutions of the one-angle system (angle a, chart 1), refined at 80 digits, against `lie_numeric`: L_K M = 0 there, and not at u3 + 1/1000.
- Singular side: the same angle twice and the mirror pair (a, g) must intersect (known non-empty); `nosat` records show each saturation removes a component.

## Criteria (each can fail; none is changed after seeing data)

| id | check | pass condition |
|---|---|---|
| K1 | `planted_pass` | P2: M K = 0, L_K M = 0 by both routes |
| K2 | `planted_reject` | D2: M K = 0, L_K M != 0 by both routes |
| K3 | `formula_direct` | Christoffel form = Lie derivative, P2 and D2 |
| K4 | `wall_weights` | every equation scales as r^m, exact |
| K5 | `wall_vs_fd` | >= 15 roots at 11 exact points: relative L_K M and K(lambda) differ from `lie_numeric` by < 1e-40, smallest L_K M relative size > 1e-3 |
| K6 | `pointwise_solutions` | two real solutions at angle a: residual < 1e-60, L_K M < 1e-40 by `lie_numeric`, at u3 + 1/1000 > 1e-6 |
| K7 | `sing_inputs` | every Singular input equals the one the script generates (sha256), rc 0 |
| K8 | `one_angle` | chart 1: dim 0 and 12 solutions at the 14 generic angles and g, 4 primes; equator dim recorded |
| K9 | `chart_cover` | chart 2 unit at those angles; chart 0 dim 0 and 12 solutions |
| K10 | `k2_lx` | k2 and lx in the ideal at those (prime, angle) pairs |
| K11 | `pairs_disjoint` | all 105 pairs of {14 generic, e} empty at each prime; mirror pair and 16 self pairs non-empty; chart 0 = chart 1 |
| K12 | `zvar_generic` | z a variable, p = 32003, 65521: dim 1 in charts 0, 1, unit in chart 2 |
| K13 | `z_spec` | z-system at z = c^2 of a, b, f equals the one-angle ideal's dim and degree (charts 1, 2), p = 32003, 65521 |
| K14 | `saturations_needed` | without s u1, without the minor, without l lambda: dim >= 1 (p = 32003, angle a) |

Verdict rule. K1 to K14 all pass: no jet with u1 != 0 and lambda != 0 satisfies L_K M = 0 on an interval of theta, *numerical evidence* (modular).
K8 or K12 fails: some generic angle has infinitely many jets; report it, no verdict of non-existence. K11 fails: report the common jets and try
them against the full closure (all four stages of `three_scalars.py`). A check that fails is reported, not changed.

Status words: hand lemmas *proved*; K1 to K6 *checked symbolically* (exact, or 60 to 120 digit); K7 to K14 *computed* modulo primes, which is *numerical evidence*.
The passage from F_p to Q is not made: the evidence is the agreement of four primes.

## Controls (`--mutate=NAME`), computed in a dev run before being declared

The dev run used `--raw` on a scratch folder with 8 angles (a, b, f, h, i, j, g, e), the 4 primes for K7 to K11 and p = 32003 for K12; the
effects of `zspec-read` and `nosat-read` were computed on their own records. "Failed" is the list of failed checks of that run.

| `--mutate=` | change | declared target | failed in dev |
|---|---|---|---|
| `lie-sign` | the last term of the L_K M form gets the opposite sign | K3, K5 | `formula_direct`, `wall_vs_fd`, `pointwise_solutions` (P2 stays silent: its terms vanish one by one) |
| `p2-offshell` | the block that must pass is built from D2's warp | K1 | `planted_pass` |
| `d2-onshell` | D2's warp is put on shell | K2 | `planted_reject` |
| `wall-dE` | w frozen in the coordinate frame, d w dropped from d M | K5, K6 | `wall_vs_fd`, `pointwise_solutions` |
| `weights-bad` | lambda has weight -1 | K4 | `wall_weights` |
| `sys-drop` | the u3 terms of the (t, t) equation dropped | K6, K7 | `pointwise_solutions`, `sing_inputs` |
| `sat-off` | the generated input has no s u1 | K7 | `sing_inputs` |
| `one-equator` | angle a read from the equator's record | K8 | `one_angle` |
| `chart-read` | chart 2 read from chart 1 | K9 | `chart_cover` |
| `mem-read` | membership read from chart 2's unit record | K10 | `k2_lx` |
| `pairs-self` | every pair read as (a, a) | K11 | `pairs_disjoint` |
| `zvar-swap` | chart 2 of the z-system read from chart 1 | K12 | `zvar_generic` |
| `zspec-read` | the z-system reference read from the equator's record | K13 | `z_spec` |
| `nosat-read` | the no-saturation records read from the record with all three | K14 | `saturations_needed` |

In the dev run `zvar_generic` also failed in the controls that ran before its logs existed; that is the state of the dev run, not an effect.

## Dev runs (not records)

| name | what | result |
|---|---|---|
| scratch `dev4` | two angles (a, b), 14 variables, `std` mod 32003 | stopped by its own 600 s limit, no verdict |
| `dev_pvar_c1_p32003` | tau = tan(theta/2) as a variable, degree 14 | stopped by me with `systemctl --user stop` after about 4 min |
| `dev_pcs_c1_p32003` | (c, S) variables with c^2 + S^2 = 1 | stopped by me after about 3 min |
| `dev_zpar_c1_p32003` | z-system over F_32003(z) | 30 min limit, rc 124, 1.3 GB, no verdict |
| `dev_zblk_c1_p32003` | z last in a block order, leading x-monomials | 30 min limit, rc 124, 1.4 GB, no verdict |
| `dev_zvar_c1_p32003` | z a ring variable | rc 0, `RES dim 1 size 529`, 456 s |

## Runs of record

Started 2026-11-28T19:51:49Z (UTC), ended 20:13:41Z, two transient units (`nm-i176-compute`, `nm-i176-zvar`), one Singular process each at nice 10 with
`OOMScoreAdjust=500`; the inputs were generated by commit dfdb179 of the script. Then the verify run (`nm-i176-verify`, `logs/verify_run1.out`,
`.rc` 0, 20 min): 14 of 14 checks pass and 14 of 14 controls fire. The verify run used commit 1ca148b, which changes the docstring and drops two unused
imports only (the note and the output are f8f3f53); it compares the sha256 of every stored input with the one it generates, so the inputs are the same.

| case | runs | result | time per run | peak |
|---|---|---|---|---|
| `one_*` | 192, rc 0 | chart 1 dim 0 and 12 solutions at 60 of 60 (p, angle) pairs, equator dim 3 at 4 of 4; chart 2 unit; chart 0 = 12; k2, lx in the ideal at 60 of 60 | 0.1 to 8 s | 35 MiB |
| `pairs_*` | 4, rc 0 | per prime 119 empty, 17 non-empty (16 self, (a, g)), chart 0 = chart 1 at 16 of 16 tags | 144 to 162 s | 39 MiB |
| `zvar_*` | 6, rc 0 | charts 0, 1: dim 1; chart 2 unit; p = 32003, 65521 | 1 s, about 195 s, about 445 s | 84 MiB |
| `zspec_*` | 12, rc 0 | same dim and degree as the one-angle ideal | 0.3 to 7.5 s | 35 MiB |
| `nosat_*` | 3, rc 0 | dim 3 (no s u1), 1 (no minor), 1 (no l lambda) | 0.5 to 5 s | 25 MiB |

`summary.txt` (from `summary.py`) has the times and memory; `logs/compute_*.out` the order of the runs.

## What differs from the declaration

- `sys-drop` and `sat-off` also fail `saturations_needed` (K14), not declared: the no-saturation inputs are generated from the same changed system or
  without s u1, so their hashes no longer match. The dev run did not have those cases.
- The first version of the system left d w out of the coordinate frame (w was a symbol of its own, not differentiated). `wall_vs_fd` showed it in dev
  (6 of 21 roots off by 2 to 34 %), before any Singular input was generated; the Singular inputs of dev and of record were never built from it. The
  control `wall-dE` is that error on purpose.
- The chart-1 ideal over F_p(z) and the block-order run did not finish (dev, 30 min each), so K12 is the z-variable dimension, not a statement over F_p(z).
- K12 and K13 use two primes, not four (declared).
