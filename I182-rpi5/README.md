# I182-rpi5: case (c) of two products, u = A(x) R(ρ) + B(x) + v with det R₃ = 0

Machine rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores shared), one process at a time, nice 10. Issue
https://github.com/nmoinvaz/negative-mass/issues/182 . Worktree `~/Source/negative-mass-i182`, branch `wip/i182-two-product-c`.
sympy 1.14.0, mpmath 1.3.0, Singular 4.4.1 (char 0, exact `std`, an independent confirmation of every unit ideal).
Script `notes/warp/sum_products_c.py`, its stdout `notes/warp/sum_products_c_output.txt`, note `notes/warp/sum_products_c.md`.
Imported read-only: `sum_products.py` (E = 8D, 376 terms, the jet symbols, `blocks`, `D_of`, `zero`).

**Order of events, stated plainly.** The proof route below (the Zariski split of the ρ-curve, the weight bound, the valuation
table, the explicit x-side) was found before this README was written. Development runs of the script are in `dev/`
(`sum_products_c_dev1.py` and `dev_run1.*`, the controls' logs in `dev1_ctl/`); they computed the effect of every control
(§6). The criteria of §5 are coded exactly as worded. The script is frozen before the runs of record.

## 1. Setting

I ⊂ ℝ, J ⊂ (0, ∞) open intervals, u = A(x)R(ρ) + B(x) + v, v real, D = det R₃ = 0 as in #169 (E = 8D). This is #169's case
(c): X₁ = A, X₂ = B, R₁ = R, R₂ = 1, so δ ≡ 0 (1 ∈ V_R). The issue's nondegeneracy is W_x ≠ 0 and α ≠ 0. With a₀, a₁, a₂ = R,
R′, S = R″ + R′/ρ and P = a₁², E at b = (1, 0, 0) is a₁² E′, E′ a polynomial of degree 2 in S with the 12 monomials
S², S, RS, P², P, RP, R²P, 1, R, R², R³, R⁴ (the 12 ρ-functions of #169 §6). The v is absorbed: E′(B, v) = E′(B + v, 0).

The theorem to prove: **D = 0 on a box forces A′ ≡ 0 or R′ ≡ 0** (so no solution under α ≠ 0, which gives A′ ≢ 0, and W_ρ ≠
0, which gives R′ ≢ 0). No assumption on B.

## 2. Method

Write f_k(x) for the x-coefficient of the k-th monomial: f(S²) = −A⁴, f(P²) = A⁶, f(RS) = −6A²A′², f(R²P) = 9A⁴A′², f(R⁴) =
f12 = −2A²(AA″ + A′²)(2AA″ − 7A′²), f(R³) = f11 (linear in B, B′, B″), and with m = 2AB′ + A′B: f(S) = −2AA′m, f(P) = A²(m² +
A′²), f(RP) = 6A³A′m. Compact form: A²E′ = U₁U₂ − U₃² with U₁ = A′² + A⁴P + 2A²Θ, U₂ = y² + A⁴P − 2A²Θ, U₃ = A³S + A′y, y =
3AA′R + m, Θ = u_x² + u u_xx.

Shrink so that A A′ R′ ≠ 0 (otherwise A′ ≡ 0 or R′ ≡ 0). Let Γ(ρ) = (R, P, S)(ρ) and 𝔭 = {φ ∈ ℝ[R, P, S] : φ∘Γ ≡ 0}, made
prime by shrinking J (ascending chain of ideals, Baire). E′_x ∈ 𝔭 for every x.

- **dim 3** (𝔭 = 0): E′_x is a nonzero polynomial (f(S²) = −A⁴ ≠ 0). Impossible.
- **dim 2** (𝔭 = (φ), φ irreducible). deg_S φ = 0: φ divides the leading S-coefficient −A⁴, impossible. deg_S φ ≥ 3: impossible (deg_S E′_x = 2, E′_x ≠ 0). deg_S φ = 2: E′_x =
  c(x) φ, so F(x) is proportional to a fixed vector and f(P²)/f(S²) = −A² is constant, A′ ≡ 0. deg_S φ = 1: E′_x = (aS + b)(k₁S
  + k₀) with a k₁ = −A⁴, so S = σ(R, P) is a polynomial. Weights (R, P) = (1, 2): the top form of σ² cannot cancel unless the
  weighted degree of σ is ≤ 2, so σ = s₀ + s₁R + s₂R² + s₃P. The 9 coefficient equations of E′(R, P, σ) = 0 in the x-jets
  and s, with t A A′ − 1, are the unit ideal over ℚ (Singular, sympy).
- **dim 1**: R is algebraic over ℝ(ρ). At a pole of R at a finite ρ (or ρ = 0), R ~ cΔ^γ, γ < 0: P² has the strictly least
  exponent, f(P²) = A⁶ ≠ 0, impossible. So R has a pole at ρ = ∞, R ~ cρ^γ, γ > 0 rational. Strictly greatest exponent: R⁴
  gives f12 = 0. Then R³ (γ < 2) gives f11 = 0, R²P (γ > 2) gives f(R²P) = 0, impossible, and γ = 2 is the tie R³, R²P: f11 =
  −4c·f(R²P). f12 = 0 gives A = κ x^(1/2) or κ x^(−2/5) (after a translation of x), f11 = λ f(R²P) is a linear Euler equation, so B is
  an explicit 3-parameter family, and the class coefficients of E′ in the powers of x are the unit ideal with t P − 1.

By hand, not in the script: the Noetherian shrinking to a prime ideal, the principal-ideal and degree arguments, the weighted-degree
argument, the passage from dimension 1 to an algebraic R, Puiseux expansions at places and the strict-dominance argument, the
independence of distinct leading exponents and of distinct powers of x, the reductions by translation, gauge κ and reflection.

## 3. Strata (relations among the 12 ρ-functions), and where each is decided

| stratum | where decided |
|---|---|
| no relation among R, P, S (dim 3) | f(S²) ≠ 0 |
| one relation φ(R, P, S) = 0, deg_S φ = 0 or 2 | leading coefficient, f(P²)/f(S²) |
| S = σ(R, P), σ of weighted degree ≤ 2 (includes the additive family S = ε(P + 2c²), which needs A′ = 0) | unit ideal for A A′ ≠ 0 |
| R, P, S pairwise dependent (R algebraic): d_G = 5 (R = ρ²), 7 (R = ρ), 8 (R = ρ^(2/3)), 10 (R = ρ^(1/2)), … | poles; f12 = 0; A, B explicit; unit ideal |

The rank bound d_F + d_G ≤ 12 with d_G ≥ 5 is not used in the proof; `strata` records exact d_G of the power-law ρ-sides and
the bound d_F ≥ 4 on the x-side, so that the rank bound alone leaves γ = 2, 1, 2/3.

## 4. Planted cases (first, through the same code)

The additive family of #80 (A = 1, B = c x, S = ε(R′² + 2c²)) is the case A′ = 0.
- **`plant` (a)** E′ at (A, A′, A″, B′, B″) = (1, 0, 0, c, 0) is (P + 2c²)² − S² identically in (R, P, S).
- **(b)** The σ-system of the dim-2 case at these jets (c = 3/10) has exactly the solutions σ = ε(P + 2c²), ε = ±1 (Gröbner
  basis over ℚ: s₁, s₂, s₀ − 2c²s₃, s₃² − 1). The same system with t A A′ − 1 is the unit ideal (C3), and without the
  saturation by A′ it is proper and the additive point is a zero.
- **(c)** A perturbed member X = c x + x²/10, at x = 1 (jets B = c + 1/10, B′ = c + 1/5, B″ = 1/5): the system is the unit ideal.
- **(d)** A perturbed ρ-side R + ρ³/10 with S = ε(R′² + 2c²) for R: E′ is a nonzero polynomial in (R′, ρ) and nonzero at three exact
  points, for both ε.

## 5. Criteria (each can fail; a check passes iff every item holds)

- **C1 `engine`.** E at b = (1, 0, 0) is divisible by a₁²; E′ has exactly the 12 monomials; its 12 x-coefficients equal the typed forms of §2;
  E′(B, v) = E′(B + v, 0); A²E′ = U₁U₂ − U₃²; E′(κA; R, P, S) = κ² E′(A; κR, κ²P, κS); E′ is invariant under (A′, B′) → (−A′, −B′);
  8D from derivatives of u = (x² + x/3 + 1)(ρ³ − ρ² + 2ρ) + x³ − 2x + 2/5 at three exact rational points equals a₁²E′ evaluated on the jets.
  *Shared with the engine:* the formula for D (`D_of`, `blocks`), E from #169.
- **C2 `plant`.** All items (a) to (d) of §4.
- **C3 `case_i`.** The S-support {S², S, RS} and the 9 monomials of H; weight (1, 2): h = 4, d ≤ 2, the allowed σ-monomials are 1, R, R², P;
  the coefficient equations with t A A′ − 1 are the unit ideal over ℚ by Singular **and** by sympy; with t A − 1 (A′ allowed to vanish) the ideal is proper and
  the additive point (A, A′, A″, B″, B′, s) = (1, 0, 0, 0, 3/10, 2c², 0, 0, 1) is a zero; σ with the extra monomial R P is also the unit ideal.
- **C4 `case_ii_p`.** Leading coefficients: S ~ cγ²ρ^(γ−2) at 0 and ∞, cγ(γ−1)Δ^(γ−2) at a finite pole, P ~ c²γ²…; γ < 0: P² strictly least exponent over all 11
  other monomials; γ > 0: R⁴ strictly greatest; 0 < γ < 2: R³ strictly greatest after R⁴; γ > 2: R²P strictly greatest after R⁴; γ = 2: exactly R³ and R²P at exponent 6,
  with leading coefficients c³ and 4c⁴.
- **C5 `case_ii_x`.** f12 = −2A²(AA″ + A′²)(2AA″ − 7A′²); (A²)″/2 = AA″ + A′²; (A^(−5/2))″ = −(5/4)A^(−9/2)(2AA″ − 7A′²); f12 = 0 on x^(1/2) and x^(−2/5);
  for each, the indicial polynomial of f11 = 0 has two distinct roots (±1/2; −1/5, −2/5), B = k x^p + β₁x^q₁ + β₂x^q₂ has f11 = λ f(R²P) with λ = 12k (resp. −36k/5), and
  the class coefficients of E′ with t P − 1 are the unit ideal in ℚ[t, R, P, S, k, β₁, β₂] by Singular and by sympy.
- **C6 `strata`.** Exact d_G = number of distinct exponents of the 12 monomials of R = ρ^γ: γ = 2: 5, 1: 7, 2/3: 8, 1/2: 10, 3: 11; and the four f(S²), f(RS), f(P²), f(R²P)
  are distinct powers of x for A = x^(1/2), x^(−2/5), so d_F ≥ 4.

- **C7 `cross`.** An independent route for nine explicit power-law ρ-sides R = ρ^γ, γ ∈ {2, 3, 1, 1/2, 2/3, 3/2, 4, 1/3, 5/2}: E′ expanded in the Laurent monomials of ρ
  has as many class coefficients as `strata`'s d_G, and with t A A′ − 1 they are the unit ideal over ℚ (Singular). It shares only E′ with the proof; no Zariski, valuation or weight argument.

## 6. Controls (`--mutate=NAME`), the computed effect of each

Each effect was computed in a development run before it is declared here (dev runs 2, 3 and 4 in `dev/`: `dev_run2.log` and `dev2_ctl/` for the first 13, `dev3_ctl/`
for `c-case1-weight`, `c-cross-s`, `c-x-part`, `c-case1-drop`, `c-x-part-scale`, and `sum_products_c_dev4.py` for the corrected `case_ii_x`).
A control passes iff exactly its target check fails.

| control | target | the change | computed effect |
|---|---|---|---|
| `c-compact-sign` | engine | U₃ = A³S − A′y | the compact-form item is False, every other item True |
| `c-v-shift` | engine | v absorbed as B → B − v | the v-absorption item is False |
| `c-engine-lap` | engine | u_ρρ without u_ρ/ρ in the explicit-u check | the derivative item (three exact points) is False |
| `c-gauge-pow` | engine | κ³ in place of κ² in the gauge identity | the gauge item is False |
| `c-reflect` | engine | reflection x → −x as A′ → −A′ only | the reflection item is False |
| `c-plant-const` | plant | the planted relation S = ε(P + c²) | item (b), the exact σ-system, is False |
| `c-plant-xpert` | plant | planted jets with B″ = 1/5 | item (b) is False (the system is the unit ideal) |
| `c-pert-zero` | plant | δ = 0 in the perturbed-R test | item (d) is False (E′ = 0) |
| `c-case1-nosat` | case_i | saturation by A only (A′ may vanish) | the unit-ideal items (Singular and sympy) are False; the additive family is in the variety |
| `c-case1-weight` | case_i | weights (R, P) = (1, 1) | the allowed σ-monomials are six, not four; the weight item is False |
| `c-pole-lap` | case_ii_p | S = R″ only | the leading-coefficient item is False (cγ(γ − 1) at ∞ in place of cγ²) |
| `c-pole-expo` | case_ii_p | exponent of P taken as 2γ | the five strict-dominance items are False, the coefficient item True |
| `c-x-exp` | case_ii_x | A = x^(−1/5) in place of x^(−2/5) | f12 ≠ 0 on it (the f12 = 0 item is False); no real indicial roots, no family |
| `c-x-part` | case_ii_x | particular solutions x³ and x² in place of x^(5/2) and x^(8/5) | λ = f11/f(R²P) depends on x for both families: the relation item is False |
| `c-strata-s` | strata | leading exponent of S taken as γ − 1 | d_G = 7, 5, 9, 8, 11 in place of 5, 7, 8, 10, 11 |
| `c-cross-s` | cross | S = R″ only in the explicit ρ-sides | R = ρ gives 5 classes in place of d_G = 7 (S ≡ 0); the count item is False |

Declared silent (reported, not counted among the 16 fired controls):
- `c-case1-drop` (case_i): the R³ coefficient equation dropped. The other 8 equations are already the unit ideal; dev run 3 `c-case1-drop`: 3 passed, 0 failed.
- `c-x-part-scale` (case_ii_x): the particular solution with 2k in place of k, a reparametrization of k (λ = 24k). 3 passed, 0 failed.
A first version of `c-x-part` (exponent change) was also silent in dev run 3, because `case_ii_x` derived λ from the family itself and so accepted a λ that depends on x; the check was
corrected to require a constant λ (`sum_products_c_dev4.py`), after which `c-x-part` fires and `c-x-part-scale` stays silent.

## 7. Runs of record

`launch_record.sh N` runs the checks, then every control, under `nice -n 10`; logs are never overwritten (`logs/run_N.*`). Script frozen at `3851a58`
(`wip/i182-two-product-c`, sha256 `d801311a…523c` in `logs/run_01.sha256`), started as the transient unit `nm-i182-record` with `OOMScoreAdjust=500`.

**Run 01** (`logs/run_01.log`, `.time`, `.rc`, `.start`, `.end`, `run_01_ctl/`): exit 0, 7 of 7 checks pass, all 16 controls fire on their target and on no other check, the 2 declared-silent controls are silent.
Per check, seconds: `engine` 0.7, `plant` 0.2, `case_i` 36.9, `case_ii_p` 0.6, `case_ii_x` 2.7, `strata` 0.0, `cross` 5.5 (47 s). Whole run 5 min 26 s, 70 MB peak resident (`/usr/bin/time -v`).
The note `notes/warp/sum_products_c.md` and `sum_products_c_output.txt` (a copy of `logs/run_01.log`) are committed at `1b7956c`.

**Result.** Case (c) has no solution: D = 0 for u = A(x)R(ρ) + B(x) + v forces A′ ≡ 0 or R′ ≡ 0, for every v and every B (the additive family is the case A′ = 0).
Hand steps for an independent read: the Noetherian shrinking to a prime ideal, the three cases of deg_S φ, the passage from dimension 1 to R algebraic, the weighted-degree argument, and the
valuation (strict-dominance) argument at the places of the algebraic function field.

## 8. Dev probes kept in `dev/`

`d1_structure.py` (E′ and its 12 coefficients), `d3_rho2_modp.py` (R = ρ², unit ideal mod 32003), `d6_x_half.py`, `d7_x_m25.py` (the explicit x-families, classes per power of x),
`d8_case_i_singular.py` (σ-system, Singular over ℚ, with and without the A′ saturation), `d10_wide_sigma.*` (σ over all R^iP^j, i ≤ 3, j ≤ 1: 21 equations, unit ideal over ℚ, 70 s),
`d11_cross_powerlaws.*` (the power-law cross-check, nine ρ-sides). Dev runs: `dev_run1.*` (stopped by hand, `dev_run1.note`), `dev_run2.*`, `dev3.sh`, `dev3_ctl/`.
