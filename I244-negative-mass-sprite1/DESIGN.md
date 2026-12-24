## Design (written before the runs of record)

This section was saved as `DESIGN.md` in the raw folder before the first run of record. The development runs that preceded it are listed at its end (Sec. D6).
Phase 1 is the boundary and its checks; phase 2 (A\*ₕ at second order and the lifetime slope at two h) runs only if the phase-1 gate below is met.

### D1. Scope

c = 0.5 first, then c = 3 (W = 1.7097870029 and 5.2037281506, [polar.md](polar.md) Sec. 4). Nothing at c ≤ 0 (#232, #250).

### D2. Where the AdS boundary lies, and what the grid does there

- **Position.** With dρ/dl = A and A ≈ 2cρ² as ρ → −∞, l(ρ) has a finite limit: l∞ = −∫_{−∞}^{1} dρ/A. The AdS end is the timelike line x⁺ − x⁻ = √2 l∞ in the
  null coordinates x^± = (t ± l)/√2 of #217's tortoise gauge (e^{−f} = A, t the Killing time). Near it r ≈ 1/(2c (l − l∞)) and e^{−f} ≈ 1/(2c (l − l∞)²).
- **Cutoff.** A uniform grid of step h cannot follow r ~ 1/Δ (Δ = l − l∞): r changes by a fraction h/(√2 Δ) per cell. The grid ends at ρ_b < 0, a timelike line at the
  tortoise coordinate l_b = l(ρ_b), with ρ_b = −6 at c = 0.5 (Δ = 0.083) and ρ_b = −3 at c = 3 (Δ = 0.055). The cutoff changes the growth rate by the amount of the
  table in D6 (a 1D computation that shares only the radial equation of #212/#218): 2.0e-5 (c = 0.5) and 1.3e-3 (c = 3), relative.
- **Grid.** Node (i, j) is at x⁺ = i h, x⁻ = j h. One data ray, x⁻ = 0, carries the member from the boundary corner (node (0, 0), l = l_b) to large l; the boundary line
  is i = j; the observer (ρ = 1, l = 0) is at i − j = m, so h = √2 |l_b| / m. The sweep fills row j + 1 from row j: a boundary node (j + 1, j + 1) from the boundary
  condition, then #217's diamond update (`evolve.row_step`, unchanged, on slices) for i > j + 1. A left ray is not used: the first design (two rays, the boundary reached at row m)
  would have needed the left ray from later rows of the run that extracts the mode, and those are nonlinear.
- **Boundary condition (declared scheme `dirichlet`).** Three conditions on the node (r, f, φ), with r = R_b, f = f_b the member's values at l_b, and
  Φ = r²(φ − φ_m(r)) with zero normal derivative at the midpoint of the boundary edge S N (second order: the two nodes E, E3 lie on its normal line):
  Φ_N = (9Φ_E − Φ_E3)/4 − Φ_S. φ_m(r) is the member's φ as a function of the areal radius. At linear order Φ = √2 Y (1 + O(1/ρ²)), Y = δr − (ρR/√2) δφ (#212's gauge-invariant
  variable), so Φ_ρ = 0 is Y_ρ = 0, the source-free condition β = 0 of [polar.md](polar.md) Sec. 2 (δφ ~ √2(β/ρ + α/ρ²)) applied at ρ_b; its error is O(y₂/ρ_b³) in β/α, which is the
  1D table in D6. The first boundary node is the corner's values (the member's boundary nodes are all equal).
- **What this scheme does not do (known before the runs).** The line is the surface r = R_b with a fixed lapse; the constraint C₋₋ = r₋₋ + f₋r₋ − (r/2)φ₋² = 0 is not imposed at
  the boundary node, and r C₋₋ is constant along each row (∂₊(r C₋₋) = 0 on solutions), so a violation there enters the whole row. The scheme is a rigid wall: for a perturbation it
  fixes both r and f at the wall and then C₋₋ and C₊₊ together require ∂_T r₊ = (r/4)(φ₊² − φ₋²) there (derived in D6), which the interior does not obey unless the wall carries a surface stress.
  The checks B3, LR and B4 are there to see whether this matters.

### D3. Planted cases, controls and pass rules (fixed here; each can fail)

