# #363 design: the light-cone selection carried to the test field

Machine dh170-fedora. CLD (read only) at f72e324ee61cc67e0266926eea10beafdca55f3a. Base 600c4470. Stage 1 only: no
derivation of record exists yet. `bg_transport.py` is the planted-truth reproduction; its `--field=test` run is
exploratory and is repeated in Stage 2 under the checks below.

## 1. Planted truth: CLD's Proposition 3 on the background, through my own code

`bg_transport.py` writes the linearized operators of E1–E4 by hand, shifts d/dx on the perturbation by −nΦ', and
collects powers of h = √ε. CLD's `largeD_transport_sympy.py` differentiates the nonlinear equations in a parameter and
divides by the exponential. The two share E1–E4 and the ansatz, nothing else. Background corrections m3, c2, b3 (the
next terms of m, c, b) are left as unknown functions to show where they enter. Runtime 15 s, `nice -n 10`, sympy
1.14.0, python 3.14.10.

| id | check | result (full linearization, μ = 0) |
|---|---|---|
| R0 | E1, E2 of the background c0, b0 to O(ε), c(1) = 1 | zero residual; first non-zero order is h⁴ (m3, c2, b3 enter there) |
| R1 | leading 2×2 system singular only at Φ' ∈ {0, 1/(x(1−x²))} | pass (checked symbolically) |
| R2 | null vector | B = A(1−x)/(1+x) |
| R3 | half-integer orders | identically zero |
| R4 | δb, δc | E1, E2 start at h³ relative; β = 4(x−1)AF, γ = 4(x−1)²(x+1)AF |
| R5 | (1+x)E3 − (1−x)E4 at h² | a1, b1, β, γ, m3, c2, b3 all absent; equals −2/(1+x) × the transport target, exactly |
| R6 | β, γ in R5 | absent; they first appear at h⁴ |
| R7 | closed form A = A0(θ₀) x/(1−x) exp(−∫₀ˣ 2tF²/(1−t²)dt), θ₀ = θ − ω ln(1−x²) | chain rule and ODE checked symbolically; PDE residual 4×10⁻³¹ at 30 digits (numerical evidence) |

This is CLD's own check, to its order (the ratio −2/(1+x), a1 and b1 dropping out, δb and δc at ε^{3/2}). No
discrepancy. Controls, each declared in the raw README before it ran, each fired as declared:

| mutation | declared | fired |
|---|---|---|
| `phi` Φ' = 1/(x(1+x²)) | R1 fails | R1, R2, R5 |
| `nexp` exponent n → n−1 | R5 fails, R1 and R2 pass | R5 only |
| `dcord` δb, δc at h¹ not h³ | R6 fails | R4, R5, R6 |
| `gsign` sign of G flipped | nothing fires (G is one order past the transport) | none |
| `bgc` c0 coefficient doubled | R0 fails | R0, R5 |
| `char` θ₀ = θ + ω ln(1−x²) | R7c fails | R7c |

## 2. The test field with δc = 0, in E1–E4

The test field is a second massless field ψ on the critical background, so it has its own pair (p, m) obeying the
same E3, E4 with c, b frozen. It enters E1, E2 only at second order, so δc = δb = 0 at first order.

| equation | full linearization | test field |
|---|---|---|
| E1, E2 | δc, δb carry the perturbation | not used; the background supplies c, b |
| E3 | x(x−c)δp_x − xδc p_x − δG p + δc p … | x(x−c)δp_x + x(μ+ω∂θ)δp = Gδp − cδp + (n/2)c(δp+δm) |
| E4 | same, with m | same, with m |

The perturbation is e^{μτ}f(θ), so ∂τ → μ + ω∂θ. Of the background only c enters at the transport order (c0 =
1 − εF²(1−x²)); G multiplies δp one order further out, and p0, m0, b0 do not appear.

## 3. WKB ansatz for the test field

| field | ansatz | orders |
|---|---|---|
| δp | e^{−nΦ}(A + εa1 + ε²a2) | n¹: Φ' fixed; n⁰: transport; n⁻¹: next transport |
| δm | e^{−nΦ}(B + εb1 + ε²b2) | B = A(1−x)/(1+x) |
| Φ | ln x − ½ln(1−x²) | e^{−nΦ} = 1 at x = 1/√2 for every n |

Order n¹ forces Φ' = 1/(x(1−x²)) and the null vector. Order n⁰ is solvable only if the left null vector (1+x, −(1−x))
kills the forcing; that is the transport equation, with μ included (exploratory run, symbolic μ, ratio −2/(1+x)):

    x(1−x²)A_x − 2x²(μ + ω∂θ)A = (1 + x − 2x²F(θ)²)A

Closed form: A = A0(θ₀) · x/(1−x) · (1−x²)^{−μ} · exp(−∫₀ˣ 2tF²(θ₀ + ω ln(1−t²))/(1−t²) dt), θ₀ = θ − ω ln(1−x²).
For the harmonic e^{iνθ₀}, s = μ + iνω replaces CLD's s = iμω, and near x = 1 the exponent of (1−x) is
Λ = n/2 − 1 − s + ⟨F²⟩, as in CLD.

## 4. Where μ can enter, and what counts as a condition

μ enters the order-n⁰ equation as the single term −2x²μA, and nowhere else at this order. A condition on μ is an equation
g(μ) = 0, g not constant, left after every free function (A0, a1, b1) is eliminated. There are three places to look.

