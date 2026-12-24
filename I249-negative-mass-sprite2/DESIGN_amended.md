# The radial count with a horizon condition that admits every regular branch (#249)

Code [horizon_recount.py](horizon_recount.py), output of record [horizon_recount_output.txt](horizon_recount_output.txt), assembled from negative-mass-raw
`I249-negative-mass-sprite2/runs`. Builds on #212 ([README.md](README.md)), #232 ([linear.md](linear.md)), #248 ([horizon_sector.md](horizon_sector.md)),
#262 ([cminus1_mode.md](cminus1_mode.md)) and #223 (`bounce.py`). Status words as in AGENTS.md. No sentence here says a result is new. The scripts of #212, #223, #232
and #262 are imported unchanged.

## 0. Design (written and saved before any run of record)

Reproduced before this design, as development runs only (not runs of record): `stability.py count -0.3 --res=R2` gives W = 0.970080026115613, the stored value
0.9700800261156147 to 1.8e-15; `cminus1_mode.I0_quad` at 50 digits gives I₀ = 1.01490360992840889212569369765463110925, the stored digits; `linear.py check --only=C1` passes.

### 0.1 Derivation (done before code; the code re-derives each step as a check)

Y = δr in the gauge δφ = 0, e^{Wt} dependence, #212's equation `Y'' = (2/ρ − A'/A)Y' + (1/R⁴ − A'/(AρR²) − 2/(AR²) + W²/A²)Y`, κ = A'(ρ_h)/2, A₁ = 2κ, w = W/κ.

1. **Exponents.** At a simple zero ρ_h ≠ 0 (c ≠ −1) the point is regular singular with exponents s = ±W/A₁ = ±w/2 in z = ρ − ρ_h. At c = −1 (ρ_h = 0) the term 2/ρ
   adds one: s = 1 ± w/2. Write s = n₀ ± w/2, n₀ = 0 for c ≠ −1 and n₀ = 1 for c = −1.
2. **Kruskal form.** On the exterior, z = ρ − ρ_h = −UV·E(ρ) with E analytic and positive, and e^{2κt} = V/(−U). A branch Y = z^s·(analytic) times e^{Wt} is
   `V^{s+w/2} (−U)^{s−w/2} × (analytic in UV)`. The ingoing branch s = n₀ + w/2 gives `V^{n₀+w}(−U)^{n₀}`: smooth on the future horizon U = 0 for every W > 0. The outgoing
   branch s = n₀ − w/2 gives `V^{n₀}(−U)^{n₀−w}`: smooth at U = 0 iff n₀ − w is a non-negative integer and the Frobenius series has no logarithm.
3. **What is admitted.** For c ≠ −1 (n₀ = 0) no W > 0 admits the outgoing branch. For c = −1 (n₀ = 1) the only W > 0 is w = 1, W = κ, where the outgoing branch is
   `V·(analytic) = e^{κv}·R`, and #232's D3 gives the logarithm coefficient ∝ π w(1 − w)/8, zero there. At W = κ the two exponents 1/2 and 3/2 are both smooth, so the
   admitted space is the whole two-dimensional solution space {Y_ref + βY_b} of #262 (Kruskal-regular as solutions of the Y equation; not as perturbations at S, #302).
   A condition "Y bounded at ρ_h" would admit ρ^{1−w/2} for every w < 2 and make the horizon condition empty; it is not the condition used. The rule here is smoothness on the future horizon.
4. **What #212's condition removes.** u = Y/ρ → 0. At c ≠ −1, ρ_h ≠ 0 and u → 0 ⇔ Y → 0 ⇔ the branch s = +w/2: the outgoing branch z^{−w/2} diverges. So #212's condition equals
   the smooth condition at the 19 members with c ≠ −1, and **the new condition leaves them unchanged by construction: the start vector, the integration and the matching are the same.**
   At c = −1, u → 0 keeps s = 1 + w/2 and removes s = 1 − w/2, which is smooth at W = κ.
