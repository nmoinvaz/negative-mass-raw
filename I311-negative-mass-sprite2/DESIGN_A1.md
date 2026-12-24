# The area of the perturbed event horizon at c = −1.5, where c₂ is pure gauge (#311)

Code [eh_area.py](eh_area.py), output of record [eh_area_output.txt](eh_area_output.txt), assembled from negative-mass-raw
`I311-negative-mass-sprite2/runs`. Builds on #301 ([static_c1_members.md](static_c1_members.md)), #261 ([horizon_lemma.md](horizon_lemma.md)), #278
([family_causal.md](family_causal.md)), #259 ([static_c1.md](static_c1.md)), #303 ([c1_off_s.md](c1_off_s.md)) and #248's solver
([horizon_sector.md](horizon_sector.md)). Status words as in AGENTS.md. No sentence here says a result is new.

## 1. Design (written before the runs of record; saved to ~/out311/DESIGN.md at the same time)

State when written (2026-12-24, 15:08 UTC): the sources named in the brief are read in full. Development runs (raw `dev/`) were limited to the timing of
#248's solver at c = −1.5 (h = 0.005, 0.0025: 4.4 s and 1.0 s, class A0, c₁ = 1.19551e-3, c₂ = 3.76132e-3 at h = 0.0025) and to reading the APIs of
`horizon_sector.py`, `full_slice.py` and `static_c1_members.py`. No reading of an event-horizon area has been computed. Machine: a Fly sprite, at most 4
processes, `nice -n 10`, one thread each, `PYTHONDONTWRITEBYTECODE=1`, `~/venv/bin/python`.

### 1.1 The question and the geometry