| id | what | pass rule | mutation that must fire it |
|---|---|---|---|
| R1 | #218's M-AdS root at c = 0.5, 3 through `polar.mads_mismatch` (R2 settings), unchanged | within 1e-9 of the stored 1.7097870029, 5.2037281506 | none (a mismatch is the failure) |
| R2 | `evolve.job(-1.5, 0.01)`, unchanged, against #240's stored lo = −7.041130273137242e-07 | within 1e-9 (same code, same machine class) | none |
| W1 | the cutoff problem (Y′ = 0 at ρ_b) by 1D shooting through the throat arc, against #218's W | relative ≤ 5e-5 (c = 0.5), ≤ 2e-3 (c = 3); the control Y = 0 at the cutoff must differ by ≥ 1% | the control is the mutation |
| B1 | static member on the strip: max over rows ≤ t_chk of the error of r, f, φ against the exact member, three m | orders log₂(err_m / err_2m) in [1.75, 2.25] for both pairs and all three fields; error at the finest m ≤ 1e-4. c = 0.5: m = 512, 1024, 2048, ρ_b = −6, t ≤ 3.0; c = 3: m = 1024, 2048, 4096, ρ_b = −3, t ≤ 0.8 (the unstable mode multiplies seeds by e^{Wt}, so the window is short at large W) | `rb_off` (R_b × 1.001), `bc_f_sign` (f_b + 0.01 at the wall) |
| B2a | a test scalar in pure AdS (φ = φ_b = −π/√2, V′ = 0, A = 1 + 2cr², conformally coupled, u = rδφ obeys u_tt = u_ll) reflected off the cutoff at R_b = 10, c = 0.5, against the exact reflection off the cutoff (the Robin condition ∂_l(ru) = 0 solved by an ODE, sharing nothing with the grid code) | error/peak ≤ 2% at m = 1024 (acc); order of convergence m = 512 → 1024 ≥ 1.75 (order) | `bc_phi_sign` (acc), `bc_dirichlet` (Φ_N = 0; acc) |
| B2b | the same against the true source-free reflection at r = ∞ (u odd about l∞) | the cutoff error falls by ≥ 3 per doubling of R_b = 5, 10, 20 at m = 1024 | `bc_dirichlet` |
| B3 | the growth rate of Y at the observer from the untuned member's truncation seed, ln|Y| over the last two time units (c = 0.5: t ∈ [7, 9], m = 1024; c = 3: t ∈ [2, 3], m = 2048), against the cutoff problem's W_b | within 1.5% (#217's E5 bar) | none declared (it is the test of the closure) |
| LR | the odd part of Y for ± a compact pulse of 1e-6 (constraint solved for r), c = 0.5, t ∈ [7, 9], m = 1024 (the truncation seed cancels) | within 1.5% of W_b | none |
| B4 | diagnostic, no pass rule: C₋₋ (grid minus the exact member's grid) on the observer's column at t = 7 against Y | reported | |

**Gate for phase 2:** B1, B2a, B2b and B3 at c = 0.5 all pass. **A control that fires on real data stops the work until the cause is known; no threshold is loosened.**
B2a's order bar of 1.75 is declared as the scheme's design order (the midpoint rule is second order); in development it measured 0.99 (D6), so the unmutated run is expected to fail B2a.order and the note
reports it.

### D4. Phase 2 as designed (not built here)

- **Family:** member + A × δ̂ with δ̂ the mode's shape in the code's own gauge, the row of the untuned run at the first observer cell with |Y| ≥ 2e-4, minus the member, divided by Y at the observer node; on the one data
  ray there is no left ray. (#240's analytic route is not available: it needs Y(ρ) through the throat and a gauge map to the strip.)
- **Lifetime:** the first row at which |Y − Y_ref| ≥ 2e-5, Y_ref the tuned run's (A\*ₕ) Y, since the reflected truncation error rings at 1e-3 (h = 0.01) and must cancel; fate = sign of Y − Y_ref.
  A\*ₕ by bisection to 1e-14 on the sign of Y at |Y| = 1e-2. Series A = A\* ∓ 10^{−e}, e = 5 to 11.5, fits as `ev.fit_set`, two h at least, one constant per side.
- **Outcome rule (collapse and expansion):** the side on which the weighted finder (r₊ < 0, r₋ < 0, 2e^f r₊r₋ ≥ 0.02, #217) fires at a cell before the boundary's reflection reaches it is *collapse*; the side
  without it is *expansion*. Planted check: the finder applied to the exact static nodes (r₊r₋ ≤ 0) finds nothing, and to hand-built cells with r₊ = r₋ = ∓0.5, f = 0 classifies trapped / anti-trapped.
- **The sign-flip control of the issue.** Replacing δ̂ by −δ̂ maps A − A\* to −(A − A\*): the two outcomes swap sides, they do not merge, so "does not separate the outcomes" cannot fail as worded. What the control can
  detect: a sign or offset error in how the family or the fate is built. Pass rule: A\*ₕ(flipped) = −A\*ₕ to the bisection tolerance, the fates swap, and the T series of the two sides equal the other sides' of the
  unflipped run.
- **√2 mutation:** `time_unit` scales T by √2 in the fit; the slope comparison with 1/W_b must fail.
- **Planted series:** `ev.check_planted`'s oracle through `ev.bisect`, `ev.series`, `ev.fit_set` at W_b of each member (slope recovered, √2 rejected).

### D5. Fit errors (what an error bar is)

OLS SE (statistical), the spread over the five windows and sides (the envelope of s ± 2 SE), and the difference of the two finest h: three different things, as #217.

### D6. Development record (before this design; logs in `I244-negative-mass-sprite1/dev`)

- **Reproductions (done first, rc 0):** `polar.py mads 0.5 --res=R2` gives W = 1.7097870028547713, equal to the stored value; `evolve.py job --c=-1.5 --h=0.01` gives lo = −7.041130273137242e-07, hi = −7.04113021492958e-07.
- **Cutoff problem (1D, Y′ = 0 / Y = 0 at ρ_b), c = 0.5:** ρ_b = −4: 1.709940 / 1.792995; −6: 1.709822 / 1.758421; −10: 1.709793 / 1.735888; −20: 1.709788 / 1.721757 (W = 1.7097870029).
  **c = 3:** ρ_b = −2: 5.224873 / 6.031752; −3: 5.210632 / 5.689351; −4: 5.206756 / 5.542498; −6: 5.204652 / 5.412655; −10: 5.203931 / 5.321084 (W = 5.2037281506). A second-order Robin condition
  (Y′ = −(W² − 4c² − 4c) Y/(12c²ρ³)) is closer still (c = 3, ρ_b = −3: 5.202408) and was not used.
- **Geometry:** the first design (two rays, boundary reached at row m) was dropped: the left ray of the mode's data needs the column of the untuned run at later rows, where the run has collapsed; the plain two-ray kernel
  at c = 0.5 also shows a truncation front from the AdS tail (Y jumps at t ≈ 3, h² convergent). The one-ray strip replaced it.
- **Boundary closures tried** (all with r = R_b except where noted; static test t ≤ 3, growth of the seed): f from C₋₋ integrated along the column; f from the normal-derivative relation
  r₊(f₊ − f₋) = (r/2)(φ₊² + φ₋²) + 2r₊₋ at the midpoint rule; r from C₋₋ with e^{−f}/r² fixed (the physical conformal condition) and with f fixed; f from C₋₋ at E by leapfrog, Euler, and along the line by
  Adams–Bashforth; local Robin conditions from the falloffs (∂_n(Δδr) = 0, ∂_n δf = 0, ∂_n(r²δφ) = 0); ghost nodes with a parity for each deviation (8 combinations). All of them that leave r or f dynamic are unstable
  (errors e^{κt}, κ ≈ 6 to 17, the pole rate √2 r₋/r of r ~ 1/Δ and the slope ∂G/∂f of the f relation); under-relaxing f or r toward the constraint value (θ ≤ 0.2) is stable and second order and gives the same
  growth rate as the rigid wall. Only the rigid wall `dirichlet` and the under-relaxed ones are stable; `dirichlet` is declared. `evolve_mads.py variants` prints the table.
- **Growth of the seed with the declared scheme, c = 0.5, ρ_b = −6:** 0.758 at h = 0.0025 (0.739 at ρ_b = −4, 0.759 at −10; 0.739 at h = 0.0048 and 0.0012 with ρ_b = −4), against W_b = 1.7098. At c = 0.1, 0.2, 0.3 it is 1.20, 1.11, 0.99
  against 1.264, 1.359, 1.5. At c = 3: 0.3 to 0.9 against 5.21. Not clean enough to call it a mode before the runs of record; the shape of Y on a constant-t slice at c = 0.1 is close to the 1D eigenfunction, at
  c = 0.5 it is not.
- **B2a in development:** 0.0075, 0.0038, 0.0019 of the peak at m = 256, 512, 1024 (order 0.99); against the true reflection 0.59, 0.18, 0.03, 0.004 at R_b = 5, 10, 20, 40. Mutation sets: `rb_off`, `bc_f_sign` fire B1 (all four
  sub-checks); `bc_phi_sign` (unstable, NaN) and `bc_dirichlet` fire B2a.acc, B2a.order and B2b.
- **Constraint relation at a rigid wall (symbolic, by hand, D2):** with r and f constant along the line, C₊₊ − C₋₋ gives ∂_T r₊ = (r/4)(φ₊² − φ₋²); with the background φ₀₊ = −φ₀₋ ≠ 0 this is a linear relation between δr₊ and δφ at
  the wall, not a free scalar reflection.
design saved 2026-12-24 01:58:57 UTC
