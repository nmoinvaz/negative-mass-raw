# Report for #156: the Hawking-Ellis type on D = 0 of the accelerating bubble

## Answer

Off the axis (s != 0), with v != 0 and D = 0, let j = (j1, jr) be the momentum entries and S_p = [[-q, h], [h, p]] the shifted
spatial block of he_accel.md. For |j| != 0:

    K1 = (p + q) j1 jr + h (j1^2 - jr^2),   K2 = e_perp (e_j - e_perp) - |j|^2,   lam = e_perp (Rayleigh quotients of S_p on j-perp and j)

    Type I    iff  K1 = K2 = 0 and lam^2 != |j|^2          (j is an eigenvector of S_p, S_p = lam I + j j^T / lam)
    Type III  iff  E1 = E2 = 0 and not (K1 = K2 = 0)
    Type II   otherwise

For |j| = 0 (the equatorial circle (r f')' = 0, or (a, b) = (0, 0)) every point is Type I. In the bubble's variables

    K1 = K_alpha alpha + K_w (v u) + K_0
    K_alpha = a s v^2 [(a + r b)^2 - c^2 (a - r b)^2] / (8 r^2)
    K_w     = -c s v^2 (r b - a)(r b + a)[(3 + c^2) a + s^2 r b] / (8 r^3)
    K_0     = -c s v^4 (a + r b){f (a - r b)[c^2 (a - r b) + 3a + r b] - 4 r a^3} / (8 r^3)       (a = f', b = f'', s^2 = 1 - c^2)

and K2 (214 terms, alpha- and u-degree 2), E1 (45 terms) and E2 (153 terms) are in the note. Solved for the motion: lam is static
(a root of lam^2 + q lam + j1^2, real iff q^2 >= 4 j1^2), and then (alpha, v u) follows from a 2x2 linear system of determinant a^2 s / r,
so each real root gives one motion. At alpha = 0, u = v the conditions reduce exactly to #72's T1-T3 (c s v a != 0), and the Type III
description to #102's E1 = E2 = 0, T != 0.

**Tanh wall, Le (sigma = 8, R_b = 1) and Rodal (sigma = 4, R_b = 5): yes, D = 0 has Type I points for some (v, alpha, u).**
Status: **proved** as an existence statement (a construction: f' < 0 gives the determinant, any wall point with Delta = q^2 - 4 j1^2 > 0
and lam^2 != |j|^2 has a motion), **certified** at exact witness points by mpmath `iv` enclosures of the static conditions. Witnesses:
Le at v = 1/2, (r, cos theta) = (1.009, -0.31): alpha = 0.06446881, u = 2.29786420 (lam-) or alpha = 88.6, u = 345.9 (lam+); Rodal at v = 1,
(5.006, -0.02): alpha = -0.00157599, u = 10.49423797 (lam-). Rank 1 of Sigma(lam) at 50 digits, and the 4x4 Ricci tensor of the explicit
tanh metric (route N') has R - lam I of nullity 2 (numerical evidence). Certified points exist at v = 1/100, 1/10, 1/2, 1, 2, 10, 100 on
both walls (seven speeds, not a proof for every v).

Acceleration creates the points: along Alcubierre's journey (v = sech^2 2t, u = v) on Le's wall, D = 0 has an off-equator Type I point
at t = +-0.1 and +-0.2 (50 digits, route N' on the journey's own functions), none found at t = 0 (consistent with #132's proof), +-0.05
and +-0.3 (numerical evidence, a search of the u = v curve).

## Acceptance criteria

| criterion | result | status |
|---|---|---|
| Type I conditions on D = 0, off axis and off v = 0, closed form in (v, alpha, u, f, f', f'', r, c) from the rank test applied symbolically | K1 = K2 = 0, lam^2 != |j|^2; K1 factored as above, K2 as 214-term polynomial; rank test via six minors -> (g1, g2, g3) -> (K1, lam = e_perp, K2) with exact cofactor identities, plus a Groebner elimination (25 elements, K1 and K2 in it, converse in (K1, K2, 1 - y\|j\|^2)) | proved; checked symbolically |
| reduces to #72's T1-T3 at alpha = 0, u = v | K1 = -c s v^4 (r f'' + f') W/(8 r^3); \|j\|^4 K2 on T = 0 is -c^4 a^6 v^6 P2 / r^6; \|j\|^4 (lam^2 - \|j\|^2) on T = 0 is c^4 a^6 v^6 Y / r^6 with Y = v^2 (r a + c^2 F)(2 r a + (1 + c^2) F) - P2; #72's cofactor certificate re-verified on this block; 144 exact points of #72's family classify as #72 says | proved (from identities checked symbolically) |
| Type III conditions | E1 = E2 = 0, not (K1 = K2 = 0); reduces to #102's at alpha = 0, u = v (E1, E2 identities of #102 re-verified on T = 0); 24 exact Type III points with alpha != 0 and u != v; 6 triple-root rank-1 points are Type II | proved; checked symbolically |
| planted Type I, II, III blocks of the shifted form get their type through the same code path | the nine tensors of he_type.py (Types I with D = 0 and D > 0, II rank 2 and rank 1 triple, III, IV) x three scales, then realized in the bubble: 79 blocks, 152 bubble points (146 with alpha != 0, u != v), all agree: exact classifier, closed labels, he_type_exact on the 4x4 block, float eigenvalues off D = 0 | pass |
| a control that breaks the rank test fails | `no-rank` fails planted, exact_points; `rank-loose` fails planted, exact_points | pass |
| sign mutation of the T_rho term fails the reduction to T1-T3 | `drho-sign` fails const_limit, exact_points, end_to_end (and `dtx-sign` likewise for T_x) | pass |
| tanh wall at Le's and Rodal's parameters: Type I points on D = 0 for some (v, alpha, u), with status | yes on both; proved (construction) and certified at exact points; 50-digit and route N' confirmation is numerical evidence | proved; certified (points); numerical evidence |

All 20 checks pass and all 15 controls fire in the run of record.

## Commands and exit codes

| command (from ~/w156, `nice -n 10`, OMP_NUM_THREADS=1, PYTHONDONTWRITEBYTECODE=1) | exit | note |
|---|---|---|
| `~/venv/bin/python notes/warp/he_accel_d0.py > notes/warp/he_accel_d0_output.txt` | 0 | run of record, 74 s: 20 checks pass, 15 controls fire |
| the 15 controls, `--mutate=NAME`, run by the above | 1 each | no-rank, rank-loose, disc-sign, drho-sign, dtx-sign, K2-scale, drop-T3, drop-K1, typeIII-drop, tanh-off, kalpha-typo, equator-typo, lemma-sign, sweep-q, journey-off; each fails exactly its listed targets or more (see output) |
| `--only=SECTION` for each section during development | 0 or 1 | the failures are listed below |
| first full run with controls | 1 | 3 controls silent (log in the raw folder) |
| second full run | 1 | the journey section "crashed" on a numpy warning on stderr (the driver treats stderr as a crash); fixed with `np.seterr` |
| exploration in ~/out156/scratch (e1.py, e2.py, g1.py, g2.py, j1-j3.py, k1.py), not of record | 0 | derivations and a Groebner timing, before the script |

## What failed or disagrees

1. **Three controls were silent in the first full run:** `disc-sign` (both `ht.disc` and `classify_shifted` flipped, so the two agreed),
   `drop-K1` (no test point had K2 = 0 and K1 != 0) and `typeIII-drop` (the type3 section had no triple-root rank-1 point). Fixed by adding
   a float64 eigenvalue cross-check off D = 0, K1-broken, K2-broken and triple-root rank-1 points, not by loosening anything.
2. **Bugs in this script, fixed:** `sp.nsimplify` on exact rationals made D irrational and the exact-sign path slow (the case of
   he_surface.md discrepancy 1, hit by my own call; replaced by `sp.cancel`); the route N' comparison used lam where the eigenvalue of
   R^a_b is lam - R_00 (M' = M + R_00 I); one normalization in the printed identity (3); a lex Groebner basis in one membership test
   ran over 3 minutes, grevlex takes 0.05 s; `rank-skip-minor` of the design does not fool the rank test (the other minors encode it)
   and became `rank-loose`.
3. **he_type.md wording:** it says the equator is "Type II on equality, also where Q_eq = 0". review_he.md gap 2 shows Q_eq = 0 is Type I,
   and this note agrees (K1 = h j1^2, K2 = -j1^4 (p^2 + p q + j1^2) at c = 0 give Q_eq = 0 at alpha = 0, u = v). he_type.md's text is
   unchanged here, for the coordinator.
4. **The equator is not empty with acceleration off:** at c = 0 with j1 != 0, Type I on D = 0 needs alpha = 0 and p^2 + p q + j1^2 = 0, and p
   depends on u. So at alpha = 0, u != v the equator has Type I points of D = 0, while at u = v it has the Q_eq = 0 points of #71. #132's
   "empty" is off the equator and at u = v.
5. **Not proved:** that Type I points of D = 0 exist at every v != 0 (certified at seven speeds, and Delta > 0 on the curve j1 = 0 at
   every speed, but lam^2 != |j|^2 there is not shown for all v). The journey's "none found" rows are a grid search.
6. The elimination peaks are small: each section is its own process; `elimination` 114.3 MB, `closed_form` 126.7 MB, `const_limit` 120.0 MB,
   `type3` 116.4 MB, others 115.7-119.3 MB, `tanh` 281.4 MB (the interpreter and imports alone are about 113 MB). Nothing was stopped on memory.

No independent review of #156 exists. The note says so.

## Files in the diff (nothing committed or pushed)

- new `notes/warp/he_accel_d0.md` (the design is its opening section, identical to ~/out156/DESIGN.md, 122 lines)
- new `notes/warp/he_accel_d0.py`, `notes/warp/he_accel_d0_output.txt`
- `notes/warp/he_accel.md`: one dated paragraph after the Answer, nothing else
- raw folder: ~/out156/raw/I156-negative-mass-sprite1/ (README, final stdout, the first run's log)

## Recommended follow-ups

1. **Independent review of #156**, with code that shares nothing with `he_accel.py` (the method of `ind73.py`): K1's three coefficients, the
   root-to-motion map and the reduction to T1-T3, with a control for each.
2. **Type I and Type III counts per time along a journey** (P1, P2, Le and Rodal): solve K1 = K2 = 0 on the u = v curve with interval
   arithmetic, as #133 did for Type III. The "none found" rows are a search.
3. **Every speed:** prove lam^2 - |j|^2 is not identically zero where Delta > 0, or find the speeds where it vanishes.
4. **Wording for the coordinator:** he_accel.md "Not covered: the surface D = 0 off v = 0" is answered; he_type.md's Q_eq sentence (item 3).
5. **Lean lemmas for #135** (all hand-provable, short): (R) rank <= 1 at lam != 0 iff g1 = g2 = g3 = 0; (K) the 2x2 rotation identity,
   g's = 0 iff K1 = 0, lam = e_perp, lam (e_j - lam) = |j|^2; (S) det(x - M') = (x - lam)^2 (x - |j|^2/lam) on S_p = lam I + j j^T/lam;
   (I) the Type I characterization; (Sol) the (alpha, v u) system has determinant a^2 s / r; (Ex) the existence proposition for the wall
   (needs `tanh_wall_no_typeI`'s file for f' < 0, if it contains it); (III) E1 = (lam - mu)^2, E2 = (lam - mu)^2 (8 lam + mu) for a double root.