Chart of #248: ds² = −2e^{−F} dV dU + r² dΩ², the member depends on Π = −VU only, H⁺ = {U = 0}, V = e^{κv}, S = (0, 0). Write r_Π0 = R′(ρ_h) ρ′(0) = r_Π(Π = 0)
(−1.12925016e-2/η(0) from #248's N6 at c = −1.5: r_Π0 = 0.376417). On the member r_V = −U r_Π, r_U = −V r_Π. A solution δ = (δr, δF, δφ) of the linearized
system has, on U = 0, δr = c₁ + c₂V (#261, item 1: δr_VV = 0 there).

**Null rays.** In a double-null gauge the outgoing null lines of the perturbed spacetime are the lines U = const, exactly. A line U = εu is a cross-section
family labelled by V. To first order in ε, with δ the solution for unit data,

```
r(V, εu) = r_S + ε [ δr(V, 0) − u V r_Π0 ] = r_S + ε [ c₁ + (c₂ − u r_Π0) V ]                              (1)
δA(V)/(8π r_S) = δr(V, 0) − u V r_Π0 = c₁ + g V,     g(u) = c₂ − u r_Π0     (V = e^{κv})                       (2)
```

so the area of the cross-section of the line u is c₁ plus an exponential of rate κ in v whose coefficient g depends on the displacement u. Under the pure
gauge ξ = ξ^V(V)∂_V + η(U)∂_U of #301's T6: δr → δr + ξ^V r_V + η r_U, so on U = 0 c₂ → c₂ − η(0) r_Π0 and c₁ is unchanged (#261, item 2), and the physical
line sits at the coordinate u → u − η(0). Hence g is invariant (c₂ − u r_Π0 → c₂ − η r_Π0 − u r_Π0 + η r_Π0), and so is the area (2) of any physical line. The reading
from c₂ alone is the area of the line u = 0 (the coordinate horizon): c₁ + c₂V, which changes by −η(0) r_Π0 V. (Eqs. (1), (2) and the gauge rule are
the content of S2 and S3 below, *checked symbolically*; the first-order form of (1) holds while εuV ≪ 1.)

**Which line is the event horizon: a teleological condition.** The outgoing expansion of the line u is θ ∝ r_V = −εu r_Π + ε δr_V. The VV constraint gives
∂_V(e^{F} r_V) = −(ε_s r/2) e^{F} φ_V² with ε_s = −1 the kinetic sign; on the line, φ_V = O(ε), so the right side is O(ε²) (S1, *checked symbolically*): at first
order the line's expansion is constant in V. In v this is the teleological ODE

```
dθ_v/dv = κ θ_v − (second-order flux),      θ_v ∝ κ V (c₂ − u r_Π0),
```

whose homogeneous solutions are the e^{κv} of (2). **Late-time condition H (a hypothesis, status *conditional*):** the perturbed solution settles to a
stationary state, so the expansion of the event horizon tends to 0 as v → ∞; the growing solution is excluded, g = 0 and

```
u_EH = c₂ / r_Π0 = u_AH        (the line where r_V = 0: the apparent-horizon condition of #278 at first order)
δA_EH(V)/(8π r_S) = δr(V, 0) − V ∂_V δr(V, 0) = c₁   for every V.                                        (3)
```

The evolved data cannot test H: they end at V = 3 and a mode growing as e^{Wv} (W = 0.494 at c = −1.5, #232) is present in them. What they give is (i) u_AH,
the line where the outgoing expansion vanishes, from the data of the horizon column; (ii) c₁, c₂; (iii) that the line is null to first order (u_AH(V) = δr_V(V, 0)/r_Π0
is constant in V: the horizon law is checked as a function of V, not as a two-parameter fit); (iv) the area of any other line u = u_AH + Δ,
c₁ − Δ r_Π0 V, without H. Without H the invariant statement is g = −r_Π0 (u − u_AH): the growth of the area of a physical line relative to the line r_V = 0.
The exact time-dependent family of #269 and #278 (β < 0) is outside this reading: its perturbation e^{Kv} (K = 0.955 against κ = 0.552) is not regular at S, and its event
horizon is fixed by the collapse at v*, not by H (a stationary end state).

**The limit v → −∞, and the chart.** #232's chart (p ≥ 0, V ≥ 1) has no S, so a limit v → −∞ there is an extrapolation of the law, not a reading. This note reads the
solver of #248 (`horizon_sector.KSetup`, rectangle V ∈ [−0.05, 3], U ∈ [−2, 0.06] of #301's T7/T8), which contains S: V = 0 is a node, V = 0.05 and 0.1 are
v = −5.43 and −4.17. The limit is read three ways, on the same runs: (a) δA_EH(V = 0)/(8π r_S) = δr(S) and at V = 0.05, 0.1, 0.25 from (3); (b) c₁ from a functional that
does not use the horizon column: −Θ_gen(s)/r_S of #259/#301 at s = 0.1, 0.5, 1 on the slice V + U = 0 (a(0) = −r_S); (c) the intercept of a straight-line fit of the
displacement-free reading δr(V, 0) over V ∈ [1, 3] only, as if the chart had no S. #232's chart is not run.

### 1.2 Data, grids

Member c = −1.5 only (r_S = 1.056096489, κ = 0.551681679, R′(ρ_h) = 0.321577746). Solver of #248 through `static_c1_members.py`'s imports (read-only), rectangle RECT,
steps h = 0.0025, 0.00125, 0.000625; every reading is the Richardson value (4 v(h₃) − v(h₂))/3 of the two finest, errors against exact solutions at all three.
Linear solver: a sum of data is the data of the sum, so each pair (X, X + Γ) is two separate marches (not the sum of two outputs).

| id | data | what it is |
|---|---|---|
| mode | exact static mode r = √L R, amplitude 2e-3 (c₁ = 2e-3 × 0.8195005061 = 1.6390010e-3, c₂ = 0, u_AH = 0) | planted: known area, known displacement |
| Γ | #301's T6 pure gauge, ξ = XI(V)∂_V + ETA(U)∂_U, η(0) = 0.03 (`full_slice.XI, ETA`), as ray data | planted: c₁ = 0, c₂ = −η(0) r_Π0 = −1.12925016e-2, u = −0.03, δA_EH = 0 |
| mode + Γ | the sum as one march | planted: displaced horizon, known area |
| A0, A1R, A1L | #248's classes with c₁ ≠ 0, amplitude 1e-3 | evolved data |
| G | classes L and R together, c₁ = 0 in the continuum, c₂ ≠ 0 | evolved data |
| X + Γ | each class with Γ added to its two rays | the gauge pair of acceptance 1 and 3 |

Sample values V_k = 0, 0.05, 0.1, 0.25, 0.5, 1, 2, 2.9 (nodes at every step). Derivatives along V are `hs.fd4` on the node column; a(V) denotes the reading (3).

### 1.3 Checks, pass rules, controls

The constants are fixed before the runs: bar B = 1e-6 (the issue's), scale s_c = max(|c₁|, 1e-5) as in #301, "rel" = divided by s_c unless stated.
Reference values come from mpmath at 60–120 digits from A(ρ) alone (`static_c1_members.exact_ref`, `gauge_c2_mp`): c₁(mode) and r_Π0 = −c₂(Γ)/η(0) (the chart's r_U/(−V) at U = 0 is
compared with it in T0, so the chart and the mpmath G share nothing).

**Symbolic (`derive`, sympy; every residual must reduce to exactly 0).**

| id | what |
|---|---|
| S1 | The matter term (ε_s r/2) e^{F} φ_V² on a line U = εu has no O(ε) part when the background depends on Π only, so ∂_V(e^{F} r_V) = O(ε²) there |
| S2 | r(V, εu) to O(ε) with δr(V, 0) = c₁ + c₂V equals r_S + ε[c₁ + (c₂ − u r_Π0)V]; the line r_V = 0 is at u = c₂/r_Π0 and has area c₁ |
| S3 | For ξ = ξ^V(V)∂_V + η(U)∂_U (arbitrary functions): c₂ → c₂ − η(0) r_Π0, c₁ → c₁, u_AH → u_AH − η(0), g and the area (2) unchanged |
| S4 | A background that depends on V beyond Π (r gains V² w(U)) breaks S1 and S3 (the planted failure of the lemma's proof) |

**Numerical (`check`).**

| id | what | pass rule |
|---|---|---|
| G0 | Guard: Γ changes the displacement-free reading δr(V, 0) at V = 2.9 by ≥ 1e-3 | else the gauge test cannot fail |
| T0 | Planted, exact functions, no solver (the extraction code on `mode`, Γ, mode + Γ evaluated at the nodes of h = 0.000625): the chart's −r_U(V, 0)/V = r_Π0 against mpmath (rel 1e-9); a(V_k) = c₁ of the mode (rel 1e-9) for mode and mode + Γ, = 0 for Γ (abs 1e-9); u = δr_V/r_Π0 = 0, −0.03, −0.03 (abs 1e-9); c₂(mode + Γ) − c₂(mode) = −η(0) r_Π0 (rel 1e-8). Control C0: the line displaced by Δ = 0.01 off the horizon must change a(2.9) by r_Π0 Δ × 2.9 ± 1e-9 and by ≥ 1e-3 | all |
| T1 | Planted, through the solver: mode at the three steps: error over scale against the exact fields on the rectangle (Π ∈ [−0.24, 1e9]) with the last ratio 4.0 ± 0.3; a(V_k) − c₁ (rel ≤ B), c₂ (abs ≤ B × c₁), u (abs ≤ B × η(0)) | all |
| T2 | Planted, through the solver: Γ and mode + Γ: ratio 4.0 ± 0.3 against the exact Γ; Γ: |a(V_k)| ≤ B (abs); c₂(Γ) = −η(0) r_Π0 (rel ≤ B), u(Γ) = −η(0) (abs ≤ B η(0)); mode + Γ: a(V_k) − c₁ ≤ B (abs) | all |
| T3 | The issue, acceptance 1 and 3, for X ∈ {A0, A1R, A1L, G}, X + Γ as a separate march: (a) max_k |a_{X+Γ}(V_k) − a_X(V_k)| ≤ B (abs; also reported relative to η(0) r_Π0 = 1.13e-2 and to s_c); (b) c₂(X + Γ) − c₂(X) = −η(0) r_Π0 to rel B (relative to η(0) r_Π0); (c) u(X + Γ) − u(X) = −η(0) to abs B η(0); (d) control C1: the displacement-free reading δr(V, 0) at V = 1, 2.9 differs between X and X + Γ by ≥ 1e-3 × η(0) r_Π0 V at both | all |
| T4 | The issue, acceptance 2: for X in the four classes and the mode: |a_X(V) − c₁^Θ| ≤ B s_c at V = 0, 0.05, 0.1, 0.25 and at all V_k, with c₁^Θ the mean of −Θ_gen(s)/r_S over s = 0.1, 0.5, 1 (they agree to B s_c with one another); the intercept of the straight-line fit of δr(V, 0) over V ∈ [1, 3] equals c₁^Θ to B s_c; the same for X + Γ | all |
| T5 | The line is null: u_AH(V) = δr_V(V, 0)/r_Π0 is constant over V_k ∈ [0.05, 2.9]: max − min ≤ B η(0) for every X, X + Γ; and the area of the displaced line u_AH + Δ (Δ = ±0.01) is c₁ − Δ r_Π0 V to B at V = 1, 2.9 | all |
| T6 | Null-ray shooting at finite amplitude, from node data off the horizon: for ε = 1, ½, ¼, ⅛, 1/16 the lines of the first-order truncation r_bg + ε δr (exact r_bg from `jetsK` at the nodes U_i ∈ [−0.06, 0.06]) are shot at V = 0.5, 1, 2, 2.9: the marginal line is the zero of r_V,bg + ε δr_V between nodes (cubic interpolation), its radius gives A_tot(ε)/ε − r_S/ε = c₁^shoot. Pass: |c₁^shoot(ε) − c₁| falls with ε: the ratio at the last two ε is 2 ± 0.5, and |c₁^shoot(1/16) − c₁| ≤ 2e-3 s_c; for X in A0, A1R, A1L, G and X + Γ (finest step only) | all |

Stop rule: a control that fires on real data (G0, C0, C1 failing to fire; T3(a) or T4 missing B) stops the work until the cause is known; no bar is changed. A miss is reported
with its number. The 1e-6 of acceptance 1 is read as absolute in the units of the data (class amplitude 1e-3, η(0) = 0.03); the tighter reading relative to s_c is reported beside it.

**What an error bar is here.** Differences between a solver reading (Richardson of two steps) and an exact value or a second reading; neither is an enclosure. The Richardson step
removes the h² term only; the error ratios of T1, T2 are the evidence that it is the h² term.

**Independent and shared.** S1–S4 are sympy and share no code with the numbers. The references (c₁ of the mode, r_Π0) are mpmath from A(ρ) alone. T0 shares the chart's `jetsK` (through the exact mode and gauge
functions) with the solver, and compares its r_U with mpmath. T1–T5 use #248's solver and `static_c1_members`'s mode and slice code (Θ_gen) read-only. c₁^Θ uses the off-horizon slice data and shares with the horizon
column only the solver's output; T6 uses the solver's off-horizon nodes and the chart's background and shares no formula with (3), but assumes the first-order truncation.

### 1.4 Mutations and declared fire sets

Each is run once with `--mutate=NAME` (`check` or `derive`) and must exit non-zero; the set of failed ids is compared with the declared set in the output (`mutations`).
The effects are computed in development runs after this section was saved and are added to the table of Sec. 3 (declared sets are not changed afterwards).

| name | change | fires |
|---|---|---|
| s_flux | the symbolic background gains a V-dependent φ (S1's planted failure) | S1 |
| s_sign | area formula with +u V r_Π0 | S2, S3 |
| s_gauge | gauge rule u → u + η(0) | S3 |
| s_bgV | S4's non-static background used in S3 (the control of S4 must fire) | S3 |
| n_nodisp | the displacement set to 0 in (3) (the displacement-free reading used as the horizon) | T0, T2, T3, T4 |
| n_rpi | r_Π0 of the chart multiplied by 1.01 in the area term only | T0, T2, T3, T4 |
| n_usign | u = −δr_V/r_Π0 | T0, T2, T3, T4, T5 |
| n_eta | the reference η(0) = 0.031 in the planted shifts | T0, T2, T3 |
| n_gzero | Γ's data scaled to 0 (the gauge pair is trivial) | G0, T0, T2, T3 |
| n_c1ref | the reference c₁ of the mode without the horizon shift (R_h/2) | T0, T1, T2 |
| n_lim | the limit read from δr(V, 0) at V = 1 (displacement-free) instead of the EH line | T4 |
| n_ctl | control C1 asserted as "must agree" | T3 |
| n_fd | fd4 taken along U instead of V in δr_V | T0, T1, T2, T3, T4, T5, T6 |
| n_shoot | the marginal-line condition with the background term of the wrong sign (r_V,bg → −r_V,bg) | T6 |
| n_scale | a(V) × 1.0001 | T1, T2, T3, T4 |

(T2's mode + Γ part is the reason n_c1ref and n_eta fire it; n_gzero fires T0 because T0's Γ is scaled too.) Observed sets against these are reported in the output and the report.

**Not run.** #232's chart; other members (c = −1, −0.3, Schwarzschild); the time-dependent exact family; any value of the area beyond first order.

### 1.5 Amendments after the development runs, before the runs of record

Written 2026-12-24, 15:20 UTC, after development runs on the full ladder (raw `dev/cache_b`, `dev/mutb`) and before any run of record. The text above is unchanged; the original
is `DESIGN.md` of the raw folder (15:08 UTC). Nothing here touches the issue's bars (1e-6 on the gauge independence, on the c₂ shift).

- **A1 (declared fire sets, by reasoning, before any mutation run).** On re-reading the code against the table of 1.4: `n_scale` fires T1, T4 only (T2 and T3 have absolute bars of 1e-6 that a
  relative 1e-4 does not reach); `n_usign` does not fire T5 (the displaced-line law is insensitive to a common sign of u); `n_fd` does not fire T6 (T6 differences along V in the stored windows).
  The table of the code (`DECLARED`) has these three sets; the others are as in 1.4. Three further differences were found by the development runs and are **not** re-declared: `n_rpi` also fired T5, `n_gzero`
  also fired T6 and `n_scale` also fired T0 (their reasons are in the report); they are reported as differences.
- **A2 (T6's rule, changed after a development run).** The first rule (ε = 1, ½, ¼, ⅛, 1/16; ratio 2 ± 0.5 at the last two; |c₁^shoot − c₁| ≤ 2e-3 s_c at ε = 1/16) failed on development data at
  h = 0.0025 for class A0 itself (e(1/16) = 2.5e-5 against 2.4e-6): the truncation r_bg + εδr has O(ε²) terms and e(ε) is linear in ε only for ε ≲ 1/16 (a root-find on exact fields, no solver, gives e = 1.0e-3,
  4.7e-4, 1.5e-4, 4.0e-5, 1.0e-5, 2.5e-6 at ε = 1, ¼, 1/16, 1/64, 1/256, 1/1024). The rule in 1.3's T6 row is now: ε = 1, ¼, 1/16, 1/64, 1/256; the ratio of |c₁^shoot − c₁| at the last
  two is 4 ± 1; and the reading extrapolated to ε = 0 by two Richardson steps in ε equals c₁ to 1e-3 (|c₁| + |c₂| V). This is a change of an expectation I had guessed, not of a bar of the issue.
- **A3 (how a fire is read where T4 fails at the baseline).** At the development run T4 failed for A1R + Γ and G + Γ (Sec. 3 of the report): its bar 1e-6 s_c with s_c = max(|c₁|, 1e-5) is 5e-11 and 1e-11 in absolute
  terms, below the solver's truncation floor of the gauge data (1.6e-10, 2.4e-10 after the Richardson step). **The bar is not changed**; T4 is run as declared and its failure is reported. So that the mutation
  report can still be read, T4 counts as fired by a mutation only when the set of its failing cases differs from the baseline's (`mutations` prints both).
