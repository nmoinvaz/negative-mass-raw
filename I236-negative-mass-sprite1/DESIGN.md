# Growing modes of #223's members in the complex W plane, and the weak modes by finite differences (#236)

December 2026, #236, depends on #223 (`README.md`, "Sourced black bounce and magnetic black universes (#223)"). Code
`bounce_complex.py` (imports `bounce.py` unchanged), output `bounce_complex_output.txt`, raw
`I236-negative-mass-sprite1` in negative-mass-raw. Status words as in AGENTS.md. Every count below is *numerical
evidence* unless marked otherwise.

## 1. Design (written before any run of record, 2026-12-23)

Exploratory runs before this section, not of record and used only to size the work: `mismatch_c` of `bounce.py` at 15
complex W (0.05 to 0.16 s at R1 for Re W >= 0.1, 2.4 to 14.8 s at R1 and 7.6 to 48 s at R2 for Re W = 0.004 with
Im W = 0.3 to 2); A(x) at x = 1e3, 1e4 for four members; the horizon search of B1 at q = 0.7595 ... 0.78 (at q = 0.78
p = -1.5e-3 < 0, outside the family B, no horizon: it is **not counted**; the crossing x_h = 0 lies at q = 0.7594).

### 1.1 What is shared with #223 and what is not

| | shared with `bounce.py` | not shared |
|---|---|---|
| Part A (argument principle) | `Bg` background, the shooting determinant `mismatch_c` pieces (`left_solution_c`, `right_solution_c`, the throat half circle), `member_spec` | the winding code, the contours, the step halving, the real positive normalization (see 1.2), the merger solver |
| Part B (finite differences) | the background only: `Bg.A`, `Bg.Ap`, `Bg.RL`, `Bg.a_over_z`, `Bg.xh`, `Bg.A1`, and the expression of V̂ in them (re-evaluated in a form without cancellation at the horizon; checked equal to `Bg.Vhat` to 1e-12 where `Bg.Vhat` is accurate) | `stability.run_chunks`, every `solve_ivp`, the start vectors, the half circle, the matching, Brent, the Chebyshev spectral code, the tortoise ODE |

Part B integrates no ODE: the grid is in ζ = ln(x - x_h) and the operator uses only closed forms.

### 1.2 Part A: the argument-principle count

**Function.** D(W) = the Wronskian mismatch of `bounce.mismatch_c` (left solution ingoing at the horizon or decaying at
x -> -inf, continued through the throat on the upper half circle; right solution decaying at +inf). `bounce.normc`
divides by Y + c Y_x, which is analytic in W but can vanish, and each zero of that divisor is a **pole** of D that the
winding would subtract. Here `normc` is replaced (inside `bounce_complex.py`, by assigning `bounce.normc`) by division
by max(|Y|, |Y_x|), a real positive number: it leaves the phase of D unchanged and adds no pole. D is then the
analytic determinant times a positive real, so the winding of its phase is the number of zeros. For the S family D
is real on the real axis and D(conj W) = conj D(W) (checked in 1.5, D-S).

**Winding.** Closed rectangle, counterclockwise; the phase increment between neighbouring nodes is arg(D_(k+1) / D_k)
in (-pi, pi]; N = sum / 2 pi. Level 1: n0 = 20 intervals per 2.0 of edge length, every interval with |increment| >
0.7 rad bisected (depth at most 10). Level 2: every interval of level 1 halved once, then the same rule. Evaluations are
cached, so level 2 reuses level 1. Pass rules (each can fail): (a) the raw N is within 0.05 of an integer at both
levels; (b) the integers are equal; (c) no increment above 0.7 rad at level 2; (d) the integers at R1 (rtol 1e-9) and
R2 (rtol 1e-12) are equal, where R2 is evaluated on the level-1 nodes of R1 and refined by the same rule. min |D| on the
contour is reported with its W so that a zero near the contour is visible.

