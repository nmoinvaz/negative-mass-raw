## Design (written before the runs of record)

Fixed before any run of record. Development runs (to get the code working, and to compute each mutation's effect before it is declared
below) are listed as such in the output. Status words as in AGENTS.md. No sentence here says a result is new; the closest prior work is
`horizon_literature.md` §4 and §6 (#260), read, not recalled. Amendments after this point are listed under "Amendments" with the reason.

### The problem

Background: the sourced Simpson–Visser black bounce of #223 (`bounce.py`, [BW22]), units a = b = 1, M = m a, signature −+++:
`R = √(x²+1)`, `A = 1 − 2m/R`, `φ = √2 arctan x` (canonical, ε = −1), `V = 4m/(5R⁵)`, `Λ = 6m/(5R⁵)` (magnetic NED energy density). Field
equations `R_μν = ε∂_μφ∂_νφ + V g_μν + S_μ g_μν`, `S_t = S_x = Λ + rΛ′/2`, `S_θ = Λ`, `ε□φ = V_φ`. Extremal member m = 1/2 (a = 2M):
`A ≈ x²/2`, a double zero at the throat x = 0, R′(0) = 0, κ = 0. Radial (l = 0) perturbations (δr, δF, δφ) in a double-null chart.

### The chart at κ = 0

Static null coordinates `u = t − x*`, `v = t + x*`, `dx* = dx/A`. For m = 1/2, `x* = x − (1+R)/x + asinh x = P(x)/x`,
`P = x² − 1 − R + x asinh x`. The Laurent series of x* has only odd powers (R is even and analytic), so there is no logarithm, unlike extremal
Reissner–Nordström. H⁺ is u = ∞. The chart is **(v, U) with U = −1/u**:

- `x* = (1+vU)/(2U)`, so `s := 1/x* = 2U/(1+vU) = x/P(x)`. The function x/P is analytic and odd at x = 0, so x(v, U) is analytic across U = 0
  (U > 0 is the region x < 0 beyond the throat; the chart has no bifurcation surface).
- Metric `−2E dU dv + r²dΩ²` with `E = e^{−F} = A/(2U²) = 2P(x)²/(R(R+1)(1+vU)²)`. At U = 0: x = 0, P = −2, E = 4: finite and nonzero.
- Jets: `x_v = A/2`, `x_U = −E`, `r_v = R′A/2`, `r_U = −R′E`, `F_v = −A′/2`. On U = 0: r_v = r_U = φ_v = F_v = 0, and `r_UU = 16`.
- The Killing field is `T = ∂_v + U²∂_U`, equal to ∂_v on H⁺ and with `∇_T T = 0` there (κ = 0). v is an affine parameter along H⁺.

What it shares with #248's scheme: the double-null form `−2e^{−F}dp dq + r²dΩ²`, the three evolution equations and two constraints (n = 2, ε = −1), the
linearization `U_pq = B0 U + Bp U_p + Bq U_q`, U = (δr, δF, δφ), whose coefficients depend on the background only through the jets
(r, r_p, r_q, φ_p, φ_q, e^{−F}, V, V_φ, V_φφ), and the cell scheme of `linear._cell` (second order, cell-centre averages), and the data
construction (δφ a pulse, δF = 0, δr from the linearized constraint along the ray with corner constants). What differs: the chart (v, U) instead of
(V = e^{κv}, U), because κ = 0; the background jets; and the NED source (the extra Λ terms, absent from #248's potential-only system).
The non-extremal planted contrast uses `U = −e^{−κu}`, i.e. `Π̃ = −U e^{κv} = e^{2κx*}`, the Kruskal-type chart without S, in the same code.

### Hypotheses (not claims)

H1. On U = 0, `δC_vv = δr_vv` (r_v = F_v = φ_v = 0 there; NED has T_vv = 0), so `δr_H = c₁ + c₂ v`. Both are gauge invariant because
R′(0) = 0, so r_v = r_U = 0 on H⁺ and every pure gauge has `δr_H = 0`. For data zero on H⁺ before some v, c₁ = c₂ = 0 (class R).
H2. The gauge-invariant combination is `Ỹ = δr − (R′/φ′)δφ`, `R′/φ′ = xR/√2`, which is 0 at x = 0, so `Ỹ_H = δr_H`.
H3. The transverse derivatives `∂_U δr`, `∂_U δφ` on H⁺ are gauge dependent (`∂_U L_ξ r = η(0)·16` on H⁺) and their v-law is to be read, not assumed.

### Planted cases and controls (written down first)

| id | what | known answer | pass rule |
|---|---|---|---|
| P1 | exact pure gauge `L_ξ(member)`, `ξ = ξ(v)∂_v + η(U)∂_U`, m = 1/2, through the solver: both rays from the exact fields, march, compare on the whole rectangle | `δr = ξr_v + ηr_U`, `δφ = ξφ_v + ηφ_U`, `δF = ξF_v + ηF_U − ξ′ − η′`. On H⁺: δr_H = δφ_H = 0 exactly; `∂_Uδr_H = 16 η(0)` | relative max error (to max\|exact\|) after Richardson of the pairs (k, k+1) at the two finest pairs ≤ 1e-8; raw Cauchy ratio of the errors in [3.8, 4.2]; `max\|δr_H\|` ≤ 1e-8 of the field maximum after Richardson; `∂_Uδr_H` within 1e-6 of 16η(0) |
| P2 | exact pure gauge at m = 0.52 (κ = 0.1321, x_h = 0.2857, R′(x_h) = 0.2857/1.04 ≠ 0), through the same solver, Kruskal-type chart | `δr_H = −η(0)R′(x_h)K e^{κv}`, `K = 2 x_h R_h e^{−2κ(x_h + 2m asinh x_h)}`, `R_h = 2m`; `Ỹ_H = 0` | the fit `c₁ + c₂e^{κv}` returns c₁ = 0 and the known c₂ to 1e-8 relative after Richardson; Ỹ_H max ≤ 1e-8 |
| P3 | the non-extremal member, class L data | law `c₁ + c₂ e^{κv}` (#248/#261) | exponential-fit residual falls ×4 per halving; the linear-fit residual does not fall (stays above 10× the exponential's at the finest level) |
| C1 | class R at m = 1/2 (a pulse on the ray U = U₀, support v ∈ [3, 9], zero on the ray v = 0) | δr_H ≡ 0 (H1, from δr_vv = 0 and zero values before the support) | max \|δr_H\| / max \|δr\| falls ×4 per halving to ≤ 1e-6 at the finest level |
| C2 | the symbolic static-mode check against `bounce.py` | the time-independent solutions of the chart's linearized system have Ỹ obeying `bounce.py`'s W = 0 equation | residual identically 0 after the constraint |
| C3 | independent transport of c₁, c₂ along the data ray v = 0 (no 2D solver) | `c₂ = δr_v(0, 0)` from the ODE `∂_U(U_v) = B0 U + Bp U_v + Bq U_U` integrated from U₀ to 0 with the ray data and the U₀-ray derivative | agrees with the 2D fit to 1e-6 relative at the finest level, class L and G |

A control that fires on real data (C1 ≠ 0, the linear fit not converging for m = 1/2, P1 or P2 failing) stops the work until the cause is known.
No threshold is changed to pass a check.

### Grids

Rectangle for m = 1/2: v ∈ [0, 12], U ∈ [−0.06, 0.06] (1 + vU ≥ 0.28, so x ≲ 0.8 on the exterior ray). Levels k = 0…5, `Nv = 120·2^k`,
`Nu = 24·2^k` (h_v = 0.1/2^k, h_U = 0.005/2^k); the horizon is the node i = Nu/2. Level 5 has 3.0e6 cells. The finest run is timed first.
Contrast m = 0.52: same rectangle. Data: class L, a Gaussian δφ pulse of amplitude 1e-3, centre U = 0, width 0.015, on the ray v = 0; class R, centre
v = 6, width 1.0, on the ray U = U₀; G = both; A0, A1R, A1L: corner constants 1e-3 in δr, δr_v, δr_U (the classes of #248).

### What is read

1. `δr_H(v)`: polynomial fits of degree 0 to 3 in an orthonormal basis; the form is the lowest degree whose residual falls ×4 (3.5 to 4.5) per
   halving and whose next coefficient falls. Reported with c₁, c₂ at each level, Richardson of the pairs, and the largest quadratic coefficient.
2. `Ỹ_H` (equal to δr_H at m = 1/2; at m = 0.52 `δr_H − g_h δφ_H`).
3. `∂_Uδr`, `∂_Uδφ`, `∂²_Uδr` on H⁺ against v, by the 4th-order stencil across U = 0: classes L, R, G, and the pure gauge P1 (closed form). Exploratory
   (numerical evidence); compared in words with §4 of `horizon_literature.md` (test fields on extremal horizons; transverse derivatives).

### Checks and their mutations

Declared effects are *predictions*. Each mutation is run in development first; the observed fired set is recorded beside the prediction in the
note, and any difference is reported as a difference.

D-series (`extremal_horizon.py derive`, sympy, exact):

| id | check | mutation | predicted to fire |
|---|---|---|---|
| D1 | the chart's background (any w(U), E = A/(2w), x_v = A/2, x_U = −E) solves the three evolution equations and both constraints derived by brute force from the metric, for m symbolic | `d_lam` (Λ dropped in the angular equation), `d_V` (V coefficient 3/5) | D1 |
| D2 | chart regular at U = 0, κ = 0: series of x, E, r, φ, F_U in (v, U) analytic; E(v,0) = 4; no logarithm | `d_chartw` (w = −U, the κ ≠ 0 form) | D2 |
| D3 | horizon: r_v = r_U = φ_v = F_v = 0 at U = 0; δC_vv = δr_vv; r_UU = 16 | `d_shift` (throat at x₀ = 0.1) | D3 |
| D4 | the linear system equals the derivative of the nonlinear right-hand sides; at Λ = 0 it equals the entries of `horizon_sector.coefK` (transcribed) | `d_cross`, `d_ned` | D4 |
| D5 | pure gauge solves the linear system and constraints for generic ξ(v), η(U); Ỹ invariant | `d_gsign` (sign of ξ′ + η′) | D5 |
| D6 | time-independent solutions: Ỹ obeys `bounce.py`'s W = 0 equation up to a multiple of the constraint; numeric Ṽ against `bounce.Bg.Vhat` | `d_ned`, `d_master` (coefficient of Y′) | D6 |
| D7 | closed forms: sub-extremal K, c₂ of P2, κ, and Π̃(x) = e^{2κx*} against ∫dx/A | `d_K` (K without the exponential) | D7 |

N-series (`extremal_horizon.py check`, numerical):

| id | check | mutation | predicted to fire |
|---|---|---|---|
| N0 | background jets of the code against central differences of r(v,U) and the nonlinear equations at 20 points | `k_E` | N0 |
| N1 | P1 | `k_E` (E ×1.01 in the solver's coefficients), `k_ned`, `k_cross`, `k_dF` (ξ′ sign in the data) | N1 |
| N2 | the horizon law of the six classes at m = 1/2 (degree selection, convergence) | `k_con` (ray constraint sign), `fit_deg0` | N2 |
| N3 | P2 and P3 at m = 0.52 | `k_E`, `k_kappa` (κ ×1.1 in the exponential fit) | N3 |
| N4 | C1 | `k_con` | N4 |
| N5 | C3 | `tr_sign` | N5; `k_E` does not fire it (it shares the coefficients) |
| N6 | the transverse-derivative laws of P1 against the closed form | `k_E` | N6 |

### What this will not show

A Cauchy slice to spatial infinity (the full-slice problem of #258) is not built: data are characteristic, on two rays, as in #248. Nonlinear
fate; polar modes; the late-time limit v → ∞ beyond v = 12. The solver's laws are *numerical evidence*; the derivations are *checked
symbolically*.