5. **The count.** W > 0 is a mode iff the solution decaying at ρ → ∞ (u ∼ e^{−Wx}, exists for every W > 0) lies in the admitted space. The admitted dimension is d(W) = 1 except
   d(κ) = 2 at c = −1. Roots are (i) sign changes of #212's mismatch D(W) (d = 1) and (ii) the points where d = 2. At c = −1, W = κ is such a point because the admitted space
   is the whole solution space; the mode is Y_∞ = Y_ref − Y_b/I₀ (#262), with Y ∼ ρ^{1/2} at the horizon.

### 0.2 Phases, quantities and pass rules

All pass rules are fixed here and no bar moves after a run. `horizon_recount.py` exits 1 when a check fails.

**Phase 1 — #212's 20 members (`stability.py` unchanged; `mismatch`, `Fam`, `run_chunks` imported).**

| id | what | pass rule |
|---|---|---|
| D1 | sympy: indicial exponents of the Y equation at a simple zero of A, symbolic A₁, A₂, A₃: ±W/A₁ at ρ_h ≠ 0 (generic ρ_h), 1 ± W/A₁ at ρ_h = 0 | residual 0 |
| D2 | the admission rule `admit_outgoing(n₀, w)` over n₀ ∈ {0, 1}, w ∈ {0.5, 2/3, 1, 1.5, 2, 3} | admitted only at (1, 1) |
| D3 | the logarithm obstruction N₁(w) of the c = −1 equation, from a polynomial-form Frobenius recursion at 50 digits, at w = 0.3, 0.7, 1, 1.5, 2.5 | N₁(1) = 0 to 1e-40 of the other entries; N₁(w)/(w(1 − w)) equal at the four other w to 1e-30 |
| P-T1 | planted, same recursion: u_xx = (W² + V)u with A = A₁ρ, Y = ρu, so A₁²(θ − 1)²Y = (V + W²)Y, θ = ρd/dρ; V = 0 (exact Y = ρ^{1∓w/2}) | obstruction exactly 0 at w = 1; right solution at W = κ equals ρ^{1/2} to 1e-12; roots {κ} only, from d = 2 |
| P-T2 | planted: V = −2κ² sech²(κx) = −8κ²ρ/(1 + ρ)², the ℓ = 1 Pöschl–Teller well | obstruction at w = 1 equals v₁a₀ = −8κ² to 1e-14 (so the outgoing branch is not admitted: d = 1); the one root W = κ comes from the ingoing branch (u = sech κx) |
| P-T3 | planted: Y_∞ = ρ^{1/2}(1 + 3ρ)/(1 + ρ), V := κ²(4(θ − 1)²Y/Y − 1) (rational in ρ); no log at w = 1 | obstruction 0; the decaying solution at W = κ shot from the right equals Y_∞ to 1e-9; roots below 4κ from the sign-change scan equal the independent Chebyshev count (agreement, not a known number) |
| P-Q | planted for the quadrature route: Y_b shot by Taylor integration (`cminus1_mode.integrate`, Frobenius start at ρ₀ = 0.1) against Y_ref ∫₀^ρ 2Kr²e^{−2κx}/(AR²)dr (Abel), ρ = 0.5, 2, 10, 40 | relative 1e-25 (dps 40) |
| N1 | the 19 members c ≠ −1, new code path (rule evaluated at every grid W and at W = kκ, k = 1…⌊8/κ⌋, then #212's `mismatch` scan, R2: nW = 150), against `I212-rpi5/results/member_c_R2.json` | same count, relative |ΔW| ≤ 1e-9, d = 1 at every W tested |
| N2 | c = −1, R2 (and R1): sign changes of D on [0.01, 8]; points with d = 2; Sturm count (`bounce.sturm_count` on the zero-charge member B2_q0); Chebyshev spectral count (`stability.spectral_member`, S-A and S-B) | sign changes 0, d = 2 exactly at W = κ (|W − κ|/κ ≤ 1e-15), Sturm 0, spectral 0 positive real eigenvalues |
| N3 | Y_∞ at c = −1, W = κ, dps 40: the solution decaying at +∞ by Taylor shooting inward from ρ = 100 with an arbitrary start (error ∝ e^{−2κx}), against Y_ref − Y_b/I₀ with I₀ and Y_b by quadrature; Y and Y′ at ρ = 0.1, 0.5, 1, 3, 10 | ratio constant in ρ, spread ≤ 1e-20 |
| N4 | the branch coefficients at the horizon: shooting solution matched to {Y_ref, Y_b} at ρ = 0.1 (Wronskian solve) | coefficient of ρ^{1/2} (Y_ref) nonzero and the ratio b/a = −1/I₀ to 1e-20; Y_∞ ∼ ρ^{1/2} |
| N5 | c₂ of the eigenfunction from #248's functional c₂ = ½(∂_T δr + ∂_N δr), 4th-order stencil (nodes k = ±1, ±2), on the exact mode δr = Y_∞(ρ(Π))(V/(−U))^{1/2}, with Y_∞ normalized as Y_ref = ρ^{1/2}(1 + …), slices V + U = V₀, V₀ = 0, 0.5, 1, h = 0.04 and 0.02, Richardson | c₂ = Π(1)^{1/2} = 1.5724… in #248's chart (Π(1) = 2.4725459594, from #262), 1 in #262's: agreement 1e-8; same for the three V₀ |
| P-F | planted for the functional: δr = V exp(0.7Π) (c₂ = 1 exactly) and δr = V (1 − 0.4U) | 1e-8 after Richardson |

**Phase 2 — #223's zero-charge c = −1 member (`bounce.py` unchanged: B2_q0, family bbs, m = 2/(3π), q = 0).**

| id | what | pass rule |
|---|---|---|
| B1 | background of B2_q0 against the c = −1 member of #212 (A, A′ at 7 points; A₁) | 1e-13 relative |
| B2 | `bounce.mismatch` scan, R2 (W ∈ [1e-3, 8], nW = 200), plus the rule: sign changes 0, d = 2 at W = A₁/2 of the member | rate W = κ with |W − κ|/κ ≤ 1e-12 (κ = 2/π); no other root |
| B3 | the decaying solution at W = κ from `bounce.right_solution` against Y_∞ of the c = −1 member | ratio constant to 1e-9 over ρ ∈ [0.5, 10] |

**Phase 3 — #232's 1D equation with M(x) as a source (task 5).** Only if phases 1 and 2 are done with time left; the design is recorded so a follow-up can run it.
The equation is `u_pm = −V̂u/2 + M(x)`, M the static combination of derive C2 (`M = u_pm + V̂u/2`, a function of δr, δφ, δr_p − δr_m, δf with ∂_tM = 0), evaluated from the ray data of
the class. Classes A0, A1R, A1L (corner constants 1e-3) at c = −1, `linear.py` unchanged for the reference double-null Y(x = 0), h = 0.01 and 0.005. **Pass:** the 1D equation with M agrees with the double-null Y
to 2e-3 of the running maximum on t ∈ [2, 19]; the same without M does not for A0, A1R, A1L (declared: > 2e-3, the corner-constant classes' known failure, L2 note of #232); a wrong M (sign flipped, `m_sign`) fails.

### 0.3 Mutations (each run once, exits non-zero; the fired set must equal the declared set)

| mutation | what it breaks | declared fired set |
|---|---|---|
| `exp_shift` | the c = −1 exponents taken as ±W/A₁ (the 2/ρ term dropped, n₀ = 0 there) | D1, D2, N2 (no point with d = 2, the mode at κ is lost) |
| `exp_factor` | the outgoing exponent 1 − 2W/A₁ in the rule (admission at w = 2/3) | D1, D2, N2 (d = 2 at 2κ/3 ≠ κ) |
| `n0_all` | n₀ = 1 applied to every member | N1 (extra point d = 2 at W = κ_c; run on c = −1.5), D2 |
| `log_skip` | admit at an integer-difference w without testing the logarithm | P-T2 |
| `obs_drop` | the recursion drops the order-1 coefficient of the coefficient series | D3, P-T2, P-T3 |
| `i0_shift` | I₀ → I₀(1 + 1e-6) in Y_∞ | N3, N4 |
| `fn_noN` | the functional without ∂_N δr | N5, P-F |
| `fn_norm` | Π(1) normalization dropped from the expected c₂ | N5 |
| `w_shift` | W of every root shifted by 1e-7 relative in the new path (run on c = −0.3, R1) | N1 |
| `b_A1` | Phase 2: A₁ of the bounce member scaled by 1.01 in the rule | B1, B2 |

Controls for the root scan itself (a root of #212's kind must be seen): P-T2 (the PT root at κ) and the 19 members' roots in N1.

### 0.4 What a failing control means

A control that fires on real data (for example a nonzero obstruction at w = 1 at c = −1, a root of D at c = −1, or a mismatch between N3's ratio and 1e-20) stops the work until the cause is known;
no bar is loosened. Errors in this note's own numbers are reported as discrepancies.

### 0.5 Limits fixed in advance

- The admission rule is smoothness on the future horizon, for the Y equation. #302 shows that the perturbation with Y = V R(ρ(Π)) is not smooth at S; nothing here removes that.
- The count is for W ∈ [0.01, 8] (Phase 2: [1e-3, 8]) with the Sturm and spectral guards of #212 and #223, not an argument-principle count.
- The 19 members' unchanged counts are a statement about this code path and the stored runs, R2 at nW = 150, not a new search over a wider W range.

### 0.6 Amendments, made after the development runs and before any run of record

The development runs (`dev/` in the raw folder) of the first version of the script passed D1–D3 (after a bug in the check itself: the symbol for the exponent was declared positive, so sympy returned only the positive root),
P-T1–P-T3, P-Q, N3, N4 and B2, B3, and failed the three items below. Each is recorded with its number; no bar moved.

- **A1. N5 and P-F grids.** With the declared slices h = 0.04 and 0.02 (one Richardson step) N5 gave |c₂/expected − 1| = 2.7e-9, 1.1e-6 and 2.2e-5 at V₀ = 0, 0.5, 1, against the bar 1e-8: the truncation term of order h⁶ is
  not small at V₀ ≥ 0.5. The bar stays 1e-8. The runs of record use h = 0.02, 0.01, 0.005 and a two-step Richardson (h⁴ and h⁶ removed). The analytic value √Π(1) was derived before the first run and is unchanged.
- **A2. B1.** The declared comparison of `bounce.py`'s A, A′ against `stability.Fam` at ρ = 0.3 … 60 (bar 1e-13) gave A 7.1e-13 and A′ 1.1e-10, A₁ 0. The cause is cancellation in `stability.Fam.A` and `Ap` at large ρ
  (terms of order ρ² cancel to order 1, and A′ is small there); `bounce.py`'s form is the arctan(1/x) one without it. B1 is replaced by **B1m**: A, A′ of `bounce.py` against the closed form in mpmath (40 digits) at the same six points and
  A₁ against 4/π, bar 1e-13, with `stability.Fam`'s own deviation from the same mpmath values reported and not asserted. The declared B1 is printed as INFO in the runs of record with its numbers. Mutation `b_A1` now has the declared set {B1m, B2}.
- **A3. Declared fired sets corrected on reading the code.** `obs_drop` fires D3 and P-T2 only: in P-T3 the order-1 coefficient v₁ of V is zero, so dropping it changes nothing. `n0_all` fires D1, D2 and N1 (D1 compares `exponents(n0_of(c), w)` at a generic ρ_h).
  `exp_factor`: at the wrong exponent the Kruskal exponent is an integer at w = 2/3, where the logarithm obstruction N₁(2/3) ≠ 0, so no point with d = 2 is admitted there; D1, D2 and N2 still fire (no point at κ).
