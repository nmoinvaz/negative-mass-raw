## 1. Design (written before the runs of record)

Machine: a Fly sprite (8 cores, 16 GB), at most 3 processes, `nice -n 10`, one thread each. Python `~/venv/bin/python`. The development runs that precede this section are in the raw folder `dev/`
(`d1.py` the symbolic derivation, `d2.py` a first reading of class G at h = 0.01, `d3.py`, `check_dev1*.log`, `mut_*.log`). They found the formula of Sec. 2 and set the points below; what they changed in
my own first draft of the checks is listed at the end of this section.

**Question.** #259's Θ_gen = −c₁ is constant on V + U = 0 only (time-symmetric slice, δr′ along the slice). On V + U = 2w ≠ 0 the slice is not a Killing time slice and the argument of #259 does not apply.

**Candidate (from the structure of Θ_gen, not assumed).** Θ_gen is, on V + U = 0, the dual-Killing derivative r (V ∂_V + U ∂_U) δr = r s δr′ plus zeroth-order terms. Its covariant extension to a point (V, U),
Π = −VU, ε = −1, chart of #248 (−2e^{−F} dV dU), is

```
Φ = r (V F_V − 1) δr + r (V δr_V + U δr_U) + ε r² V φ_V δφ + r V r_V δF
```

On the slice V = w + s, U = w − s: V δr_V + U δr_U = s δr′ + w n with δr′ = (∂_V − ∂_U) δr and n = (∂_V + ∂_U) δr. The term r w n is the normal-derivative (∂_N) term; it vanishes at w = 0, where Φ is
Θ_gen. The coefficients are those of Θ_gen at w = 0 (a = μP − μ_s = r (Π F_Π − 1)). The claim to test is d_V Φ = d_U Φ = 0 on every solution of the full linearized system, so that c₁ = δr(S) = −Φ at
any point of the domain (Φ(S) = −r_S δr(S) = −δr(S) at c = −1), not only on a slice.

**What the checks must establish.**

