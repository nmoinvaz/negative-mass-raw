# Derive H1: what fixes the expanding throat's late amplitude A (#280)

Driver: [h1_amplitude.py](h1_amplitude.py), output of record: [h1_amplitude_output.txt](h1_amplitude_output.txt). Raw output: negative-mass-raw
`I280-negative-mass-sprite2` (README, `dev/`, `logs/`). The evolutions are #230's stored runs (negative-mass-raw `I230-dh610`, `I213-dh610`), read
with `throat_scaling.py`, `expansion.py` and `dn.py` imported unchanged. Status words as in AGENTS.md. No sentence here says a result is new.

## 0. Design (written before any run of record; copy at `~/out280/DESIGN.md`)

### 0.1 What is to be shown

#230's closed form (checked symbolically there): in the late state of the mirror-symmetric expanding throat, in null coordinates u = P(x⁺),
v = P(x⁻) with rⁿ = u + v, φ = A arcsin((u − v)/(u + v)), giving k = 2/(nA² − n − 1) and c = n²A²/2. **H1** says A = (2/π) φ_end, where φ_end is
the end value of the data's field along the initial null ray (the static Ellis wormhole's φ_∞ = (π/2)√(n/(n−1)) for #230's family, and
φ_∞ + b with a step b added, the jump test). To be shown: (i) what makes the late-state edge value equal φ_end, (ii) why the amplitude is
(2/π) times the edge value, (iii) φ_∞ in closed form, (iv) the chain checked on #230's stored columns and runs. H1 is not reworded if a step fails.

### 0.2 Route and the status each step is aimed at (the result section assigns the final word, and says which step it hangs on)

