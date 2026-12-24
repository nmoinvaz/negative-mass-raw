### Amendments (after the design above was saved; reasons given, no threshold loosened)

1. **P1's closed forms on H⁺ (design error).** The design table says δr_H = δφ_H = 0 for the pure gauge. δr_H = 0 is right (r_v = r_U = 0 on H⁺). δφ_H is not
   zero: φ_U = −Φ′E = −4√2 on H⁺ although r_U = 0, so `δφ_H = η(0)φ_U = −4√2 η(0)`, constant in v. Found while deriving the transverse closed forms, before any run of
   record. The corrected closed forms, `δF_H = 2vη(0) − ξ′ − η′(0)`, `∂_Uδr_H = 16η(0)`, `∂_Uδφ_H = −4√2η′(0) + 8√2η(0)v`, and the invariant `∂_UỸ_H = ∂_Uδr_H + 2√2δφ_H = 0`
   are checked symbolically in D8 and against the solver in N6. P1's pass rule is unchanged. The design's hypothesis H3 (transverse derivatives are gauge dependent) holds;
   the invariant read for them is `∂_UỸ_H`.
2. **Checks added after the design:** D6b (the Y equation's potential against `bounce.Bg.Vhat`), D8 (pure gauge on H⁺, series), D9 (the horizon equations
   `∂_v∂_Uδr = −2δr_H`, `∂_v∂_Uδφ = −2δφ_H + 4√2 ∂_vδr_H`), N7 (D9 in the evolved solutions). Their mutations: D8 `d_gsign`; D9 `d_ned`; D6b `d_master`, `d_ned`; N7 `k_E`, `k_ned`.
   They came from the first development runs, which showed that c₂ = 0 for δφ pulses (below) and that the transverse derivative obeys an exact law.
3. **N2's rule as coded.** The design reads the form per class as the lowest degree whose residual falls ×4. The first draft of the check required c₂ ≠ 0 in every class; it failed on
   classes L and G, where c₂ = 0 to 1e-16 (transport: 4e-21). That draft was stricter than the design, not a loosened threshold. The run of record applies the design's rule: every class has
   a polynomial law of degree ≤ 1 (residual ×4, quadratic coefficient falling), the form is stated per class (linear when c₂ span > 1e-6 max|δr_H| and the constant fit is rejected by 10×, constant
   otherwise), and at least one class is linear.
4. **N0's finite-difference step.** The first development run used h = 2e-3 in U for the 5-point stencil and gave 1.4e-6 for the jets against the bar 1e-8. The jets were right: the stencil's
   truncation error falls ×16.0 per halving (5.5e-7, 3.4e-8, 2.1e-9, 1.3e-10 at h = 2e-3 … 2.5e-4). The run of record uses h_U = 2.5e-4 (h_v = 2e-3). The bars are unchanged.
5. **N7's scale.** The first draft divided the identity's error by max|∂_Uδr_H|. For class R that is truncation noise (error ratio 1.19, not falling). The scale is now the larger of
   max|∂_Uδr_H| and max|δr|/ΔU. The other classes' numbers did not change.
6. **Process count.** For about five seconds a fifth process ran (an exploratory `long` run started while four were busy). It was killed at once.
