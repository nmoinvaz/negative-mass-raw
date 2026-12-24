## Design (written before the runs of record)

This section was saved as `DESIGN.md` beside the raw folder before the first run of record. The development runs that preceded it are listed at its end; none is a result of record.

### Question

#258 built datum G (compact δφ and ∂_Nδφ on the slice V + U = 0 through S, support |s| ≤ 0.75, amplitude 1e-3), solved both constraints on the slice, and evolved it to V = 3 in the Kruskal chart of #248. Its c₂ = −6.653514770e-4
is the coefficient of V in the horizon values, Y_h = c₁ + c₂V. #232's solver (the (p, σ) chart) reaches t = 20. The task: put the evolved G on two null rays into the (p, σ) chart, evolve to t = 20 and read the rate of Y(x = 0, t).
Acceptance (issue): the rate equals κ = 2/π to 1e-3; a class R datum (one-sided, away from S) decays through the same path; each check has a `--mutate=` whose effect is computed before it is declared.
"G" below is #258's compact datum. #232's own pulse data ("data G" of `linear.md`) and #322's "class G" are different data and are not used.

### The transfer

**Chart map.** Both charts are conformally flat in a null pair, V = α e^{bp}, U = −Q(σ)/α, with b = √2κ = 0.900316, Q(σ) = sinh(b(σ* − σ))/sinh(bσ*), σ* = 16, α = 1. Then Π = −VU = e^{bp}Q(σ) = e^{2κx}, the product of #232,
and the map sends the Kruskal horizon U = 0 to σ = σ*, the future interior to σ > σ*, and V = e^{κv}. The corner of the (p, σ) rectangle, (p, σ) = (0, 0), is the point (V, U) = (1, −1) = the slice point s = 1 of V + U = 0 (Π = 1, ρ = 1).
α = 1 is the smallest α with the corner in the future of the slice (V + U ≥ 0), and 1/α = 1 is at or beyond the support of both data (G: 0.75; R: 1.0).

**The two rays.**

| ray | (p, σ) | Kruskal | data |
|---|---|---|---|
| A | p = 0, σ ∈ [0, σ*] | V = 1, U ∈ [−1, 0] | the evolved Kruskal solution of #258's right-half march (`full_slice.run_half`, `vmax` = 1) on the line V = 1, interpolated to the σ nodes |
| B | σ = 0, p ∈ [0, 14.2] | U = −1, V ∈ [1, 3.4·10⁵] | exactly zero: the point (V, −1) depends on the slice interval [1, V] (domain of dependence), where G and R vanish with all derivatives. T4 checks it on the Kruskal march to V = 3 |

The Kruskal march of #258 covers V ≤ 3, which is why ray B cannot carry non-zero data to V = 3.4·10⁵ (t = 20): compact data is chosen so that it need not. The only non-zero data of the evolution is ray A, the (p, σ) analogue of #232's class L (left ray).
The sliver of ray A beyond the horizon node (σ ∈ (σ*, σ_max], U ≤ 1.5·10⁻⁷) is extrapolated by the last six Kruskal nodes. It reaches only nodes with σ > σ*, since the cell scheme of `linear.py` takes node (i + 1) from nodes of σ-index ≤ i + 1;
the readouts (x ≥ −0.5 exterior, the horizon node) do not use it.

**The fields.** (δr, δF, δφ) of the Kruskal solver are (δr, δf, δφ) of the linear solver, node by node: the coordinate map p(V), σ(U) is a function of the background only, so the perturbation of f = F − ln V_p − ln U_σ is δF, and δr, δφ are scalars.
Not a gauge change: the Kruskal gauge (δF = δF_N = 0 on the slice, evolved δF ≠ 0 off it) is kept. T1 checks the background jets (ρ, e^{−f}, f_p, f_σ of `linear.bg` against the Kruskal jets under the map) at 12 points; T2 checks the map of the perturbation on an exact pure gauge solution
(Kruskal values at the Kruskal nodes, interpolated, against both the exact Kruskal gauge solution and `linear.gauge_solution` with ξ^p = ξ^V/V_p, η^σ = η^U/U_σ).

**Interpolation.** The σ nodes spacing in U is dU/dσ = 0.9 at σ = 0 and 10⁻⁶ near σ*, so the Kruskal line (spacing h in U) is over-sampled near the horizon and sampled at about the same rate far from it. Degree-5 Lagrange (six nodes), error ∝ h⁶, against the O(h²) of both marches.
The Kruskal step is the (p, σ) step: h_K = h_p = h_σ = h.