| place | what would be a condition | predicted |
|---|---|---|
| solvability at order n⁰, n⁻¹ | a relation with no free amplitude | none: each is a first-order equation along real characteristics; μ shifts the multiplier only |
| the transport map A0 ↦ A at fixed x | a zero of the multiplier x/(1−x)(1−x²)^{−μ}e^{−J} for some real x in (0,1), i.e. non-invertibility | none: it is non-zero for every complex μ; the map is multiplication composed with a shift independent of μ |
| the connection coefficient at x = 1 | C(μ) = 0 | C = (non-vanishing maps) × S(μ), so C = 0 ⇔ S(μ) = 0, which is #34's condition |

So the predicted answer is: no condition arises at orders n⁰ or n⁻¹, and the light cone's condition is #34's
condition carried over by invertible maps. It would add no number, and μ∞ = −1.0020 ± 0.0026 would stand as #34's. The
status words: the transport and its invertibility *checked symbolically*; the matching and the half-monodromy at F ≠ 0
*conjecture* (CLD's gaps (a)–(c)); the F = 0 check below *numerical evidence*.

A planted truth for the whole chain. At F = 0 the test field is CLD's Proposition 2, so C(n,s) =
Γ((n+1)/2)Γ(s+1−n/2)/(Γ((1+s)/2)Γ((2+s)/2)) is exact, and its large-n form is −i√(2π)(n+1)^{s+1/2}e^{−iπΛ}/Γ(1+s). The
zeros of C in s are s = −1, −2, −3, …, where the regular solution is a polynomial and so analytic at x = 1. The inner
heat equation of #34 has the same set. Stage 2 scans C for sign changes at non-integer n (to avoid the logarithmic case
at integer Λ) and expects exactly those zeros.

Edge cases I will report rather than hide: at integer Λ (s = n/2 − 1 − j) the singular branch is analytic or
logarithmic and C has a pole; those s are O(n), far from μ∞. For even n at integer s the product 0·∞ in C must be
treated as a limit.

## 5. Controls, with what each must do (declared before it runs)

| control | what | must do |
|---|---|---|
| full linearization (`--mutate=dc`, δb, δc kept, cubic 3/4) | same outer transport and the same map to C | the order-n⁰ transport is identical (δb, δc first enter at h⁴); the check "order n⁻¹ equals the test field's" must fire. The difference between the test field and the full linearization sits in S(μ), not in the outer map, so the light cone cannot tell them apart. If the order-n⁰ transport differed, CLD's Proposition 3 and my R5 would disagree: stop and report |
| wrong WKB exponent `phi` | Φ' wrong | fails R1: only A = B = 0 survives |
| wrong exponent `nexp` | (n−1)Φ | fails R5: the order-n⁰ equation has a leftover A-term |
| `mux` | μ dropped from the transport | fails the check that the combination equals the target with the μ term; the closed form then lacks (1−x²)^{−μ} |
| `g1sign` | sign of G(1) in the Frobenius exponent at x = 1 | fails the agreement of the WKB light-cone exponent with the exact Frobenius exponent, ⟨F²⟩ → −⟨F²⟩ |
| `cwrong` | Γ((1+s)/2)Γ((2+s)/2) replaced by Γ(s/2)Γ((1+s)/2) in C(n,s) | the zero set moves to s = 0, −1, −2, …; the scan fails against −1, −2, … |
| `bgc`, `char`, `dcord` | as in Stage 1 | as in Stage 1 |

## 6. Order of the check, and stops

1. Reproduction (Stage 1, done).
2. Test field: the n⁰ transport with symbolic μ (run, 11 s), its closed form, non-vanishing of the multiplier.
3. Exact Frobenius exponent of E3 at x = 1 with G(1) ≈ 2εF²: Λ = (n/2 − s)/(1 − G1) − 1 expands to
   n/2 − 1 − s + ⟨F²⟩ + O(1/n), the exponent of the closed form near x = 1.
4. Order n⁻¹ for the test field (a2, b2 at h⁴): the solvability condition has the same form, so no condition on μ.
5. F = 0 scan of C(n,s) with mpmath at 40 digits, n = 18.5, 40.3 and 100.7, s in [−4.5, 2].

Stops: one sympy run is stopped by its PID at 20 min of wall time; the step is then recorded as not finished with the
order reached. A cap of h⁴ on the expansion. If step 4 does not finish, it is evaluated at fixed rational points in x and
a concrete F and A0 instead of symbolically, and is reported as *numerical evidence*, not *checked symbolically*.

## 7. Not in scope, for the coordinator to decide

- S(μ) at F ≠ 0 is taken from #34 and not recomputed.
- CLD's gaps (a)–(c): Borel summability, uniformity in the harmonic index, and matching of the outer amplitude
  (1−x)⁻¹ to the Frobenius solution. Step 3 checks only that the exponents agree.
- A direct numerical test of C(μ) against S(μ) at F ≠ 0 would need the inner solver of #34 and the outer chain
  together. Candidate follow-up, with the coordinator.

## 8. Outputs of Stage 2

`notes/wormhole_next/light_cone_test_field.{py,md}` and `light_cone_test_field_output.txt`; the script takes `--mutate=`
for each control above, exits non-zero when a check fails, and states "what the code proves" apart from the claim.
