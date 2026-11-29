# I460-mac: independent re-derivation of the hand steps of #182 (case (c), u = A(x)R(ρ) + B(x) + v)

Machine: macOS (Apple M5, 32 GB, shared and loaded), Python from `~/Source/negative-mass/.venv`, sympy 1.14.0, at nice 10
with at most 2 processes. Issue: https://github.com/nmoinvaz/negative-mass/issues/460 (under review: #182, `notes/warp/
sum_products_c.md` on main at fabfb55, raw `I182-rpi5`). Branch `wip/i460-review-182` in `~/Source/negative-mass-i460`.
Written 2026-11-29 before the first run of `notes/warp/sum_products_c_review.py` (the script of record). Stop condition:
a run not finished after 30 min of wall time is stopped by its PID and reported.

## What this review shares with #182, and what it does not

Used from #182: E′'s coefficients as typed in §1 of the note (f₁ to f₇, f₁₁, f₁₂ and the compact form), only as comparison
targets for my own derivation; the statements of §2 to §5 (the claims under review). Shared with it, as it is shared by
#80, #160, #169 and #181: the formula D = h(h² − P² − Q² + Y² + Z²) − P(Y² − Z²) + 2QYZ with P = −(u_x² + u u_xx), Q =
−½(u_ρρ + u_ρ/ρ), Z = ½u_xρ, Y = u_xu_ρ + ½u u_xρ, h = ½u_ρ² (`det_classify.md` Setup). Not read before my derivations of
the steps were written: `sum_products_c.py`, `sum_products_c_output.txt`, raw `I182-rpi5`. The script of record imports
nothing from the repository.

Development runs before this README (kept in `dev/`, own sympy, derivations and not checks): `d01_eprime` (E = 8D at R₂
= 1, divided by a₁², 12 monomials), `d02_sigma` (the nine equations of the σ-system), `d03_sigma_ideal` (its Gröbner
basis, timed), `d04_xside` (f₁₂ factorization, f₁₁ on x^a), `d05_classes` and `d06_classes_k0` (E′ on the B families),
`d07_misc` (compact form, gauge, reflection, explicit u, additive family). They fixed what the claims say; the checks and
bars below were written after them and before the script's first run.

## The steps under review and the checks

Notation: A₀,A₁,A₂ = A, A′, A″; B₀,B₁,B₂ likewise; R, P = R′², S = R″ + R′/ρ. E′ = E/R′² with E = 8D.

| check | steps of the note | items and bars (each coded as worded) |
|---|---|---|
| C1 `eprime` | §1 | (a) E = 8D from D's formula and the jets is R′² E′ with E′ a polynomial of exactly 12 monomials, support {S², S, RS, P², P, RP, R²P, 1, R, R², R³, R⁴}; (b) the coefficients of S², S, RS, P², P, RP, R²P, R³, R⁴ equal the typed f_k exactly; (c) A²E′ = U₁U₂ − U₃² exactly (this fixes f₈, f₉, f₁₀); (d) v absorbed: E′ with u = AR + B + v equals E′ at B₀ → B₀ + v; (e) the gauge identity E′(κA; R,P,S) = κ²E′(A; κR, κ²P, κS); (f) E′ invariant under (A₁, B₁) → (−A₁, −B₁); (g) 8D from derivatives of an explicit u at three exact points equals R′²E′; (h) f₈, f₉, f₁₀ have degree 4, 3, 2 in the B-jets |
| C2 `dichotomy` | §3 | (a) E′ has S-degree 2, its S²-coefficient is −A⁴ (free of R, P, S, nonzero), and its S-monomials are S², S, RS; (b) f(P²)/f(S²) = −A² and its x-derivative is −2AA′, so a constant ratio forces A′ ≡ 0; (c) planted: the additive family (A = 1, B = cx) has E′ = (P + 2c²)² − S², a product of two S-degree-1 factors S ∓ (P + 2c²), so its prime is dim 2 with deg_S φ = 1 and σ = ±(P + 2c²) |
| C3 `sigma` | §4 | (a) weights (a, b) = (1, 2): the S-free monomials have weight ≤ 4, so 2d ≤ max(d + 1, 4) gives d ≤ 2 and the allowed σ-monomials are exactly {1, R, R², P}; with an extra monomial P³ the bound is 3; (b) for σ = s₀ + s₁R + s₂R² + s₃P the weight-4 part of E′(R, P, σ) has the three equations A⁴s₃² = A⁶, 2A⁴s₂s₃ = 9A⁴A′², A⁴s₂² = f₁₂ and nothing else; for a σ of weight 3 the weight-6 part is −A⁴σ_top² ≠ 0; (c) the s_i are x-independent and the P² coefficient of E′(R, P, σ) is A⁶ − A⁴s₃², so s₃² = A² makes A² constant, A′ ≡ 0 (my short route, no ideal needed); (d) the certificate 4e₃ − A²[e₂(e₂ + 18A′²) − 4s₂²e₁] = A²(4AA″ − 5A′²)² with e₁, e₂, e₃ read off the three top equations (the pointwise route, which needs the remaining equations to close); (e) cross-check of the note: the nine equations with t A A′ − 1 generate the unit ideal over ℚ (sympy, timed, limit 300 s), and with only t A − 1 the ideal is proper and contains the additive point; (f) planted: at the additive jets (A = 1, B₁ = c, B₂ = 0) the σ-system has exactly σ = ε(P + 2c²), ε = ±1; at the perturbed jets (B₂ = 1/5) it is the unit ideal |
| C4 `poles` | §5 first half | (a) exponents of the 12 monomials are iγ + j(2γ − 2) + k(γ − 2); (b) γ < 0: P² is strictly least, the 11 differences being linear forms positive on γ < 0, exact; (c) leading terms from explicit exact Laurent series (c Δ^γ(1 + dΔ^{1/e}), Δ = ρ − ρ₀, ρ₀ ∈ {0, 1, 5/2}, γ ∈ {−1/2, −1, −3/2, −2/3, −3}): R′² ~ c²γ²Δ^{2γ−2}, S ~ cγ(γ − 1)Δ^{γ−2} (ρ₀ ≠ 0) and cγ²Δ^{γ−2} (ρ₀ = 0); (d) γ > 0 at ∞: R⁴ strictly greatest, with coefficient c⁴ f₁₂, for γ ∈ {1/2, 1, 4/3, 3/2, 2, 5/2, 3}; S ~ cγ²ρ^{γ−2}, P ~ c²γ²ρ^{2γ−2} from exact series; (e) after f₁₂ = 0: 0 < γ < 2 R³ strictly greatest; γ > 2 R²P strictly greatest with coefficient 9A⁴A′² ≠ 0; γ = 2 only R³ and R²P at exponent 6, coefficients c³ and 4c⁴, so f₁₁ = −4c f(R²P) |
| C5 `xside` | §5 x-side | (a) f₁₂ = −2A²(AA″ + A′²)(2AA″ − 7A′²) from my E′; (A²)″ = 2(AA″ + A′²) and (A^(−5/2))″ = −(5/4)A^(−9/2)(2AA″ − 7A′²) identically; the power laws A = x^s with f₁₂ ≡ 0 are exactly s = 1/2, −2/5 (and the constant); (b) the B″ coefficient of f₁₁ is nonzero on both; f₁₁ on B = x^a is (9/8)x^(a−3/2)(2a − 1)(2a + 1) for A = x^(1/2) and −(72/625)x^(a−6)(5a + 1)(5a + 2) for A = x^(−2/5); (c) f₁₁(k x^(5/2)) = 12k f(R²P) for A = x^(1/2), f₁₁(k x^(8/5)) = −(36/5)k f(R²P) for A = x^(−2/5), exactly in x |
| C6 `classes` | §5 end | (a) E′ on the family has 12 (A = x^(1/2)) and 18 (A = x^(−2/5)) distinct powers of x; (b) the top class is 205k⁴ resp. 704k⁴/125, free of R, P, S, β₁, β₂, and by hand from f₈ at B = kx^(5/2): (B₀B₂ + B₁²) → 10k²x³, second factor → −(41/4)k²x⁴, product 205k⁴x⁷; (c) at k = 0 the class of x³ (resp. x^(−12/5)) is exactly P²; (d) the classes with tP − 1 generate the unit ideal over ℚ in ℚ[t, R, P, S, k, β₁, β₂] (sympy, limit 300 s) |
| C7 `plant` | the planted items | (a) E′ at the additive jets is (P + 2c²)² − S² exactly; (b) the exact σ-system at c = 3/10 has exactly σ = ε(P + 2c²); (c) the perturbed X = cx + x²/10 gives the unit ideal (rejected); (d) the perturbed ρ-side R + ρ³/10 with S = ε(R′² + 2c²) makes E′ nonzero at three exact points, both ε |
| C8 `strata` | §6 (not a proof step) | the number of distinct exponents of the 12 ρ-functions R′⁴, R²R′², R⁴, RR′², R³, S², R′², RS, R², S, R, 1 on R = ρ^γ is 5, 7, 8, 10, 11 for γ = 2, 1, 2/3, 1/2, 3 |

Steps with no algebraic content (the Noetherian shrinking to a prime, "height-1 primes of a UFD are principal", the
passage from transcendence degree 1 to R algebraic over ℝ(ρ), the field-of-germs embedding, additivity of Puiseux leading
exponents) are rederived in the note only; they have no `--mutate=` and are marked so in the table of the note.

## Controls (`--mutate=NAME`) and their computed effects

Each mutation changes one coefficient, one exponent or one generator of my own pipeline. A mutation of E′ is applied
after E′ is derived, so C1(a) (the derivation) is reached only by a mutation of D. The effect of every mutation was
computed in a development run (`dev/round2/mut_<name>.log`, FAILED-SET line) before the run of record, and the script
of record holds the same sets in `EXPECT`: a control is ok only if exactly that set of items fails.

Development rounds, disclosed. Round 1 (`dev/round1/`) ran 17 mutations. It showed (i) `m-d-sign` was aimed at C1(a) but
C1(a) is silent under it (the support and divisibility do not depend on the sign), and fires C1(b), C1(c) instead;
(ii) C3(c) was coded from a fixed formula and stayed silent under `m-p2-const`; it now reads the P² coefficient off
E′(R, P, σ), as does the certificate C3(d); (iii) the items C1(a), C1(h), C4(d1), C4(e1), C6(d), C7(c), C7(d) failed under no mutation,
and nothing tested C3(e)'s saturation by A′. Eight controls were added for them (`m-d-drop-h3`, `m-f9-quartic`, `m-no-tAA1`,
`m-inf-exp`, `m-r5-extra`, `m-no-tP`, `m-pert-zero`, `m-pert-r0`) and round 2 (`dev/round2/`) ran all 25. In round 2
every one of the 36 items fails under at least one mutation. Blind spot: a wrong formula for D is shared with #182
(C1(g) uses the same D), so it is caught only by C1(b) and C1(c), which compare with the typed coefficients and the
compact form.

| `--mutate=` | change | items that fail (computed, `dev/round2/mut_*.log`) |
|---|---|---|
| `m-d-sign` | 2QYZ → −2QYZ in D | C1b C1c |
| `m-compact-sign` | U₃ = A³S − A′y in the compact form | C1c |
| `m-v-shift` | B₀ → B₀ − v in the v item | C1d |
| `m-gauge-pow` | κ³ for κ² in the gauge identity | C1e |
| `m-reflect-one` | A₁ → −A₁ only in the reflection item | C1f |
| `m-s2-R` | S² coefficient −A⁴ → −A⁴(1 + R) | C1c C1e C1g C2a C2c C3b C3d C3e C7a C7b |
| `m-p2-const` | P² coefficient A⁶ → A⁴ | C1b C1c C1e C1g C2b C3b C3c C3d C3e C6c |
| `m-p3-extra` | extra monomial P³ in E′ | C1c C1e C1g C2c C3a C3b C3e C4b C4d2 C4e2 C4e3 C6a C7a C7b |
| `m-f12-6` | f₁₂ factor 7 → 6 | C1b C1c C1g C3d C3e C5a C6a |
| `m-f11-22` | the 22 in f₁₁ → 21 | C1b C1c C1g C5b C5c C6a |
| `m-fam-lam` | λ = 13k in place of 12k | C5c |
| `m-p2-zero` | P² coefficient → 0 | C1b C1c C1g C2b C2c C3b C3c C3d C3e C4b C6c C7a C7b |
| `m-r2p-zero` | R²P coefficient → 0 | C1b C1c C1g C3b C3d C3e C4e2 C4e3 C5c |
| `m-val-exp` | S exponent γ − 1 for γ − 2 at a finite pole | C4a C4c |
| `m-plant-c` | σ = ε(P + c²) in the planted σ-system | C7b |
| `m-fam-exp` | B family exponent 5/2 → 3/2 for A = x^(1/2) | C5c C6a C6b |
| `m-dg-s` | S exponent γ − 1 in the d_G count | C8a |
| `m-d-drop-h3` | h³ dropped in D | C1a C1b C1c C2b C2c C3b C3c C3d C3e C4b C6c C7a C7b |
| `m-f9-quartic` | E′ + R B₀⁴ (f₉ of degree 4 in B) | C1c C1e C1g C1h C2c C3e C6a C6b C7a C7b |
| `m-inf-exp` | S exponent γ − 1 for γ − 2 at a pole at ∞ | C4d1 |
| `m-r5-extra` | extra monomial R⁵ in E′ | C1c C1e C1g C2c C3a C3e C4b C4d2 C4e1 C4e2 C4e3 C6a C7a C7b |
| `m-no-tAA1` | saturation t A − 1 in place of t A A′ − 1 in C3(e) | C3e |
| `m-no-tP` | the generator t P − 1 dropped in C6(d) | C6d |
| `m-pert-zero` | B″ = 0 in the perturbed X of C7(c) | C7c |
| `m-pert-r0` | δ = 0 (no ρ³/10) in C7(d) | C7d |

## Run commands

From the worktree root: `~/Source/negative-mass/.venv/bin/python notes/warp/sum_products_c_review.py` (checks, then every
control), `--no-controls`, `--mutate=NAME`. Logs are never overwritten; every run writes `logs/run_NN.*`.

## Result of the run of record

`logs/run_01.out`, `logs/run_01.err` (`/usr/bin/time -l`), `logs/run_01.exit` (exit 0), at script commit `a04ad5c` of
branch `wip/i460-review-182`. 36 of 36 items pass (23 s); 25 of 25 controls fail exactly their declared set (wall
1376 s, peak resident 83 MB). `dev/mut_*.log` are the same files as `dev/round2/mut_*.log`. `dev/base_dev01.log` is the
first development run: C1g (a P-for-ρ-derivative mix-up in the check), C2x (sorting sympy relationals) and C6b (a
wrong divisor) failed there and were repaired in the check code, not in a threshold.

Branch head with the note and output: `06d07fe`.