**Regions** (W = growth rate, the mode is e^(W t)):
- C1: Re W in [0.03, 2.0], |Im W| <= 1.2. All members.
- C0: Re W in [0.004, 0.03], |Im W| <= 0.1. S m = 0.3, 0.35, 0.4, 0.45 only, at R1 (the edge at Re W = 0.004 needs the
  solution out to r = 7500, 4 to 15 s per node at |Im W| >= 0.3; the strip is thin for that reason).
- Not covered, and so not excluded: Re W < 0.03 with |Im W| > 0.1; |W| beyond the rectangles. A single large contour
  Re in [0.03, 4], |Im| <= 3 at R1, level 1 only, is run at S m = 0.1, 0.2, 0.45 and B1 q = 0.77 as a spot check.

**Members.** S: m = 0.05, 0.10, ..., 0.45 (9; the throat is in the static region for all, `kind = twoend`). B1 (m =
2/pi): q = 0.74, 0.745, 0.75, 0.755, 0.76, 0.765, 0.77, 0.775 (8; x_h > 0 for q <= 0.7594, x_h < 0 above; q = 0.78 is
excluded, p < 0). For x_h > 0 the left solution is the horizon solution integrated to the matching point (own
function; `bounce.left_solution_c` is for x_h < 0 only). The B1 members with x_h > 0 are self-adjoint: a complex zero
there is a failure of the code. S m = 0.5 and B2 have a horizon at the throat and are not in Part A.

**Spectral comparison.** For each member, the eigenvalues of `bounce.spectral_member(spec, "S-A"|"S-B", W_ref)`
(W_ref = 0.03; 0.01 for C0) whose W = sqrt(lambda), Re W > 0, lie inside the same rectangle. The spectral count is
*stable* where S-A and S-B give the same count; the criterion A-spec: **AP count (R1 and R2) = spectral count where the
spectral count is stable**; where it is not, or where #223's S6 was not met, the difference is reported with the
member's S6 verdict. #223's own roots (the table in its Sec. 4 and 7) restricted to the rectangle are a third column.
Predictions from #223 (C1): S m = 0.1: 2, 0.2: 2 (the pair), 0.3: 2 (the pair), 0.4: 0 (C0: 1), 0.45: 1; B1 q = 0.74: 2,
0.76: 2, 0.77: 3 (one real and the pair), 0.775: 1. The other members (S 0.05, 0.15, 0.25, 0.35; B1 0.745, 0.75, 0.755,
0.765) have no #223 value and no prediction.

### 1.3 Part A: the merger

The two real roots of S at m = 0.1 (0.55641, 0.608131) and the pair at m = 0.2 (0.506993 +- 0.36810i).
- **M1, real-axis count.** Sign changes of D on W in [0.2, 1.0] (80 log-spaced points, R1) as a function of m; bisect
  on "2 real roots" against "0 real roots" until the bracket is <= 2e-4 wide.
- **M2, off-axis count.** The AP count on Re W in [0.2, 1.0], Im W in [0.01, 0.8] (zeros with Im W > 0.01 only; the
  pair has Im W ~ 1.2 sqrt(m - m*), so the bias in m is about 1e-4): 0 against 1; bisect to <= 2e-4.
- **M3, double root.** (D, dD/dW) = 0 solved for (W, m) real from the midpoint of the M1 bracket (dD/dW by central
  difference, step 1e-5); m* to about 1e-6. The positive real normalization does not move a double root.
- **Total count.** The AP count on Re W in [0.2, 1.0], |Im W| <= 0.8 at m = 0.10, 0.11, ..., 0.20: 2 throughout
  (the pair is created, not lost), against the real-root count falling from 2 to 0 once.
Pass rules: M1 and M2 each end with a bracket <= 2e-4 wide; |m*_M1 - m*_M2| <= 1e-3 and |m*_M3 - m*_M1| <= 1e-3 (the
merger **located to 1e-3**); the total count is 2 at each of the 11 values; the real-root count is monotone with one
step; at m = 0.1 the two real roots equal #223's within 1e-5 relative and at m = 0.2 the pair equals #223's (0.506993,
0.36810) within 1e-4 (the reference, so that the mutations below can fail it).

