# The c = −1.5 floor of the black-universe evolution (#239)

Code [evolve_floor.py](evolve_floor.py), output [evolve_floor_output.txt](evolve_floor_output.txt). Source: [evolution.md](evolution.md) (#217), recommended task 2.
Raw: negative-mass-raw `I239-negative-mass-sprite1`. Status words as in AGENTS.md; every number here is *numerical evidence*. No sentence here says a result is new.

## 1. Design (written before the runs of record)

### 1.1 What is known before the design, and what was done first

Development runs, before this section was written (logs `probe/` in the raw folder, scripts not committed):

- `evolve.py check` 10 of 10; `check --mutate=vterm_sign` fires E1, E4, E5, E7 (the declared set), exit 1.
- The job c = −1.5, h = 0.01 of #217 rerun with `evolve.py` unchanged: A\*ₕ bounds and all 91 points (A, fate, T) equal the stored ones bit for bit (planted case P0).
- At the stored A\*ₕ (h = 0.01) the diagonal Y(t) has a **negative hump** with minimum −2.00e-5 at t = 15.0 (the departure level is 2e-5), then turns positive and grows at 1.1 to 1.4 per unit t. For A − A\*ₕ = ±(1e-8 … 1e-12) the first |Y| ≥ 2e-5 is at t = 14.9 (fate −1) or 16.6 (fate +1) whatever |A − A\*ₕ| is.
  That is the saturation of T in #217's series. Y is linear in A at t ≤ 14 (Y(A) − Y(A\*ₕ) = (A − A\*ₕ) ŷ(t), ŷ(14) = 975 ± 5 over A − A\*ₕ = −1e-7 … +1e-7).
- The mode content of the field at A\*ₕ (least squares of Y(l) on the response ŷ(l), l ≥ −2) is α ≈ −2.0 to −2.3e-8 at t = 6 … 17: A\*ₕ sits about 2e-8 from the zero of the mode, which is the size of the floor. The rest of the field, Y − αŷ, is a static −1.2e-6 on l < −6, and from t ≈ 12 a growing part near l = 0 … 4 (1.7e-5 at t = 15, 1.4e-4 at t = 17, 2.6e-3 at t = 19; rate 1.1 to 1.2, above W = 0.494). For t ≥ 19 Y at the diagonal is nearly the same (5e-3 at t = 20, 8e-2 at t = 22) for every A − A\*ₕ from −1e-8 to +1e-6.
- Surface gravity at c = −1.5: κ = 0.55168. Rates to compare: W = 0.49417, 2W = 0.98834, κ = 0.55168, κ + W = 1.04585, 2κ = 1.10336, 3W = 1.48251.

So before the hypotheses: the floor in #217's series is the first crossing of the departure level by a path Y(t; A) = (A − A∞) ŷ(t) + ρ(t), where A∞ is the zero of the mode content and ρ(t) is the part that A cannot tune. The bisection of the **fate** puts A\*ₕ where the path grazes −Y0, not at A∞. This is the first thing to confirm (C5). Hypotheses on the origin of ρ:

### 1.2 Hypotheses and predicted responses

| id | hypothesis | ρ (diagonal, A = A∞) predicted to |
|---|---|---|
| H1 | roundoff: data rounding, ODE accuracy of the data, arithmetic of the kernel | not move for data perturbed at relative ε = 1e-15, 1e-13, 1e-11 (a random multiplicative noise, fixed seed, on every ray node of r, f, φ); not move in 80-bit arithmetic (H1b) nor under a reordered but equal arithmetic (H1c: bisection point and T at the floor unchanged). A positive control: ε = 1e-9, 1e-8, 1e-7 must move it, linearly in ε |
| H2 | truncation seeded by the **static defect of the scheme**: D_m = G\*(m) − scheme(G\*(m), G\*(m+1), G\*(m−1)), the one-step error of the second-order scheme on the exact member, the same in every cell of a row of static index m | vanish when the scheme is balanced (D added, λ = 1); scale as (1 − λ)^p for p = 1 (linear seed) or 2 (nonlinear); split over regions of the (t, l) plane additively (corner window, early, late; horizon side, near, far side) and so name where it is made |
| H3 | a second mode that A cannot tune: a linear growing mode of the discrete double-null system with rate 2κ, κ + W, 2W, 3W or another, not in #212's master equation (the #232 question) | have the same rate and shape at every h and be independent of the nonlinearity: ρ(λ) for λ = 0.5, 1.5 scales as the seed (p = 1) and the quadratic part, Q = [Y(A∞ + a) + Y(A∞ − a)]/2 − Y(A∞), stays < 5 % of ρ |
| H4 | a quadratic response to a seed (second order in the field, the gauge part of the mode is 10 to 20 times Y) | p = 2 in the λ scaling, Q ≈ ρ (not small) |
| H5 | the corner of the two rays, the throat or the edge of the domain | region masks (H2) put the share in the corner window, near l = −1.6 (throat at ρ = 0), or at large l; the x-domain (X = 22 against 50) cannot matter by the domain of dependence (C1) |
| H0 | (definition, not a cause) the floor of #217 is the grazing of the departure level by Y_b(t) = (A\*ₕ − A∞) ŷ + ρ; the series T saturates at the two crossing times | reproduce the stored T at all |A − A\*ₕ| = 10^−e, e = 7.5 … 11.5, to 0.1 from ŷ and ρ (C5), and move with the level Y0 as the model says (C6) |

Not tested: a constraint-violating mode (no constraint monitor in `evolve.py`; `dev_76` of #217 reports the constraints at truncation level while Y grows); the potential term's own roundoff beyond what H1 perturbs.

### 1.3 Definitions

- Family and extraction as in `evolve.py` (`extract_mode`, `mode_rays`, Y0 = 2e-5, Y_ext = 2e-4, tmin 6); the run rectangle for the snapshot runs is X = 22 (N = X/h), extraction X0 = X + 25. The diagonal at t ≤ 26 depends only on the data on the rays up to x = t/√2 ≤ 18.4, so X = 22 gives the same Y as X = 50 (C1). The runs of the series (T up to 55) use X = 50.
- A_r = A\*ₕ of #217 at that h (stored in `I217-mac/runs`; h = 0.01 is the rerun).
- **Response** ŷ(l, t) = [Y(A_r + d) − Y(A_r − d)]/(2d), d = 1e-9, same variant and same data. **Mode content** α̂ = Σ ŷ Y / Σ ŷ² over the cells l ∈ [4, 12] of the row at t = 12 (Y at A_r). **A∞** = A_r − α̂, then one refinement with the same ŷ (|α̂₂| ≤ 0.05 |α̂₁| is required, else reported).
- **ρ(t)** = Y_diag(t; A∞). **T_res** = first t with |ρ| ≥ 2e-5. **Rate** r = ln(ρ(t₂)/ρ(t₁))/(t₂ − t₁) over [15, 17] and [17, 19].
- The balanced scheme: after the corrector iterations of the cell, out = scheme(S, E, W) + λ D_m(cell), m = i − j (the static index of S, same as `Static`'s index), D from the exact member nodes on the rays of the data used (the member only, not the family part, not the noise). λ = 0 equals `evolve.row_step` bit for bit (C3).
- Noise: ray data U → U (1 + ε ξ), ξ standard normal, seed 239, independently per node and field, the corner node shared by the two rays; ε is relative.
- 80-bit run (H1b): the numpy anti-diagonal kernel of `evolve.run_grid` in `np.longdouble` (x86 80-bit), constants √2 kept in `np.longdouble`, data nodes from the double data (their rounding stays, so the run tests the arithmetic of the kernel, not the data).
- The floor as in #217: the largest |A − A\*| below the window [1e-7, 1e-5] at which T leaves the window's log law by more than 0.25 (`evolve.py` `floors` convention).

### 1.4 Runs, grids, pass rules (every rule can fail; the mutation that fires it is named)

All at c = −1.5, ρ_c = 1, h = 0.01 unless stated; h = 0.02, 0.005 (and 0.0025 if time) for T5.

| id | what | pass rule | mutation that must fire it |
|---|---|---|---|
| C0 | the planted case: the job of #217 at h = 0.01 with `evolve.py` unchanged; `check`; one mutation | A\*ₕ bounds and 91 points equal; `check` 10 of 10; `vterm_sign` fires its declared set (done, see 1.1) | `vterm_sign` (done) |
| C1 | domain: Y_diag(t ≤ 26) at A_r, X = 22 against X = 50 | bitwise equal | `xedge` (X = 12 changes the late rows: must differ) |
| C2 | balanced scheme, λ = 1, exact member, A = 0, no noise, t ≤ 26 | max abs(Y_diag) ≤ 1e-11 (the standard scheme: ≥ 1e-6, reported) | `defect_sign` (−D) and `lam_off` (λ ignored) |
| C3 | the same code with λ = 0 equals `evolve.evolve_dep` | Y_diag(t ≤ 26) at A_r equal bit for bit | |
| C4 | planted truth for the estimator: the balanced scheme at A = +3e-8, −3e-8 has A∞ = 0 | α̂ = A within 2 % and abs(ρ(15)) ≤ 1e-3 abs(αŷ(15)) | `yhat_scale` (ŷ × 1.1) |
| C5 | H0: the model T(A) = first |ρ(t) + (A − A∞) ŷ_diag(t)| ≥ 2e-5 against the stored 91 points, e = 7.5 … 11.5 (both sides) | max abs ΔT ≤ 0.10; the saturated values 14.96 and 16.60 | `yhat_scale` |
| C6 | H0: the same model at Y0 = 1e-5 and 4e-5, A = A∞ ± 1e-10, against direct runs | abs ΔT ≤ 0.10 | `yhat_scale` |
| T1 | H2: balanced scheme (λ = 1): the series of #217 (bisection of the fate to 1e-14 from the bracket ±1e-4, A\* ∓ 10^−e, e = 5 … 11.5 step 0.25, X = 50, h = 0.01, family from the standard extraction) | **floor moves**: T follows the window's log law to e = 11.5 (floor "none"), A\* at least 10 times smaller than the standard (−7.04e-7) in magnitude | |
| T2 | H2/H3/H4: λ ∈ {0, 0.5, 1, 1.5, 2}: A∞(λ), ρ(0, t), t = 9, 12, 15 | A∞(λ) and ρ(12), ρ(15) ∝ (1 − λ)^p, p from λ = 0.5, 1.5 against λ = 0; p = 1 within 0.15 predicts a linear seed, p = 2 within 0.15 a quadratic one | `lam_off` |
| T3 | H5: λ = 1 in one region only: t < 3, 3 ≤ t < 9, t ≥ 9; l < −3, |l| ≤ 3, l > 3 | the three t-regions add to the total ρ(12), ρ(15) within 15 %, and so do the l-regions; report shares | `lam_off` |
| T4 | H1a: K0 at A∞ with noise ε = 1e-15, 1e-13, 1e-11, 1e-9, 1e-8, 1e-7 | relative change of ρ(15): ≤ 2 % at the first three; the changes at 1e-9, 1e-8, 1e-7 (absolute) scale with log-log slope in [0.75, 1.25]; the extrapolated change at 1.1e-16 is reported | `noise_dead` (ε set to 0 silently: the control at 1e-7 must move ρ by ≥ 3 % and does not) |
| T5 | H1b: 80-bit kernel against the double numpy kernel (h = 0.02 and 0.01, t ≤ 26) at A∞ | ρ(12), ρ(15) within 2 % | `ld_as_double` (the 80-bit routine in double: the static balanced test C2' must then differ from the 80-bit one by less than 2: it must show an improvement of ≥ 100 in max abs(Y_diag) of the balanced static run) |
| T6 | H1c: the standard scheme with reassociated sums (`reorder`): bisection and series of #217 at h = 0.01 | A\* equal to the stored within 1e-12 abs, T at e = 9 … 11.5 equal within 0.05 | `reorder_big` (reassociation with a 1e-8 relative factor: must fire) |
| T7 | H1d: the balanced scheme, A = 0, noise ε: the departure time of Y_diag (first |Y| ≥ 2e-5), ε = 1e-13, 1e-11, 1e-9, 1e-7, X = 50 | T(ε) falls by ln(10)/W = 4.66 per decade, within 15 % (the mode seed's growth) | `noise_dead` |
| T8 | h scaling at the standard scheme: h = 0.02, 0.01, 0.005 (0.0025 if time): A∞, ρ(9), ρ(12), ρ(15), T_res, rates | ρ(9), ρ(12) ∝ h^p, p reported against 2 (static defect order) ; T_res shift per halving reported against the one of #217's series (1.7 to 2.0) | |
| T9 | H3/H4: A∞ ± a, a = 3e-8: Q(t = 15, 17) | Q/ρ ≤ 0.05 (linear) | |

The decision rules: the floor is **attributed to a named term** if T1 holds (the floor leaves when the defect is balanced), T2's p is within 0.15 of 1 or 2 (a mutation that scales the term moves ρ as predicted), and T3 names regions that add up. The floor is **attributed to roundoff** only if T4 or T5 or T6 move it. If T1 fails and T4, T5, T6 do not move it, the hypotheses H1 and H2 are ruled out with the margins reported (ε = 1e-11 is 1e5 times the double roundoff).

### 1.5 Mutations (each run once, exit status 1, the check named above fires)

`xedge`, `defect_sign`, `lam_off`, `yhat_scale`, `noise_dead`, `ld_as_double`, `reorder_big`; run as `python evolve_floor.py check --mutate=NAME`.

### 1.6 Limits declared now

- The family's δ̂ is from the standard extraction in every variant (the balanced scheme cannot extract before t ≈ 50); it carries the standard scheme's non-mode content at about 1 % of the mode, multiplied by A.
- Y is linear in A only up to t ≈ 16; the estimators use t ≤ 15.
- The 80-bit run does not reduce the rounding of the data.
