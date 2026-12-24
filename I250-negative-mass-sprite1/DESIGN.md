## Design (written before the runs of record)

This section was saved as `DESIGN.md` beside the raw folder before the first run of record. The development runs that preceded it are listed at its end.

### Question and the two families

#217's control at c = −1 found a lifetime law with slope 1/κ = π/2 = 1.5708 because its family `member + A × δ̂` (δ̂ taken from the code's own truncation-seeded
departure) lies in the horizon sector, c₂ ≠ 0 (#232). #232's task 3 asks for the same law along a family with c₂ = 0 and one with c₂ tuned. c₂ is now a datum (#248):
`c₂ = ∂_V δr` at the horizon crossing, a functional of slice data. Both families use the data of #232 on the two rays through the corner ρ_c = 1 of #217's kernel
(`ev.member_rays`: δφ = A (g(s) − g(0)), g a Gaussian of centre 3 and width 0.5 in the ray parameter s, δf = 0, r from the nonlinear constraint along the ray).
The linear solver of #232 (`linear.py`, the same corner and the same pulse) has the linearization of these data.

| family | data | c₂ of the member with amplitude A |
|---|---|---|
| **R** (class R) | pulse on the **+ ray** (right, ingoing; the ray x⁻ = 0), the − ray unperturbed | c₂ᴿ A with c₂ᴿ = 0 up to the truncation seed (linear solver, slices at p = 1, 2, 4) |
| **T** (tuned) | pulse on the **− ray** (left; the ray x⁺ = 0 that crosses the horizon at V = 1), the + ray unperturbed (#232's class L) | c₂ᴸ A with c₂ᴸ = −0.1474 (development value, h = 0.01 and 0.005; the value of record is table C2), so c₂ = 0 at A = 0 and at the one amplitude A\*ₕ where the data's c₂ cancels the truncation seed's |
| reference | #217's mode family at c = −1 (stored, `I217-mac/runs/c-1_h*`) | c₂ ≠ 0, unmeasured there |

**How c₂ is tuned.** In family T, c₂(A) = c₂ᴸ A is linear in A (the linear solver is linear in the amplitude). The kernel's truncation error adds a seed of c₂ at order h² that A cannot
remove except at A\*ₕ = −seed/c₂ᴸ = O(h²), the tuned member, where the lifetime diverges. Near it the law is T = c + s ln(1/|A − A\*ₕ|) and, since c₂(A) − c₂(A\*ₕ) = c₂ᴸ (A − A\*ₕ),
the same s is the slope against ln(1/|c₂ − c₂\*|). c₂ of each member is c₂ᴸ A (linear solver, Richardson of h = 0.005 and 0.0025, exact for the linearized data) and is stated in the
tables; the nonlinear kernel's own growth coefficient is read separately, from Y.

### Readouts

Both read Y = δr − (ρR/√2) δφ on the diagonal cell (the static observer at ρ_c), t = (x⁺ + x⁻)/√2 of the cell centre, as #217 and #240 (`ev.evolve_dep`).

- **Family T (as #240's decayed pulse):** the departure is the first row with t ≥ t_min = 7 and |Y| ≥ Y₀ = 2·10⁻⁵; fate = sign of Y there; T = t. A point is used only if T ≥ t_min + 1 = 8.
  The pulse's own response is decayed when |Y(t; A\*ₕ)| ≤ 0.05 Y₀ for every t in [7, 9] (checked on every h, each can fail).
- **Family R:** the pulse's own response is not decayed at Y₀ (development: it stays at about 0.15 A on t = 8 to 10, so for A = 10⁻³ it is 1.5·10⁻⁴ = 7.5 Y₀), so the level is raised:
  departure = first row with t ≥ t_R = 8 and |Y| ≥ Y_L = 2·10⁻³, fate = sign of Y, T_L = t, or **no departure to t = 30**. Each run goes to t = 30 or to the excision of the diagonal cell.
  The seed is read without a level: ρ(A; h) = Y(12; A, h)/Y(12; A, h/2) on the diagonal, the same t = 12 at every h.

### The rule for a divergent lifetime (fixed here)

Scan A on the ordered grid **A ∈ {0, ±1e-5, ±3e-5, ±1e-4, ±3e-4, ±1e-3}** (11 points; 10⁻³ is #232's amplitude). At one h the family has a **divergent lifetime** if (i) some grid point has no
departure to t = 30, or (ii) two neighbours of the ordered grid have opposite fates (a threshold lies between them, where T grows without bound). Otherwise **none**.
The rule sees only sign changes between grid points; a double root inside one interval is not seen. Not gated, reported only: A = +2e-3, +3e-3, +1e-2, −3e-3 at h = 0.005, and the same rule on them.

### Planted cases and controls (each can fail), pass criteria fixed here

| id | what | pass criterion | mutation that must fire it |
|---|---|---|---|
| K1 | `evolve.py job --c=-1` at h = 0.02 and 0.01, unchanged, against #217's stored summaries (not bit for bit: #240 found E0 is not portable) | A\*ₕ within 1e-6 relative of `I217-mac/runs/c-1_h*/summary.json` | `vterm_sign` (evolve's own) |
| K2 | `horizon_sector.run_class(−1, "L", h)`, h = 0.0025, 0.00125 Richardson, `c2_from_slice` at V = 0, 0.5, 1 against the stored table (`horizon_sector_output.txt`, class L c₂ = −9.610862e-04) | each within 1e-6 relative | `fn_aT`, `fn_dirU` (horizon_sector's own) |
| K3 | the same slice functional on the linear solver's solution for family T's data: c₂ᴸ at slices p = 1, 2, 4 after Richardson of h = 0.005, 0.0025 equal to each other and to the horizon fit (the coefficient of e^{bp}) | 1e-6 relative | `fn_dirU`, `fn_b` |
| K4 | planted lifetime series: Y(t) = s[μ|A − A\*| + f_side] e^{κt} + own response A g(t), row quantization √2 h, h = 0.005; 40 seeds; μ ∈ [0.05, 0.4], floor f ∈ [1e-3, 3e-3] of μ|A\*|…, own response ≤ 0.04 Y₀; through `ev.bisect`, `ev.series`, `ev.fit_set` with this note's windows and rules | A\* to 1e-12 relative in 40 of 40; primary slope within 2.5 % of 1/κ in ≥ 36; 1/κ inside the fit spread in ≥ 36 | `pstar_off`, `time_unit` |
| K5 | the same with T scaled by √2 (`time_unit`): the 5 % comparison must reject | 40 of 40 rejected | |
| K6 | planted family R, no root: growth coefficient S(A) = h² (s₀ + s₁ A) + K A² with s₀, K > 0, s₁² < 4 K s₀, and a tail 0.15 A on t = 8 to 10 (the development tail); 40 seeds, h = 0.005, 0.0025, through the classifier | "none" in 40 of 40 | `cls_fate_flip` |
| K7 | planted family with a root: s₀ < 0, K > 0, a root at A = +√(−s₀/K) h inside the grid | "divergent" in 40 of 40, and the bisection of the fate (`ev.bisect`) finds it with T growing by ≥ 3 over the last six halvings | `cls_blind` |

Mutations declared before their run: `vterm_sign` fires K1; `fn_aT` fires K2 (and K3); `fn_dirU` fires K2, K3; `fn_b` fires K3; `pstar_off` fires K4; `time_unit` fires K4, K5 and, in `analyze`, G5;
`cls_fate_flip` fires K6 and G1 (it flips the fate of A < 0); `cls_blind` fires K7. **A control that fires on real data stops the work until its cause is known; no threshold is loosened.**

### Grids, fits, windows (fixed here)

| item | value |
|---|---|
| member | c = −1, ρ_c = 1, κ = 2/π, 1/κ = 1.57080, X = 24, N = X/h |
| h | 0.02 (reported, T only), 0.01 (reported), **0.005, 0.0025 (gated)**; family R: 0.01 (reported), 0.005, 0.0025 |
| bisection (T) | bracket ±1e-4, hi − lo ≤ 1e-14, fate = sign of Y at the departure, as `ev.bisect` |
| series (T) | A = A\*ₕ ∓ |A\*ₕ| 10^{−q}, q = 0.75 to 2.75 step 0.125 (17 points per side); the window is relative to |A\*ₕ| because the floor and the pulse's response both scale as h² |
| windows (T), in |A − A\*ₕ|/|A\*ₕ| | primary [5e-3, 1e-1]; [1e-2, 1e-1]; [5e-3, 5e-2]; [1e-2, 5e-2]; [5e-3, 2.5e-2]; joint and each side: 15 fits, the fit spread is the envelope of s ± 2 SE |
| error bars | OLS SE, fit spread, difference of the two finest h: three different things, as #217 |
| c₂ (linear solver) | `linear.mksetup(−1, h, 6, spec)`, spec R or L = (1e-3, 3.0, 0.5), h = 0.01, 0.005, 0.0025; slice functional (`horizon_sector.slice_V_derivative`, the body of `c2_from_slice` with a = δr) at p = 1, 2, 4 divided by b e^{bp} |

### Pass rules

| # | criterion (the issue's) | rule | where |
|---|---|---|---|
| G0 | class R has c₂ = 0 to the seed, falling by 4 per halving, before any lifetime is read | per unit A: max over slices p = 1, 2, 4 of \|c₂ᴿ\| ≤ 1e-4 \|c₂ᴸ\| at every h, and its ratio per halving in [3.5, 4.5] for 0.01 → 0.005 and 0.005 → 0.0025 | `analyze` G0 |
| G1 | no divergent lifetime to t = 30 | the rule above gives "none" at h = 0.005 and 0.0025 on the gated grid | `analyze` |
| G2 | the seed falls by 4 per halving | ρ(A; h) ∈ [3.5, 4.5] at A = 0, +1e-5, −1e-5, for the pairs 0.01 → 0.005 and 0.005 → 0.0025 | `analyze` |
| G4 | A\*ₕ of family T at second order | successive orders log₂(A\*ₕ / A\*ₕ/₂) within [1.75, 2.25] over h = 0.02, 0.01, 0.005, 0.0025; Richardson value reported | `analyze` |
| G5 | the slope is 1/κ within a stated fit error at two h | at h = 0.005 and 0.0025: primary joint slope within 2 OLS SE of 1/κ **and** 1/κ inside the fit spread **and** |relative deviation| ≤ 5 %; the two slopes differ by ≤ 2 √(SE₁² + SE₂²) | `analyze` |
| G6 | the own response is decayed when read, nothing clipped | |Y(t; A\*ₕ)|/Y₀ ≤ 0.05 on [7, 9]; no primary-window point with T < 8; every h | `analyze` |

Reported without a gate: the amplitude at which the family R growth coefficient leaves the seed (S(A, h)/S(0, h) = 2), the c₂ of each member, the h = 0.02 and 0.01 slopes, the reference
slopes of #217's mode family at c = −1 (1.57170 ± 0.00218, 1.57042 ± 0.00045 at h = 0.005, 0.0025, `evolve_output.txt`).
A pass of G1 to G2 shows that no threshold exists on this grid at these h; it does not show that no data of c₂ = 0 has one. A pass of G5 for one pulse family is *numerical evidence* for the slope in a
nonlinear code, as #217 and #240, and does not show that generic data approach the member.

### Development record (before this design)

Raw `I250-negative-mass-sprite1/dev`. Reproduction first: `evolve.py job --c=-1 --h=0.02` gives A\*ₕ = −3.398727631e-06 (stored −3.398727620e-06), 27 s on this machine; h = 0.01 started. Pilots at c = −1, diagonal Y(t) of
`member + A × pulse` on the + ray, to t = 30 (`pilot_R.py`): at A = 0 Y(12) = 1.68e-3, 4.23e-4 for h = 0.01, 0.005 (and 6.72e-3 at 0.02): the seed falls by about 4 per halving.
At A = ±10⁻³ Y(14) = 3.59e-2, 3.17e-2 (A = +) and 9.24e-2, 9.33e-2 (A = −) at h = 0.01, 0.005: **it does not fall with h**, and the A = −10⁻³ and −10⁻² runs collapse (diagonal excised) at t ≈ 15 and 12.
So the class R family has a growth coefficient that is not the truncation seed at A = 10⁻³; development reading: a term even in A (A² K, K of order 6e4 in Y(14) per A²) plus an odd part, both
h-independent. I expect, before the runs, that S(A, h) falls by 4 per halving for |A| ≲ 2e-4 and does not for |A| ≳ 1e-3, and that the sign of the growth at the grid points is +; these are expectations, not criteria.
The linear solver (`pilot_c2.py`, same data): class R slices c₂ = −8.8e-14, −1.7e-9, −1.4e-10 (p = 1, 2, 4; amplitude 1e-3, h = 0.01) and 4.0 times smaller at h = 0.005; class L c₂ = −1.4741e-4 (amplitude 1e-3) at all slices.
Family T pilots (`pilot_L.py`, Y₀ = 2e-5, t_min = 6): A\*ₕ = 5.855e-05, 1.4626e-05, 3.655e-06 at h = 0.02, 0.01, 0.005 (ratios 4.0, 4.0); the slope over the window ΔA ∈ [1e-7, 1e-5] is 1.54 ± 0.08 at h = 0.01; the series
leaves the log law at |A − A\*ₕ| ≈ 2e-3 |A\*ₕ| (the floor); the own response at A\*ₕ (h = 0.01) is −0.056, −0.035, −0.024, −0.029 Y₀ at t = 6, 7, 8, 9, which sets t_min = 7. The windows, the grid and the bars above were set from these.