| id | what | type | pass rule |
|---|---|---|---|
| S1 | d_V Φ = d_U Φ = 0 modulo the three linearized evolution equations (`linear_derive.py`'s, in Kruskal V, U), both constraints C_VV, C_UU, and the background relations (r_ΠΠ, F_ΠΠ, φ_ΠΠ from the evolution equations; F_Π from constraint against evolution) | sympy | every coefficient of the jet reduces to exactly 0 |
| S2 | Φ of the pure gauge L_ξ(member), ξ^V(V), ξ^U(U) arbitrary, δF = ξ·∂F − ξ^V′ − ξ^U′ | sympy | reduces to exactly 0 |
| S3 | the chart form of #232, (V, U) = (e^{bp}, −Q(σ)), f = F − ln(bV(−Q′)): Φ = (r/b)[δr_p + f_p δr + r_p δf + ε r φ_p δφ] + r (Q/Q′) δr_σ | sympy | difference reduces to exactly 0 |
| S4 | slice form r (V δr_V + U δr_U) = r (s δr′ + w n); at w = 0 the coefficient a equals #259's μP − μ_s | sympy | exact |
| K0 | the background relation used by S1 (F_Π from constraint against evolution) on the member | numbers, 10 points of the Kruskal chart (`jetsK`) | relative 1e-8 |
| K1 | **planted:** the exact static mass mode r = √L R (#259 Sec. 3, c₁ = 1/2 per unit δL) on slices V + U = 2w, w = −1, −0.45, −0.25, −0.1, 0.1, 0.25, 0.45, 1, 2.5, at s = −30 … 1e4 (Π ∈ [−0.24, 1e11]; 90 points, through the interior for \|s\| < \|w\|), through the slice form with the w n term | numbers | \|Φ + 1/2\| ≤ 1e-9 |
| K2 | **planted:** exact pure gauge L_ξ(member) (ξ, η cubic/trigonometric, δF ≠ 0, second jets by 4th-order differences of `jetsK`, step 1e-3) at points of slices w = −0.6, −0.15, 0.15, 0.4, 1.5 | numbers | \|Φ\| ≤ 1e-8 of the largest of the five terms |
| K3 | chart coefficients of `linear.bg` (r f_p/b, −r²φ_p/b, r r_p/b, r/b, −r tanh/b; also the U-side α) against `jetsK` of the Kruskal chart, independent code, 40 points through the horizon and the interior | numbers | relative 1e-8 |
| K4 | **planted, through #232's solver:** the exact mode as ray data (amplitude 2e-3, c₁ = 1e-3) on p = 0 and σ = 0, marched at h = 0.01, 0.005, 0.0025; c₁ = −Φ at the five points and the 59-point lattice, and the horizon fit | numbers | Richardson of h = 0.005, 0.0025: relative error ≤ 1e-6 at the five points, the lattice and the fit; error ratio at the last halving in [3, 5] |
| P1, P2 | **the issue:** #232's classes L and G (pulse amplitude 1e-3, centre 3.5, width 0.5, c = −1, P = 7): c₁ from Φ at the five points (p, σ) = (1, 3.5), (3.5, 1), (3.5, 3.5), (2, 4), (5, 3), w = 1.21, 11.5, 11.7, 3.01, 45.0, against the horizon fit of T9 (`horizon_fit` of δr on H⁺ over p ∈ [0, 7]) | numbers | \|c₁pt − c₁fit\| ≤ 1e-9 (1e-6 of the pulse amplitude; c₁ is 0 in the continuum for the pulses, so a relative bar is not defined); ratio at the last halving of the largest raw difference in [3, 5] |
| P3 | corner classes A0, A1R, A1L of #232 (c₁ = 3.03e-4, −1.57e-3, 1.57e-3, nonzero): the same five points | numbers | relative to \|c₁\| ≤ 1e-6 |
| P4 | lattice of 59 points: p = 1 … 6, σ = 2, 6, 10, 14, 15.5, 16 (horizon node), 17, 18.5, 20 (interior), plus the five: classes L, G, R, A0, A1R, A1L | numbers | pulses ≤ 1e-9 absolute; corner classes ≤ 1e-6 relative |
| C1 | **the control of the issue:** Φ with the ∂_N terms dropped (r (V δr_V + U δr_U) → r s (δr_V − δr_U)) | numbers | it must fail: on every slice w of K1 by ≥ 1e-3 at its worst s; on K2 by ≥ 1e-3 of the largest term at every point; at ≥ 3 of the five points of L and of G by ≥ 1e-6 (1000 × the bar) |

Richardson is (4 v(h/2) − v(h))/3 of h = 0.005, 0.0025. The derivatives δr_p, δr_σ at a node are 4th-order central differences (`fd4`) of the solver's δr; δf and δφ are node values.
The "five points" are on five distinct slices V + U = 2w, all with w ≠ 0. `march` stores the readings at the lattice and the horizon fit per (class, h); `check` applies the functional to the stored readings,
so a mutation of the functional runs in seconds against the same data.

**What an error bar is here.** The comparisons are of two computations of one number, c₁: the point reading −Φ and the horizon fit (c₁ of c₁ + c₂ e^{bp} fitted to δr on H⁺, V ≥ 1, extended to V = 0
by the horizon law). Neither is an enclosure; the fit has its own truncation error (it falls by 4 per halving, seeds 1e-9 … 1e-13 for the pulses).

**Independent and shared.** S1–S3 are sympy and use the linearized equations as written in `linear_derive.py` (re-entered here, with the same ε = −1 and the same constraint C_pp = r_pp + f_p r_p +
(ε/2) r φ_p²). K1, K2 use the Kruskal chart's `jetsK` and #259's `StaticMode`; K3 compares `linear.bg` (chart of #232) with `jetsK`; K4, P1–P4 use #232's solver and the exact mode of #259 as ray
data (the same function of Π as the Kruskal chart's, which K4 tests). The horizon fit shares nothing with Φ except the solver's δr.

**Mutations**, each with the checks it must fire, computed in the development runs (`dev/mut_*.log` and the derive runs of `dev/`) and declared here before the runs of record. The effect is the largest deviation of the target check.

| name | change | fires | effect in development |
|---|---|---|---|
| s_alpha | α = r V F_V (the −r dropped) | S1 S2 S4 | nonzero coefficients |
| s_gam | sign of the δφ coefficient | S1 S2 | nonzero coefficients |
| s_zeta | δF coefficient dropped | S1 S2 | nonzero coefficients |
| s_noN | V δr_V + U δr_U → s (δr_V − δr_U) | S1 S2 S4 | nonzero coefficients |
| s_gsign | sign of ξ′, η′ in the gauge δF | S2 | nonzero |
| s_tanh | sign of the Q/Q′ term of the chart form | S3 | nonzero |
| n_noN | the control of the issue applied to the main functional | K1 K2 K4 P1 P2 P3 P4 | K1 3.5; K2 3.2; P1 0.52; P2 0.33; P3 relative 1.2e4 … 3e4 |
| n_noF | ζ δF dropped | K1 K2 K4 P1 P2 P3 P4 | K1 16; P1 6.7e-4; P2 2.4e-4; P3 relative 2.8 … 39 |
| n_nophi | γ δφ dropped | K1 K2 K4 P1 P2 P3 P4 | K1 0.95; P1 6.9e-4; P2 2.5e-3 |
| n_alpha | −r dropped from α | K1 K2 K4 P1 P2 P3 P4 | K1 143; P1 4.9e-4; P2 1.5e-3 |
| n_gam | sign of γ | K1 K2 K4 P1 P2 P3 P4 | K1 1.9; P1 1.4e-3; P2 4.9e-3 |
| n_tanh | sign of the Q/Q′ term in the chart form | K3 K4 P1 P2 P3 P4 | K3 2.0; P1 2.7e-3; P2 2.4e-3 |
| n_scale | Φ × 1.01 | K1 K4 P3 P4 | K1 5.0e-3; P3 relative 1.0e-2 (the pulses with c₁ = 0 do not fire) |
| n_bgrel | wrong sign of the potential term in K0 | K0 | 1.2 |

`mutations` compares the fired sets of the stored logs with these.

**What the development runs changed in my own first draft** (all before this section; none moves a bar of the issue): (i) K0's point list had a point outside the chart's table (Π = −0.6, r = 16); K0 failed
there with a relative 0.6, the point was replaced by one inside (the relation holds to 8.7e-15 at the other nine); (ii) C1 first required the control to miss at each of the five points, but where the pulse is absent
the dropped term is small (L at (3.5, 1): 3.8e-13) and for the mode at large s it is O(1e-9): the rule is now "every slice at its worst s" for the mode and "≥ 3 of five" for L and G; (iii) P4 first compared with
1e-6 of the largest term at the point, which is 0/0 where the field vanishes (L, R; 4.7e1 and 3.9e287); it is now the issue's bar, 1e-9 absolute for the pulses, 1e-6 relative for the corner classes. Raw errors at
h = 0.01, 0.005, 0.0025 in development: L 7.3e-8, 1.8e-8, 4.5e-9; G 5.9e-8, 1.5e-8, 3.7e-9; the mode 1.7e-9, 4.3e-10, 1.1e-10.
