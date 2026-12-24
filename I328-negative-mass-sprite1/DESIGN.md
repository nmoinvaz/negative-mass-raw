# Design of #328 (the opening section of notes/black_universe/mode_energy.md, saved before any run of record)

Code [mode_energy.py](mode_energy.py), output of record [mode_energy_output.txt](mode_energy_output.txt), assembled from negative-mass-raw `I328-negative-mass-sprite1/runs`. Imports #321's series solver
([log_at_S.md](log_at_S.md), `log_at_S.py`, read-only). Sources read before the design: #321 (`log_at_S.md`, `log_at_S.py`), #302 (`horizon_basis.md`), #322 (`remainder.md`), #327 (`log_at_S_beta.md`), and Paper IV's
item "Regular data, singular mode" (`paper/4-black-universes/main.tex`, l. 399–406). Status words as in AGENTS.md. No sentence here says a result is new (the literature was not read for it).


## 1. Design (written before the runs of record)

Written before `mode_energy.py` existed and before any run of record (copy: `DESIGN.md` in the raw folder and in `~/out328`). The only run that preceded it is an exploration of #321's solver (`dev/explore.py` in the raw folder):
N = 5, which fields carry `ln V` terms in the particular solution and in the solution space, and how long the exact solve takes (seconds). It computed no integral. Python `~/venv/bin/python`, one thread, `nice -n 10`,
at most 4 processes, `PYTHONDONTWRITEBYTECODE=1`, 40 digits.

### 1.1 The question and the energy