### 1.4 Part B: weak modes by mapped finite differences with Richardson extrapolation

**Operator.** u_(x*x*) = (V̂ + W^2) u with dx*/dx = 1/A, in ζ = ln(x - x_h): d/dx* = a(ζ) d/dζ with a = A / (x - x_h)
(a -> A1 = A'(x_h) at the horizon, no cancellation). With ζ = ζ(τ), P = a / ζ_τ and w = ζ_τ / a:
-(P u_τ)_τ + w V̂ u = E w u, E = -W^2, second-order three-point conservative scheme on a uniform τ-grid with
Dirichlet ends: -(P_(j+1/2)(u_(j+1) - u_j) - P_(j-1/2)(u_j - u_(j-1))) / dτ^2 + w_j V̂_j u_j = E w_j u_j.
Map: ζ_τ = h0 (1 + e^(-ατ)) (the horizon side expands exponentially, the right side is uniform in ζ, i.e. geometric in
x), h0 = 0.04 and α = 0.03 per interval at the coarsest grid. Boxes: right end x - x_h = K / W, left end ζ_min =
ζ(core) - A1 K / W, K = 30 (and K = 40 as a check); V̂ is set to 0 for ζ < -40.
**Members with x_h >= 0** (B2 q = 0.1, S m = 0.6): w > 0, the matrix is real symmetric after w^(-1/2) scaling, and the
eigenvalues E in (-0.1^2, 0) come from `eigh_tridiagonal` with a value range (complete: the Sturm count of the matrix
equals the number of eigenvalues found).
**Members with the throat in the static region** (B3 q = 0.03, 0.06, 0.09): V̂ has the pole 2 A^2 / x^2 at x = 0, where
the problem is the continuation through the throat. The grid contour is deformed in the complex ζ plane, ζ = ζ_r + i
η exp(-((ζ_r - ζ_0)/0.4)^2) with ζ_0 = ln(-x_h), η = 0.5 (x passes above x = 0 on x = x_h + e^ζ), the operator is
complex symmetric, and the eigenvalues near E in (-0.1^2, 0) come from shift-invert `scipy.sparse.linalg.eigs`
at E = -0.07, -0.03, -0.01, -3e-3, -1e-3, -3e-4 (k = 12 each, union). A and V̂ are analytic there (`Bg` accepts complex
x). Checks of the deformation: eta = 0.3 and 0.5 agree to 1e-4 relative, and eta = -0.5 (below the pole) is reported;
a difference between the two sides would mean a logarithmic term at the throat.
**Grids.** Intervals n1, n2 = 2 n1, n3 = 4 n1 with n1 fixed by the box (about 800 to 1200). Richardson: W from
E = (4 E_(2n) - E_n) / 3 for the pairs (n1, n2) and (n2, n3). n1 and the map were tuned on the planted cases only.
**Reference.** #223's shooting at R2, 10 digits, from `bounce_output.txt` (B3 q = 0.03: 0.0015382718, 0.06:
0.0062920317, 0.09: 0.0146503994; B2 q = 0.1: 0.0037625403; S m = 0.6: 0.0023933649), and each re-shot here with
`bounce.mismatch` (R2, Brent in a 2 % bracket) as a reproduction.
**Pass rules.** (B1) for each of B3 q = 0.03, 0.06, 0.09 and S m = 0.6, both pairs give W within **1e-3 relative**
of the shooting (absolute differences are also printed; a bound of 1e-3 absolute would be 65 % of the smallest rate);
(B2) the two pairs agree to 3e-4 relative; (B3) K = 30 and K = 40 agree to 1e-4; (B4) exactly one eigenvalue with
3e-4 <= W <= 0.1 at each of the five; (B5) the re-shot value equals the table to 1e-8 relative. **B2 q = 0.1 has
its horizon at rho_h = 0 (x_h = 0): it is computed and reported, and not counted** in the tally of B1 to B5 (the
brief for #249 differs for that horizon).
**Planted (run first, controls and criteria fixed here).** V = -nu (nu + 1) sech^2(x*), nu = 3e-3: one bound state,
W = nu exactly (P-B1, real path, a = 1); the same with the deformed complex path and eta = 0.5 (P-B2); and
V = 2 k^2 / sinh^2(k x*) with k = 0.01, one bound state u = 1/sinh(k x*), W = k, through the pole by the complex path
(P-B3: a weakly bound state through the throat code; the pole is the 2/x^2 of the throat). Criteria: Richardson
W within 1e-6 relative of exact at (n2, n3); the error of the extrapolated value below that of the unextrapolated one;
the observed order of the unextrapolated errors between 1.7 and 2.3.

### 1.5 Planted cases, controls and their mutations (every one run once; each must exit non-zero)

| id | planted or check | known answer | mutation | target (predicted before running) |
|---|---|---|---|---|
| P-A1 | F(W) = (W-0.3)(W-0.7)(W-1.0-0.4i)(W-1.0+0.4i)(W-3)(W-0.031) e^W on C1 | 5 zeros inside (0.031 is 0.001 inside the edge, 3 outside) | `ap_conj` | count -5 or non-positive: P-A1 fails |
| P-A1 | same | 5 | `ap_open` (last edge dropped) | raw N not an integer: P-A1 fails |
| P-A1 | same | 5 | `ap_coarse` (n0 = 3 per edge, no refinement, no halving) | wrong count (aliasing): P-A1 fails |
| P-A2 | the shooting determinants of Poeschl-Teller with nu = 2.3+0.2i and its conjugate, product, W in [0.1, 3] x [-0.6, 0.6] | zeros nu-n, conj(nu)-n, n = 0, 1, 2: **6**, a conjugate pair at each; on [1.0, 3.0] x [-0.6, 0.6]: 4 | `pt_depth` (depth x 0.2: zeros near 0.83 +- 0.1i) | counts 2 and 0: P-A2 fails |
| P-A2 | same | 6, 4 | `ap_conj` | P-A2 fails |
| D-S | D(conj W) = conj D(W) for S m = 0.2 at 5 points | to 1e-6 | `norm_analytic` (the divisor Y + c Y_x of `bounce.normc` in place of the real one) | the symmetry or the integer margin fails |
| A (real data) | S m = 0.2 and 0.3 on C1 | 2, 2 (the pair) | `eps` (kinetic sign) | count differs from 2 at S m = 0.2: A-pred fails |
| A (real data) | S m = 0.45 on C1 | 1 | `ned_off` | count differs: A-pred fails (reported if it does not) |
| M | m = 0.1 roots, m = 0.2 pair | #223's values | `ned_off` | the reproduction of #223's roots fails |
| M | the merger | single step | `merge_wrong` (the real-root count on W in [0.2, 0.3] only) | no real roots at either end: M1 fails |
| P-B1, P-B2, P-B3 | planted bound states of 1.4 | exact W | `fd_box` (box K = 0.5, the mode cannot fit) | the mode is lost: P-B fails |
| P-B3, B3 members | the throat pole | exact W | `fd_wall` (Dirichlet node at the pole, no continuation) | the mode is lost or moved: fails |
| P-B3 | | | `fd_nodeform` (eta = 0, the contour on the pole) | wrong W: fails |
| B1 to B5 | the real members | | `fd_vhat` (V̂ x 1.05) | W moves by more than 1e-3 or a mode is added: B1 or B4 fails |
| B1 to B5 | the real members | | `fd_norich` (unextrapolated n1 value) | B1 fails if the unextrapolated error exceeds 1e-3, reported if it does not |

A mutation that misses its predicted target is reported as such and not adjusted.

### 1.6 Output, exit codes and checks of the script

`bounce_complex.py` writes JSON per case to the raw folder and prints lines `PASS` or `FAIL` with the declared bound;
every command exits 1 when any criterion fails (a mutated run must exit 1). Numbers quoted in sections 2 onward come
from `bounce_complex_output.txt`. Limits: 4 processes, nice 10, `OMP_NUM_THREADS=1`.
