## Design (written before the runs of record)

Everything in this section was fixed before any run of record. Development runs came first, are listed under "What was seen in development", and set the bars marked (dev).
Status words as in AGENTS.md. No sentence here says a result is new.

### What is computed

For the linear E2 of #272 (`Y'' − pY' + qY = W²Y`, `ellis_spectrum.py` imported unchanged) and each parity, the analytic function

**J(W) = [Y_th′ Y_out − Y_th Y_out′] ρ^{n/2} e^{−Wρ} / (r₀′² r₀ⁿ)** at the matching point l_m, n = D − 2, ρ = l + c₀ (c₀ = lim (r₀ − l): 0 at D = 4, 0.59907 at D = 5),

with Y_th the throat solution (even: Y(0) = 1, odd: Y ∼ l³, #272's Frobenius series) integrated on the real axis to l_m, and Y_out the solution that decays along the ray
l = l_m + s e^{iθ}, normalized to ρ^{n/2} e^{−Wρ} at infinity. The weight r₀′² r₀ⁿ is the exponential of ∫p, so the Wronskian over it does not depend on l_m. The far start is
the exact Bessel form `sqrt(2z/π) e^z K_ν(z)`, z = Wρ, ν = (n − 1)/2 (ν = ½ at D = 4, 1 at D = 5), which has the relative error O(1/(W l³)) from the c/l⁴ tail at D = 4. The zeros of J are the poles of the resolvent.
#272's M(W) equals J times a nonvanishing factor (checked, C1a).

### The sheet, and which rays in which order

The ray needs Re(W e^{iθ}) > 0. #272 used θ ∈ [−1.87, 0] for Im W ≥ 0. Below the negative real axis the same function is continued in W: with φ = arg W taken in (π/2, 3π/2)
(continuous across the axis), θ(W) = clip(π/2 − μ − φ, θ_min, 0), margin μ = 0.3. Tiers, tried in this order, each accepted when the margin left is at least 0.15; if none, again with 0.05:

| tier | l_m | θ_min | nearest singularity of the background, angle seen from l_m (D = 4 / D = 5) |
|---|---|---|---|
| 1 | 2 | −2.4 | −2.678 / −2.850 |
| 2 | 5 | −2.8 | −2.944 / −3.020 |
| 3 | 8 | −2.95 | −3.017 / −3.070 |

(singularities at l = ±i at D = 4 where r₀ = sqrt(1 + l²), at l = ±0.5991 i at D = 5, where r₀ = 0.) No ray reaches the singularity, so the wedge swept from θ = 0 contains none.
**This departs from the issue's wording.** With l_m = 2 and θ ≥ −2.4, tier 1 (margin 0.15) reaches only arg W ≤ π/2 − 0.15 + 2.4 = 3.82, that is Im W ≥ −0.81 |Re W| below the axis.
The corner of the box with small |Re W| and Im W ≈ −0.4 needs tiers 2 and 3 (tier 3 reaches arg W ≤ 4.47, Im W ≥ −4.1 |Re W|, which covers the whole region). J does not depend on l_m,
so the zeros do not move; C2 tests that. A zero inside the tier-1 region is reached with the issue's rays; the others only with l_m = 5 or 8.

### The planted problem and its known pole

u″ = (W² + V) u on l ≥ 0, even (u′(0) = 0), outgoing u → e^{−Wl}, V(l) = 3/(l² + 1)² − 0.3435/(l² + 0.25)²: a c/l⁴ tail with c = 3.0 − 0.3435 = 2.6565, regular on the real axis,
double poles at ±i and ±0.5 i (angle from l_m = 2: −2.678, −2.897, outside tier 1; from l_m = 5: −2.944, −3.042), so the continuation is a branch-point sheet like the Ellis one.
J = u_th′ u_out − u_th u_out′. Its zero on the continued sheet, W* ≈ −0.2817 − 0.0958 i (|Im| ≤ 0.1, Re ∈ [−0.5, −0.2]), is **known from an independent route** (REF): mpmath Taylor stepping of
(l²+1)²(l²+0.25)² u″ = [W²(·) + 3(l²+0.25)² − 0.3435(l²+1)²] u with its own step control, its own asymptotic-series start (in mpmath), at 30 and 45 digits, along two paths (ray −2.3 from l_m = 2, ray −2.0 from l_m = 3),
Wronskian taken at l_m; it shares with the scanning code only the formula of V. Control box without a pole: the same potential with the second term removed (g = 0), whose nearest zero is far away.

### Counting

A box (x₁, x₂, y₁, y₂) of the W plane: J at points of its edge at spacing h₁ = 0.02 and h₂ = 0.01, each point with its own ray (the planner), the winding from the sum of angle(J_{k+1}/J_k) over the loop.
Printed per box: winding at both spacings, smallest |J| on the edge at both spacings and where, the largest phase step, the median |J|. **Resolved** iff |w − round(w)| ≤ 0.05 at both spacings, the two roundings agree,
and the largest phase step at h₂ is ≤ 0.6 rad (this is the margin: a zero closer to an edge than 1.6 h₂ = 0.016 raises the step above 0.6). A box that is not resolved is split (at 0.382 of the longer side, depth ≤ 4, no piece below 0.04)
and **not counted**; a leaf that stays unresolved is reported and fails E1. The count of a box is the sum of the roundings of its resolved leaves. If the zero is near an edge shared by two reporting boxes,
the interior edges are moved (by 0, −0.05, +0.05, −0.1, +0.1) until all boxes resolve (`partition`). If the winding is zero and the box is resolved, J has no zero in the box, and by the minimum modulus principle
|J| ≥ the smallest |J| on the edge inside it: that is the "down to what |M|" statement. Zeros of a counted box are found by splitting down to 0.06 and a secant polish from each piece at two settings:

| setting | far-point parameter T (sfar = T / Re(W e^{iθ})) | margin μ | tolerance | first tier |
|---|---|---|---|---|
| S1 | 24 | 0.3 | 1e-12 | 1 |
| S2 | 32 | 0.45 | 1e-11 | 1 |
| S3 (C2 only) | 24 | 0.3 | 1e-12 | 3 |

### Boxes

Region of the issue: Re W ∈ [−1.4, −0.1], Im W ∈ [−0.4, 0.05]. F = the whole region; A = Re [−1.4, −0.7], B = [−0.7, −0.4], C = [−0.4, −0.1], all Im ∈ [−0.4, 0.05].
Sectors: D = 4, 5 × even, odd. Every box has a control: the planted J with a box of the same size shifted so that W* lies inside (P3-A, B, C, F: count it, locate it to 1e-6),
and, where #272 has a zero, #272's zero (D = 4 even −2.6187 + 0.1527 i, D = 4 odd −4.1310 + 0.2149 i, D = 5 even −4.2347 + 0.3743 i; D = 5 odd has none) inside a box of the same size (E3).

### Checks and bars

| check | what | bar |
|---|---|---|
| REF1 | independent planted pole: spread over two precisions and two paths | 1e-20 |
| REF2 | scan's J equals the independent J at 3 points (second sheet, cut) | 1e-9 relative |
| REF3-P1, -P2 | independent winding of the P1 box, of the empty box, at edge steps 0.05 and 0.025 (20 digits) | 1 and 0, within 0.05 |
| C1a | #272's `Ma_e2` equals J × the known amplitude factor on the first-sheet strip Im W ∈ {0, 0.03, 0.05}, Re W ∈ {−1.2, −0.8, −0.5, −0.3, −0.15}, #272's ray | D = 4: 1e-9, D = 5: 5e-4 (dev) |
| C1b | J on the ray θ = −2.3 against J on #272's ray, same strip: the sheet is continuous through the overlap | D = 4: 1e-4, D = 5: 1e-5 (dev) |
| C2 | J on the second sheet (14 points, Im W < 0) at tiers 1/2/3, settings S1, S2, S3 | 1e-5 (dev), ≥ 8 points with two valid settings |
| P1 | planted pole: count 1, no unresolved leaf, located by S1 and S2 | within 1e-6 of the independent route |
| P2 | empty box counts 0 | exact |
| P3-A, B, C, F | shifted boxes of the Ellis sizes contain W*: count equals the zeros located, W* among them | 1e-6 |
| P4 | two tiles whose shared edge passes through W*: both flagged, the shifted partition resolves with total count 1 | 1e-6 on the pole |
| E1 | each Ellis box A, B, C resolved (no unresolved leaf) | exact |
| E2 | F resolved and its count equals the sum over A, B, C | exact |
| E3 | the shifted-onto-#272's-zero box counts and locates it | within 5e-4 of #272's four-digit value |
| S | a located zero agrees between S1 and S2 | 1e-6 |
| REF4 | a zero found in an Ellis box is re-found by an independent mpmath route (D = 4: Y(l) with r₀ = sqrt(1 + l²), D = 5: r₀ as the variable), two precisions, two paths | spread 1e-20, scan within 1e-9 |
| X1 | (D = 5 only) #272's own `Ma_e2` at l_m = 2, θ = −2.4 finds the zero | 1e-6 |

The counts are results, not checks: a box with count ≥ 1 is a finding, a box with count 0 an exclusion. The exit status is 1 when any check fails.

### Controls (`--mutate=NAME`): effect computed in development, declared here

| mutation | what it changes | fires in development (and nothing else in the stage run) |
|---|---|---|
| `ref_pert` | REF1: the second path integrates g × (1 + 1e-6); REF4: the second path's equation has one coefficient × (1 + 1e-6) | REF1; REF4 (D = 4 even, D = 5 odd) |
| `scan_a` | REF2: the scanning code's planted potential has a = 1.001 | REF2 |
| `ref_box` | REF3: the independent winding of the P1 box is taken on a box that excludes the pole | REF3-P1 |
| `across_branch` | C1b: the ray beyond −π/2 is taken 0.2 rad past the nearest singularity of the background | C1b (D = 4, 5; even, odd) |
| `no_weight` | J without the weight r₀′² r₀ⁿ | C1a and C2 (D = 4, 5; even, odd) |
| `scan_c` | P stage: the scanned potential has c × 1.01 | P1, P3-A, P3-B, P3-C, P3-F, P4 |
| `empty_pole` | P2: the empty box is given the potential with the pole | P2 |
| `shift_off` | the shifted control boxes (P3, E3) are moved so the zero lies outside | P3-A, B, C, F; E3-A, B, C (D = 4 odd) |
| `no_split` | a flagged box at depth 0 is accepted as resolved | P4 |
| `first_sheet` | for Im W < 0, J is replaced by conj J(conj W), the first sheet from below, with no continuation through the cut | planted: P1, P2, P3-A, B, C, F, P4; D = 4 even: E1-A, B, C, E3-A, B, C |
| `coarse_edges` | edge spacings 0.2 and 0.1 | planted: P1, P3-A, B, C, F, P4; D = 4 even: E1-B, E1-C, E2, E3-A, B, C |
| `mono_ray` | rays limited to θ ≥ −π/2 (no continuation below the axis) | planted: P1, P2, P3-A, B, C, F, P4; D = 4 even: E1-A, B, C, E2, E3-A, B, C |
| `x1_shift` | X1: the zero is compared after a shift of 1e-4 | X1 (D = 5 odd) |

### What was seen in development (before this design was fixed)

- **Setup.** `second_sheet.py` imports `ellis_spectrum.py` (`path`, `frob`, `rhs_e2`, `secant`, `Ma_e2`) unchanged. Development logs: raw `dev/`, `dev/mut/`.
- **A bug of mine, found and fixed.** The first planted J started the back-integration with the potential evaluated at l_m instead of at l_far (`E.path` takes the starting point; #272's E2 right-hand side does not depend on l, so the same call pattern is harmless there).
  With it the planted cut looked absent (J real on the negative axis to 1e-9). The independent route (REF2) would have caught it: 7e-12 now.
- **Amplitude at D = 4.** A start in ρ = r₀(l) gave a ray dependence of J of 1.3e-2 (D = 4), because r₀ − l = 1/(2l) there; the start in l + c₀ gives 2e-5. D = 5 was 5e-7 either way. The bars of C1b and C2 (dev) are about ten times these.
- **Planted potential.** g was scanned from −0.35 to −0.29 with the pole followed from W = −0.35 − 0.12 i; g = −0.3435 gives W* = −0.2817 − 0.0958 i. Zeros of other g are not used.
- **Candidates seen in development, before the checks REF4 and X1 were written.** D = 4 even: one zero at −0.20008 − 0.26200 i, only reachable with l_m = 5 or 8 (θ beyond −2.4 at l_m = 2); D = 5 odd: one zero at −0.38528 − 0.32113 i;
  D = 4 odd and D = 5 even: none. The checks REF4 and X1, the partition rule (shifted interior edges) and the S2 setting were designed after that; the counts of record come from the runs of record, not from development.
- **Settings changed in development.** S2 first used l_m = 5 as its first tier: at the control zeros (|W| = 2.6 to 4.2) its tolerance 1e-10 was too coarse (positions 7e-3 and 1.2 off), so S2 now uses tier 1, T = 32, μ = 0.45, tolerance 1e-11.
  REF3 first used one ray angle (−2.3) for all points of the box, invalid at the corner (−0.2, −0.2) (Re(W e^{iθ}) < 0); it passed with winding 1.000 on garbage values (max phase step 1.42). It now uses the planner's ray at each point (max phase step 0.63).
  The `no_split` mutation first did not fire P4: with the zero exactly on the shared edge the two windings are 1 and 0 whichever way the rounding falls, so P4 now tests that the counting rule itself leaves both tiles uncounted.
  Mutations `x1_ray` (a ray with Re(W e^{iθ}) < 0 hangs the integrator) and `x1_parity` (the secant wanders) were replaced by `x1_shift`.
- **Dev runs of the stages** (one process each): REF 235 s for REF1 and 2.5 min for REF2, REF3; SHEET 70 s; PLANTED 3 to 4 min; one ELLIS sector 3 to 5 min with the mpmath checks.