**Constraints on the rays (check T3).** On ray A (σ direction) and on ray B (p direction), `C = δr'' + f' δr' + r' δf' + (ε/2) φ'² δr + ε r φ' δφ'`, ε = −1, ' = ∂_σ or ∂_p, with the background jets of `linear.bg`; this is #261's C_VV, C_UU
rewritten in the null coordinate of the ray (r_pp + f_p r_p = V'²(r_VV + F_V r_V): the f-terms carry the coordinate change). 4th-order differences at the σ nodes nearest U = −0.9, −0.7, −0.5, −0.3, −0.2, −0.1, −0.05. The residual, relative to the largest of the five terms, must fall by 4 per halving of h.

**Observer and time.** x = 0 is Π = 1 (ρ = 1, R = √2), the nodes of `linear.Setup.observers`: m = p − √2x, σ = σ_of_m(m), Y by cubic Lagrange in σ through four nodes; t = (p + m)/√2 = √2p − x, so t = √2p at x = 0, and V = e^{κ(t + x)}.
P = 14.2, t_end = 20.08. Horizon values Y_h(p) = Y at the node σ = σ* (g = ρR/√2 = 0 there). **c₂ in the (p, σ) chart** is the coefficient of V = e^{bp} in the least-squares fit Y_h = c₁ + c₂V over p ∈ [0, 4] (V ≤ 36.6), the same functional as #258's E4 (the coefficient of V; #258's fit used V ≤ 3).

### The rate reader (fixed here, before the runs of record)

Primary model, on t ∈ [8, 20] (V from 1.6·10² to 3.4·10⁵): Y = a e^{λt} + b + d e^{−λt}, the three amplitudes by weighted linear least squares (weights 1/|Y|, relative errors), λ by a grid (0.2 … 1.2, step 0.05) and a bounded refinement of the residual (`rate_model`).
It carries the constant and the decaying term of #322 (Y_rem/R = aV + b + d/V). The error of the rate is the largest of: the spread of λ over the six windows [6, 20], [8, 20], [10, 20], [12, 20], [14, 20], [16, 20]; the difference to the two-amplitude model (a e^{λt} + b);
the change between the two finest h. Also reported: the log slope over [16, 20] (#232's reader, `linear.window_rate`) and local log slopes of width 2 at t = 9, 11, …, 19. **An error bar here is a spread over h, windows and models, not an enclosure.**
The acceptance is |λ − κ| ≤ 1e-3 (absolute, κ = 0.6366198), with error bar ≤ 1e-4.

The amplitude at fixed ρ is read with λ = κ fixed (a V + b + d/V, V = e^{κ(t + x)}, unweighted, t ∈ [8, 20]) at four observers x = −0.5, 0, 0.5, 1 (ρ = 0.7055, 1, 1.338, 1.708), and compared with #322's closed form 1 + Q(ρ) = Y_∞/Y_ref (`remainder.Q_pred`): a/(c₂R) = 1 + Q.
This is #322's result in the Kruskal chart; here it is a cross-check of the (p, σ) path with bar 2e-3 (#322's D1).

### Cases and controls (planted before real data)

| id | what | pass rule (written before the runs of record) | mutation that must fire it |
|---|---|---|---|
| T0a | #258's c₂ of G from `full_slice.py` unchanged, against `full_slice_output.txt` | the string `-6.653514770e-04` is in the file; relative difference ≤ 1e-9 | `quote` |
| T0b | one stored #232 run, `linear.py check --only=R3` unchanged (data G of #232, h = 0.01, 0.005, rate of Y(x = 0) over [16, 20]), against `linear_output.txt` | the verdict line is equal | none (a reproduction; `repro`) |
| T1 | the background in both charts, 12 points (horizon, interior) | ρ, e^{−f}, f_p, f_σ relative ≤ 1e-9 | `map_b` |
| T2 | planted pure gauge through the transfer, h = 0.005, 0.0025 | against the Kruskal exact values and against `linear.gauge_solution` (U ≤ −0.05) ≤ 1e-8 (relative to the field maximum, three fields) | `map_b`, `interp_lin`, `df_map`, `k_off` |
| T3 | constraint residual of the transferred G on ray A | every ratio per halving ≥ 3.5 and the last in [3.5, 4.5]; ≤ 1e-4 at h = 0.0025 (0.00125 when it is the third h) | `df_map`, `k_off`, `interp_lin` |
| T4 | ray B carries zero: Kruskal march of G and R to V = 3, line U = −1/α, h = 0.005, 0.0025 | max over the three fields ≤ 1e-13 | `corner_in` (α = 1.5: the line U = −2/3 is inside the support) |
| T5 | c₂ in the (p, σ) chart against #258's | raw at the finest h ≤ 1e-5 relative, Richardson of the two finest h ≤ 1e-6, raw errors fall by 4 per halving (same ratio rule) | `quote`, `no_rich`, `map_b`, `df_map`, `k_off`, `corner_in` |
| P1 | planted exact growing mode of #262 (Y = c₂VR, β = 2e-3, c₂ = 1e-3) through the same transfer (Kruskal march of its ray data from V = 0.05 to V = 1, transfer to ray A; ray B the exact data on U = −1), evolution and reader | max \|Y/Y_exact − 1\| over t ∈ [8, 20] ≤ 2e-5 at h = 0.0025 and falls by 4 per halving; c₂ of the horizon values the same (error vs 1e-3); reader rate − κ ≤ 1e-5 at the two finest h | `t_unit`, `map_b`, `df_map`, `k_off`, `corner_in` |
| P2 | planted pure gauge (Y = 0, amplitude 1e-3, ξ^V = V ψ(ln V/b), η^U a cubic in U) through the same path | numerical Y(x = 0) is truncation error: its coefficient a of e^{κt} (λ = κ fit) ≤ 1e-4 of G's at the finest h; a and max \|Y\| on [8, 20] fall by 4 per halving | `gauge_B` (ray B left zero), `map_b`, `df_map`, `k_off` |
| P3 | the decay rule of R2b on planted series (no solver): decaying + seed, constant − 1.5e-3 + decaying, constant 2e-6 against 1e-3 | first met, the other two not met | `b_off` |
| A1 | **acceptance 1**: G, rate of Y(x = 0) | \|λ − κ\| ≤ 1e-3 at the finest h and error bar ≤ 1e-4 | `t_unit` |
| A2 | G, a/(c₂R) at four ρ against 1 + Q(ρ) | ≤ 2e-3 at each | `map_b`, `corner_in` |
| R1 | class R: c₂ on the slice, and in the (p, σ) chart | slice \|c₂\| ≤ 1e-15; (p, σ) \|c₂ᴿ\| ≤ 1e-5 of G's at the finest h; falls by 4 per halving (the ratio rule) | `R_O1` (two-sided data away from S: c₂ = −3.18e-4) |
| R2a | class R: no growth. a (λ = κ, unweighted) of Y(x = 0) | ≤ 1e-4 of G's at the finest h; falls by at least 3.5 per halving (no upper bound; see the development record) | `R_O1` |
| R2b | **acceptance 2 as worded**: class R decays. No growth (the R2a bound at the finest h) and the constant b of Y(x = 0) = a e^{κt} + b + d e^{−κt} on [8, 20] of the Richardson series of the two finest h | \|b\| ≤ 1e-3 of max \|Y\| over t ∈ [8, 12]. If not met the script prints NOT MET, exits 3 (not 1), and the report says "not met as worded" with b and its profile against #322's f₀ | not a control: P3 shows the decay rule can pass and fail; `b_off` flips its verdict |

Second-order falls need not be exactly 4 at coarse h (T3, R1, R2a were pre-asymptotic in the development runs); the ratio rule above is the one that the issue's wording ("falls by 4 per halving") needs, with the last ratio in [3.5, 4.5] where the issue says 4.
**A control that fires on real data stops the work until its cause is known; no threshold is loosened.**

**Also run and reported, not gated:** O1, #258's two-sided datum supported away from S (|s| ∈ [0.6, 1.0] on both sides, c₂ = −3.18e-4 on the slice): c₂ and rate through the same path, h = 0.01 … 0.00125 (it is the data of `R_O1`).

### Grids, runs and the number of record

| item | value |
|---|---|
| member | c = −1, κ = 2/π, ρ_c = 1, σ* = 16, P = 14.2, observers x = −0.5, 0, 0.5, 1 |
| h (= h_K = h_p = h_σ) | 0.01 (reported), 0.005, 0.0025, **0.00125**; the numbers of record (rate, c₂, amplitudes) are read at the two finest, 0.0025 and 0.00125, with the change between them stated and Richardson (4f(h/2) − f(h))/3 where a Richardson value is quoted |
| cost | one march: 2.5 s (h = 0.01), 10 s (0.005), 40 s (0.0025), 146 s (0.00125) on this machine, 140 MB; the Kruskal march of the transfer 1 to 2 s |
| pilot of the hardest case | G to t = 20 at h = 0.00125 under `timeout 1200`, stop condition: more than 1200 s, or a horizon-fit residual that does not fall; it ran 145.8 s of march and 1.8 s of data transfer (development record). No run of record passes 20 minutes |
| processes | at most 4, `nice -n 10`, `OMP_NUM_THREADS=1` |
| mutations | each run at h = 0.005, 0.0025, 0.00125 (`--hs=`); cases the mutation does not touch are taken from the cache of record |
| reproductions | T0a, T0b (`repro`), unchanged scripts, before `check` |
| exit codes of `check` | 0 all controls and gated checks pass and class R decays; 1 a control or gated check fails; 3 all controls pass and the class R decay is not met as worded |

### Mutations (effects computed in development runs before they were declared)

Each mutation is a flag of `late_growth.py`; the fired set is the set of checks that print `[FAIL]` at h = 0.005, 0.0025, 0.00125. Declared from the development run of the same code; the target check of each is in its set.

| name | change | declared fired set | effect in the development run |
|---|---|---|---|
| `map_b` | V = α e^{1.01 b p}: the map and the c₂ read use a b 1 % off | T1 T2 T5 A2 P1 P2 | T1 worst relative difference 0.12 (bar 1e-9); T5 Richardson 0.035; P1 Y error 4.7e-2 at every h; A2 3.3e-3 |
| `df_map` | δf := 0 on ray A | T2 T3 T5 P1 P2 R1 R2a | T2 1.0; T3 0.30 with ratio 1.00; T5 0.13; P2 \|a\| 4.3e-5 (17 % of G's) |
| `interp_lin` | degree-1 interpolation to the σ nodes | T2 T3 R1 R2a | T2 2.8e-5; T3 residual 1.4 to 2.0; R1, R2a ratios 2.0 |
| `k_off` | ray A shifted by one σ node | T2 T3 T5 P1 P2 R1 R2a | T2 1.0; T3 5.3e-3 (ratio 2.0); T5 3.4e-4; P1 c₂ error 1.06; R1 relative to G 1.2e-3 |
| `corner_in` | α = 1.5: ray B at U = −2/3, inside the support, still taken as zero | T4 T5 A2 P1 R1 R2a | T4 6e-5 (G) and 3e-3 (R) against 1e-13; T5 0.053; A2 4.6e-2 |
| `t_unit` | the reader's t scaled by √2 | A1 P1 | A1 rate 0.4502 against κ = 0.6366; P1 rate − κ = 0.1865 |
| `gauge_B` | planted gauge: ray B left zero (not the gauge's values) | P2 | \|a\| 5.3e-5 (21 % of G's) at every h |
| `R_O1` | the "class R" run is #258's two-sided datum O1 (support ±0.8, away from S) | R1 R2a | c₂ = −3.18e-4 at every h (0.48 of G's); a = 1.2e-4 |
| `no_rich` | Richardson replaced by the finer h | T5 | relative error 1.5e-6 against the bar 1e-6 |
| `b_off` | the decay rule ignores b | P3 | the constant series are "met" (ratio 0) |
| `quote` | the quoted c₂ of #258 changed by 0.1 % | T0a T5 | relative difference 1.0e-3 |

`R2b` is a result, not a control: its verdict is not in any fired set. Not covered by a mutation: T0b (a comparison of two lines of text; it fails if the line differs).

### Development record (before this design; none of these is a result of record)

Raw `dev/`. The pilots ran the code of this script at h = 0.01 … 0.00125 for G, R, O1, the planted mode and the planted gauge and the checks of this section on that cache; the bars above were written after seeing them and leave a margin of 2.5 or more over them
(G: rate − κ = 6.0e-6, 1.1e-6 (h = 0.01, 0.005), 5e-7 at 0.0025 and 0.00125; c₂ relative error 9.6e-5, 2.4e-5, 6.1e-6, 1.5e-6; T3 residual 9.0e-4, 1.4e-4, 1.6e-5, 4.1e-6; class R: Y(x = 0) at t = 8 … 20 constant near −1.5e-3 with a seed growth that falls with h). Changes made to the design or script after the first pilots, none after a mutation or a run of record:

- **T0a** quoted the number with a one-digit exponent; the file prints `-6.653514770e-04`. Fixed.
- **P3** first planted a decaying series at rate 0.5, which is not in the reader's basis (e^{−κt}); b leaked 4e-2 into the rule. The planted decay is now e^{−κt} and the rule is unchanged.
- **R2a** first required the last ratio of |a| per halving in [3.5, 4.5]; the pilot gave 4.73, 5.10, 4.87 (while c₂ᴿ of R1, which the issue's wording is about, gave 4.66, 4.83, 4.00). a is the e^{κt} coefficient of a window fit of data that contain a constant of 1.5e-3: 73 % of it is the c₂ seed times R(1 + Q), the rest model leakage, which falls faster than h². R2a is a bound from above: ratios ≥ 3.5 each, with no upper bound, and ≤ 1e-4 of G's at the finest h. R1 keeps the two-sided rule.
- **R2b** first read only the constant b; with `R_O1` the growth of O1 made b small against max |Y| and the rule "met". It now also requires the R2a bound.
- The ratio rule of T3, T5, R1, P1, P2 needs h = 0.00125 as the last pair: pre-asymptotic ratios 6.6, 8.3 (T3), 4.7, 4.8 (R1) occur at h ≥ 0.0025 (each ratio ≥ 3.5; the last in [3.5, 4.5]).