The mode is the perturbation with gauge-invariant `Y = c₂ V R(ρ(Π))` (#302), taken as #321's particular solution of the log-extended linearized system: fields are polynomials in V, U times 1 or `ln|V|`, double-null
gauge (δr, δΩ, δθ; h_VV = h_UU = 0), N = 7, κ = 2/π, b = 1, G₀ = 1, c₂ = ∂_Vδr on H⁺ = 1 (all results are per c₂², they scale as c₂²), θ = φ/√2. Slice through S: V = s, U = −s, s ∈ (−a, a), normal ∂_N = ∂_V + ∂_U,
tangent ∂_T = ∂_V − ∂_U. On s < 0 the logarithm is `ln|V|` (the formal system holds for either sign, since ∂_V ln|V| = 1/V); this "even-log continuation" is a convention, the constant `B` of
`∂_Nδφ = A ln|s| + B± + …` is not fixed by the equations at S (the homogeneous solution of #302's M′ is regular and ≈ 1), and the checks below use B₊ = B₋.

**Which energy.** The scalar's second-order stress-energy, `T⁽²⁾_ab = ε(δφ_a δφ_b − ½ g_ab (∇δφ)²)` (ε = −1; the potential term `½𝒱″δφ²` is bounded and does not enter finiteness; the sign of ε is dropped, "energy" means this quadratic form).
Three measures, all per unit solid angle (the factor 4π is dropped):

| id | quantity | definition |
|---|---|---|
| E1 | the issue's integral | `∫_{−a}^{a} (∂_Nδφ)² ds` on V = s, U = −s |
| E2 | energy on the slice through S | `E2 = ½ ∫ r² [(n·∂δφ)² + (t̂·∂δφ)²] dℓ`, n the unit normal, `dℓ = √(2Ω₀) ds` the proper length; `= ∫ w(s) [(δφ_V)² + (δφ_U)²] ds`, `w = r₀²/√(2Ω₀)`, `Ω₀(S) = G₀/κ = π/2` |
| F_V | flux through V = ε | `F_V(ε) = ∫_{−u}^{u} r₀² (∂_Uδφ)² dU` at V = ε, u = 0.05 (T_UV has no kinetic part, so the flux of `T⁽²⁾` through V = const along `∂_N` is this) |
| F_U | flux through H⁺ (U = 0) | `F_U(a) = ∫_0^a r₀² (∂_Vδφ)² dV` at U = 0 (the surface on which the log lives: ∂_Vδφ ∼ ln V) |

**Why this decides "finite-energy perturbation".** E2 is the norm of the Cauchy data (δφ, ∂_Nδφ) in H¹ × L² on a slice through S, the space in which the linearized wave equation is well posed for finite-energy data; F_V and
F_U are the fluxes through the two null surfaces that bound the neighborhood of S. In spherical symmetry gravity has no radiative degree, so the null flux of the second-order stress-energy is what the second-order Raychaudhuri
equation integrates. Not computed and not claimed: the gravitational part of the canonical energy of the linearized Einstein–scalar system (terms in δr, δΩ). Instead R9 lists the logarithms of every field of the solution.
#303's Φ is not used: it is linear in the perturbation (it reads c₁) and is not an energy.

### 1.2 Closed forms (stated before the runs)

With `A = −(π/√2) c₂ = −√2/κ` (#302, #321), `B = √2 (f₁₀ + g₁₀ + f₀₁)` and `B_V = √2 (f₁₀ + g₁₀)`, `C_U = √2 f₀₁` (f_ij the V^iU^j, g_ij the V^iU^j ln|V| coefficients of δθ), `L = ln a`, `J(L) = L² − 2L + 2`:

```
∂_N δφ|slice = A ln|s| + B + O(s ln s),   ∂_V δφ|slice = A ln|s| + B_V + O(s ln s),   ∂_U δφ|slice = C_U + O(s)
E1(a)  = 2a [ A² J + 2AB (L − 1) + B² ]                          + O(a³ ln²a)      (the odd cross terms cancel on (−a, a))
E2(a)  = 2a w₀ [ A² J + 2AB_V (L − 1) + B_V² + C_U² ],  w₀ = √(κ/2)   + O(a³ ln²a)
F_U(a) = a [ A² J + 2AB_V (L − 1) + B_V² ]                       + O(a² ln²a)      (r₀(V, 0) = R(0) = 1)
F_V(0) = ∫_{−u}^{u} (√2 ∂_Uδθ(0, U))² dU   exactly (polynomial);   F_V(ε) − F_V(0) = O(ε ln ε)
```

and the exact antiderivative `∫_0^a s^{m−1} lnᵏ s ds = aᵐ Σ_{n=0}^{k} (−1)ⁿ k!/(k−n)! L^{k−n}/m^{n+1}` for the truncated series itself.
The parity argument gives the error orders (a² relative for E1, E2, a for F_U). One further derivative along the slice gives `(d/ds ∂_Nδφ)² ∼ A²/s²`, whose integral diverges as 2A²/δ: the energy of
(δφ_N, ∂_s δφ_N) is infinite and the data are not in H² × H¹ (R8).

### 1.3 Planted truth first (no series solver)

| id | planted case | pass rule |
|---|---|---|
| P1 | `f = A ln|s| + B + Cs` (A, B, C = −1.3, 0.7, 2.1) and `f = ln²|s|`; known integrals from sympy's symbolic integral, over (−a, a), a = 1, ½, 10⁻³ | the production quadrature (`mp.quad`, tanh-sinh on [0, a] and [−a, 0]) equals the sympy value to 1e-12 relative, six cases |
| P2 | divergence detector: tail decades `T_k = ∫_{10^{−k−1}<\|s\|<10^{−k}} f²`, k = 3 … 12; flagged iff `T₁₂/T₈ > 0.1`. Planted: `\|s\|^{−1/2}` and `1/s` (diverge), `ln\|s\|`, `ln²\|s\|`, `\|s\|^{−0.2}` (converge) | the two divergent cases are flagged and the three convergent cases are not (margin ≥ 2 decades: ratios 1, 1 and ≤ 2e-4, 4e-3 …) |
| P3 | a synthetic series `δθ = q V ln\|V\| + f₁₀V + f₀₁U + f₁₁VU + f₂₀V² + g₂₁V²U ln\|V\|` (q = −0.8, 0.3, −0.5, 0.4, 0.25, 0.6) through the whole series → slice code: A, B, B_V, C_U read; E1(a), E2(a) with the planted weight `w = 1 + 2s²` at a = 10⁻³ by (i) the exact antiderivative of the slice polynomial, (ii) the direct quadrature of a numerical derivative of the series (5-point stencil, h = 10⁻⁵\|s\|), against sympy's exact integral of the explicit expression | A, B, B_V, C_U equal to 1e-14; the three E1 and the three E2 values agree to 1e-12 |
| P4 | the same series with weight `r² = 1 + 3Π`, Π = −VU, flux `F_V(ε) = ∫_{−0.05}^{0.05} r² (√2 ∂_Uδθ)² dU` at ε = 10⁻³, 10⁻⁶ against sympy's exact integral, and its limit ε → 0 against the polynomial `F_V(0)` | to 1e-12 relative; `F_V(ε) − F_V(0)` has the sign and size of the planted `ε ln ε` term (its coefficient from sympy, to 1e-3 at ε = 10⁻⁹) |

### 1.4 Checks on the solution of #321

| id | what | pass rule |
|---|---|---|
| R1 | the coefficient of `ln\|s\|` in `∂_Nδφ` along the slice, read from the exact solution by my restriction code | equals `−(π/√2) c₂` to 1e-12 relative |
| R2 | E1 of the series by two routes: the exact antiderivative of the restricted series, and the quadrature of the numerical-derivative evaluator; a = 10⁻², 10⁻⁴ | 1e-12 relative |
| R3 | the issue's acceptance: the closed form E1(a) of Sec. 1.2 (A claimed, B from the series) against the quadrature of the series, a = 10⁻⁵, 10⁻⁶ | relative difference < 1e-6 at both; the difference at 10⁻⁵ over that at 10⁻⁶ in [30, 300] (a² scaling, expected 100); reported at 10⁻⁴ |
| R4 | the same under the solution space: 6 random combinations (seeded) of #321's null vectors added to the particular solution (gauge, and unfixed top-degree coefficients) | A unchanged (1e-12) for each; E1 closed form (A claimed, own B) < 1e-6 at a = 10⁻⁵ for each; B differs between combinations by more than 1e-3\|A\| (the check would be vacuous otherwise) |
| R5 | E2 closed form (A claimed, w₀ from the background closed form, B_V, C_U from the series) against the quadrature of the series with the weight built from my series of r₀ and Ω₀, a = 10⁻⁵, 10⁻⁶ | < 1e-6 at both |
| R6 | flux through V = ε: `F_V(ε)` by quadrature of the evaluator for ε = 10⁻³ … 10⁻¹¹ against the closed polynomial `F_V(0)` | deviation decreasing in ε over the last four decades and < 1e-6 of `F_V(0)` at ε = 10⁻¹⁰ and 10⁻¹¹; `F_V(0)` > 0 |
| R7 | flux through H⁺: F_U closed form (A claimed, B_V from the series) against the quadrature of the series, a = 10⁻⁹, 10⁻¹⁰ | < 1e-6 at both |
| R8 | the divergence detector on real data: the second-order integrand `(d/ds ∂_Nδφ)²` is flagged, its decade integral is `18A²·10ᵏ` to 1e-3 at k = 10; the first-order integrands of E1 and E2 are not flagged | all three |
| R9 | logs of the solution: no term `U^j ln V` with V⁰ in δθ or δr, in the particular solution or any null vector (so ∂_Uδφ is finite on V = 0); the lowest-degree log term of each field is printed | none found |

### 1.5 Mutations, with the checks each must fire (declared before the runs)

Every mutation is run once, `--mutate=NAME`, and the check must exit non-zero. `mutations DIR PREFIX` compares the fired set of each stored log with this table.

| mutation | command | what it does | fires |
|---|---|---|---|
| qscale | series | the claimed log coefficient A in the closed forms × 1.01 (the issue's mutation) | R1, R3, R4, R5, R7, R8 |
| qseries | series | every `ln V` coefficient of the solution (particular and null vectors) × 1.01 | R1, R3, R4, R5, R7, R8 |
| bscale | series | the constant B (B_V) in the closed forms × 1.01 | R3, R4, R5, R7 |
| gl | plant, series | quadrature on [0, a] replaced by 20-point Gauss–Legendre | P1, P3 (plant); R2, R3, R4, R5, R7 (series) |
| half | series | E2 without the tangential term | R5 |
| omega | series | Ω₀ × 2 in the weight of E2 | R5 |
| swapuv | plant, series | flux through V = ε built from ∂_Vδφ | P4 (plant); R6 (series) |
| detect | plant, series | the detector never flags | P2 (plant); R8 (series) |
| logV0 | series | a term `U² ln V` added to δθ | R6, R9 |
| rweight | plant | weight r² → r in the fluxes | P4 |

Expected blind spots: R9 and R6 are not fired by the log scalings; P-checks do not see the series code except P3, P4; the weight r² is tested only by P4 (on the real data r₀² = 1 + O(s⁴) at the grids used);
`gl` does not fire P4, R6 (smooth integrands), P2 (smooth decades).

### 1.6 Grids and bars, fixed

E1, E2: a = 10⁻⁴ (reported), 10⁻⁵, 10⁻⁶ (bar). F_U: a = 10⁻⁹, 10⁻¹⁰. F_V: ε = 10⁻³ … 10⁻¹¹, u = 0.05. No bar is changed after a run. A control that fires on real data stops the work until the cause is known; the result is then
reported as a discrepancy, not fixed quietly.