| step | claim | aimed status | how |
|---|---|---|---|
| L1 | (E3) is the conservation law ∂₊(rⁿφ₋) + ∂₋(rⁿφ₊) = 0; with rⁿ = u + v it is φ_uv + (φ_u + φ_v)/(2(u + v)) = 0 (the wedge wave equation φ_XX = φ_TT + φ_T/T, T = (u+v)/2, X = (u−v)/2) | proved + checked symbolically | by hand; sympy S1, S2 |
| L2 | the solution of degree 0, odd in X, regular in the wedge T > \|X\|, is A arcsin(X/T); the flux potential F with dF = rⁿ(φ₊dx⁺ − φ₋dx⁻) is 2A√(uv) | checked symbolically | sympy S2 |
| L3 | the circle average ⟨F(X + T cos α)⟩ solves the wedge equation for every smooth F; for F = φ_e sign(s) it is (2φ_e/π) arcsin(X/T) in the wedge and ±φ_e outside it. So a field that is ±φ_e outside the wedge makes the wedge profile (2φ_e/π) arcsin, with no free constant: the 2/π | proved (measure of an arc) + checked symbolically | sympy and mpmath, S3 |
| L4 | φ_∞ of the static wormhole: Q² = n(n−1) from the constraint and φ_∞ = Q ∫ dl/rⁿ = (π/2)√(n/(n−1)); then A, k, c as exact rationals for D = 4 to 10 and with b | proved (substitution w = r^{-(n−1)}) + checked symbolically | sympy S4 |
| L5 | exterior estimate: on a strip x⁻ ≤ M, with (AF) r ≥ c x⁺ and \|r₊\|, \|r₋\| ≤ C, the system ∂₊(rⁿᐟ²φ₋) = −(n/2)(r₋/r) rⁿᐟ²φ₊, ∂₋(rⁿᐟ²φ₊) = −(n/2)(r₊/r) rⁿᐟ²φ₋ and Gronwall give \|rⁿᐟ²φ₋\| ≤ C_M, hence \|φ(x⁺,x⁻) − φ_end\| ≤ C_M' rⁿᐟ² (decay as u^{-1/2}) for every x⁻ ≤ M | proved given (AF); (AF) itself conditional | by hand; E2 reads the rate on the columns |
| L6 | matching: ψ = φ − (2φ_end/π) arcsin ξ obeys Lψ = σ with σ the sphere-term and coefficient defect, \|σ\| ≤ C(\|φ_u\| + \|φ_v\|) S^{-1-θ}; Riemann's method with the kernel R = P_{-1/2}(z), 0 < R ≤ 1, R → 0, and edge data δ → 0 of finite variation (from L5) gives ψ → 0 at fixed ξ | conditional on (SP) θ > 0, (GR) the gradient bound, and the textbook kernel facts, unless PL1 and S5 say otherwise | by hand; PL1 (planted), SS1, S5 |
| L7 | H1: A = (2/π) φ_end from L3 (edge value) with L5 (edge value = φ_end) and L6 (the edge value is the wedge's) | follows from L3, L5, L6: *conditional* on (AF), (SP), (GR) | |

Hypotheses named in L5 and L6: **(AF)** the strip x⁻ ≤ M stays asymptotically flat as x⁺ → ∞ (r ≥ c x⁺, bounded r₊, r₋);
**(SP)** with w = rⁿ = u + v + Δ (u, v from the run's diagonal, so Δ = 0 there), |Δ| ≤ C S^{1−θ} and |Δ_u|, |Δ_v| ≤ C S^{−θ} for some θ > 0, in u, v ≥ M;
**(GR)** |φ_u| ≤ C √v/(√u S), |φ_v| ≤ C √u/(√v S) in u, v ≥ M (the closed form has C = A).
The sphere-term estimate of #230 step 5 (e^{−f}/(2r₊r₋) → 0 when nA² > n + 1) is the evidence for (SP), not a proof of it for the nonlinear solution.
If these cannot be removed, the result is *conditional* on them and the report names them. A derivation that does not close is reported with what was shown.

### 0.3 Planted cases (written before the code is run)

- **PL0** the solver of the wedge equation (finite differences on the Goursat problem, mine, no code from dn.py): edge data from the exact arcsin
  solution with A = 1.3·2/π, corner M = 10, h = 0.5, T up to 4000. Pass: max over ξ ∈ [−0.9, 0.9] of |φ − A arcsin ξ| ≤ 5e-3 at T = 250, 1000, 4000.
- **PL1** the attractor: edge data g(u) = (2φ_e/π) arcsin((u−M)/(u+M)) + δ(u), δ(u) = B(u−M)/(u−M+L)^{3/2} (B = 3, L = 25: δ ∝ u^{-1/2}, the rate L5 gives),
  mirror edge −g, φ_e = 1.3 (A_known = 2φ_e/π). Second variant: δ(u) = 0.2 sin(0.2(u−M)) e^{−(u−M)/200} (a layer-sized, non-monotone edge defect). Pass:
  sup over ξ ∈ [−0.8, 0.8] of |φ − A_known arcsin ξ| decreases over T = 250, 1000, 4000, is ≤ 0.35 of its T = 250 value at T = 4000, and is ≤ 0.05 at T = 4000.
  The control: edge data tending to 1.05 φ_e (the edge limit shifted by 5 %) must fail the same test.
- **PL2** the end-value reader (fit of φ(s) = φ_end − c₁ s^{−(n−1)} − c₂ s^{−3(n−1)} on the last half of the ray nodes): planted rays from `dn.ellis_dense` (n = 2, 3, 4)
  with a step b (0, 0.2, −0.03), read at X = 60 and 200. Pass: |φ_end,read − (φ_∞ + b)| ≤ 1e-6 (relative to nothing: absolute).
- **PL3** the A-fit reader on planted columns: the exact closed form with A_known on a synthetic diagonal (as #230's PS), n = 3. Pass: A_fit within 1e-6 (relative) of A_known; with A scaled by 1.02 the
  test against A_known must fail (relative difference > 3e-3).

### 0.4 Checks, bars and what they read (each can fail; the bars of #230 are copied, not changed)

`derive` (sympy/mpmath, exit 1 if one fails): **S1** (E3) ⇔ conservation law ⇔ the wedge equation with rⁿ = u + v, n = 2 to 6; **S2** A arcsin ξ solves it for A free, F = 2A√(uv);
**S3** ⟨sign(X + T cos α)⟩ = (2/π) arcsin ξ to 1e-15 on 41 values of ξ and the circle average of s^m solves the wedge equation, m = 0 to 8; **S4** Q² = n(n−1), φ_∞ = (π/2)√(n/(n−1))
(symbolic integral for n = 2 to 10), k = 2(n−1) and c = n³/(2(n−1)) exact for D = 4 to 10, and k(b), c(b) of the jump test as functions of A = (2/π)(φ_∞ + b); **S5** the kernel P_{-1/2}(z), z = [2uv + 2ūv̄ + (u−v)(ū−v̄)]/((u+v)(ū+v̄)), solves the adjoint equation in (u, v) to 1e-12 (mpmath), is 1 at P = Q,
and is in (0, 1] and decreasing along u = v on 200 points (report only: textbook ingredient).

`plant`: PL0, PL1, PL2, PL3 above (exit 1 if one fails).

`analyze --i213=DIR --i230=DIR` (the stored runs, as `throat_scaling.py analyze`; exit 1 if a gated check fails). A_form(n, b) = (2/π)(φ_∞(n) + b) is the derivation's output;
A_read is (2/π) times PL2's reader applied to the run's own initial ray (rebuilt with `dn.ellis_rays`, the same call as the run).

| id | what | bar |
|---|---|---|
| R0 | the table lines of `throat_scaling.py` from my reading of the 25 runs equal those in `throat_scaling_output.txt` | string equality |
| E1 | A_read against A_form on every run | 1e-5 (relative) |
| E2 | edge approach (L5): at x⁻ = 5 and 10 on the columns x⁺ = X/4, X/2, X, \|φ_end − φ\| at X over its value at X/4 | ≤ 0.8 (theory 0.5), every run with X ≥ 60 |
| SP1 | rⁿ = P⁺ + P⁻ on the columns, x⁻ ≥ 20 (#230's SP1) | 1e-3 (relative) |
| SP2D | φ = A_form arcsin((P⁺ − P⁻)/(P⁺ + P⁻)) on the same columns (#230's SP2 with A from the derivation) | 1e-2 (absolute, #230's declared bar) |
| SPA | A fitted to the columns (least squares of φ on arcsin ξ, one fit per column) against A_form | 3e-3 (relative) |
| SS1 | (SP): max \|rⁿ/(P⁺ + P⁻) − 1\| at the column X over its value at X/4, runs with X ≥ 60 | ≤ 0.9 |
| JTK | jump test, 11 runs (D = 4, 5, 6): k_inf (#230's estimator, `summarize`) against 2/(nA_form² − n − 1) | 1e-3 (relative, #230's bar) |
| JTC | c at r = 50a (or 0.8 r_end) against n²A_form²/2 | 1e-3 (relative, #230's bar; one member missed it there at 1.06e-3 and is expected to again) |
| JTCX | c extrapolated (#230's `limit_fit`, post hoc there) against n²A_form²/2 | 1e-3 (relative) |
| FC | the Ellis-family runs (D = 4: 4 members and X = 800; D = 5: 2; D = 6: 3 and the h = 0.006 run): c at r = 50a against n²A_form²/2 | 1e-3 (relative, #230's bar) |
| FKT | the same runs: k from the throat-relation series extrapolated (`limit_fit` of `k_from_relation`) against 2/(nA_form² − n − 1) | 1e-3 (relative) |

K5F, K6X and WS of #230 compare estimators, not H1, and are not re-gated; their verdicts appear only inside R0.

### 0.5 Mutations (each computed in a development run before it is declared; the table of what each fires is added as addendum 1 below, before the runs of record)

`--mutate=` on every command: `no_2pi` (A = φ_end, the factor 2/π dropped), `n_minus_1` (φ_∞ = (π/2)√((n−1)/n)), `b_off` (the step b left out of A_form), `no_tail` (the reader omits the fit's tail term),
`epd_coef` (the coefficient 1/(2S) replaced by 1/S in S1 and in the solver), `edge_shift` (PL1's edge limit 1.05 φ_e), `phi_end_shift` (E2's reference φ_end·1.05), `p_half` (P = rⁿ/2.2 in the spatial reader),
`wedge_sign` (S3 claims (1/π) arcsin), `ts_fit_unit` (#230's own `fit_unit`, through `throat_scaling.MUT`, to show R0 fires).
Expected targets, from reading the code (to be replaced by the computed ones): `no_2pi` S3, S4, PL1, PL3, SP2D, SPA, JTK, JTC, JTCX, FC, FKT; `n_minus_1` S4, E1, SP2D, SPA, JT*, FC, FKT; `b_off` E1, SP2D, SPA, JT*;
`no_tail` PL2, E1; `epd_coef` S1, S2, S5, PL0, PL1; `edge_shift` PL1; `phi_end_shift` E2; `p_half` SP1, SS1, SP2D?; `wedge_sign` S3; `ts_fit_unit` R0.

### 0.6 Runs, resources, stop rules

At most 4 processes, `nice -n 10`, OMP_NUM_THREADS=1, PYTHONDONTWRITEBYTECODE=1, one run under about 20 minutes, results written line by line. No evolution is run: the stored columns and runs of #230 are read. The wedge solver (PL0, PL1) is N = 16000 cells per side at h = 0.5 in
anti-diagonal sweeps. A control that fires on real data stops the work until the cause is known; no bar is changed after a run of record has been seen. Discrepancies go in the report.
