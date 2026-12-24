# The linear throat response to #255's pulses at D = 5, B = 0.02 and 0.04, and D = 4 (#289)

Driver: [pulse_response.py](pulse_response.py) (imports `ellis_spectrum.py` (#272's `Evo`) and `dn.py` unchanged). Output of record: [pulse_response_output.txt](pulse_response_output.txt).
Raw output: negative-mass-raw `I289-negative-mass-sprite1` (README, `cache/` with the matched slice data, `logs/`, `logs/devmut/`).
Status words as in AGENTS.md: every number is *numerical evidence* unless marked *checked symbolically*. No sentence here says a result is new.
Units: throat radius a = 1, t the proper time of the static wormhole, 8πG = 1, n = D − 2.

## Design (written before the runs of record; copy in the raw folder as DESIGN.md)

**Order of work, stated honestly.** The derivation, the symbolic checks, the code, the planted cases, and one development pass of every stage (`logs/dev_*`, `logs/devmut/`) came first.
The development pass was read: it fixed the bars of NL-A and NL-N (a first window t in [4.5, 7] failed because the unstable mode amplifies the truncation error, and B = 0.1, 0.2 was too nonlinear), the estimator rule, and the effects of the mutations below.
The prediction of acceptance 2 (below) was formed from the structure before the sourced evolution was run; the development pass agreed with it (2.02), and no bar of an acceptance criterion was changed after it.
The runs of record are the same code, rerun after this section was saved (`~/out289/DESIGN.md`).

### What is evolved

The linear problem in #272's gauge and variable: Y(t, l) = δr − (r₀′/φ₀′) δφ_ghost (gauge invariant for the static background), Y_tt = D Y + S.

| piece | content | how it enters |
|---|---|---|
| ghost pulse A (first order) | Y = δr − (r₀′ r₀ⁿ / q) A g on the ray x⁻ = 0, with δr from the linearised Raychaudhuri constraint `δr'' = (φ₀ₛ²/n) δr + 2 r₀ φ₀ₛ A gₛ / n` (r(0) = 1, rₛ(0) = 0, f = 0, as `dn.ellis_rays`) | data only; no source (the cross term of the pulse with the background gradient) |
| normal pulse B (second order) | data Y = δ²r on the ray from `δr'' = (φ₀ₛ²/n) δr − (r₀/n) B² gₛ²`; the field χ = B g on the ray is a test field on the static wormhole, χ_tt = χ'' + n (r₀′/r₀) χ' | data plus the source `S = −2(n−1) G / r₀`, `G = M / (r₀ⁿ⁻¹ r₀′)`, `M′ = r₀ⁿ (χ_t² + χ_l²) / (2n)` (the stress symmetrised under l → −l) |
| what is dropped | A² g_s² (A*²/B² = 6.7e-4 at B = 0.02), the cross terms A B², B⁴, and the effect of the metric perturbation on χ | |

*Checked symbolically* (sympy, n = 2 and 3, `python3 pulse_response.py sym`, 12 checks): with L = Y′/r₀′ + G and N = L − nY/r₀ + c(t), E2 is Y_tt = DY − 2(n−1)G/r₀ for a time dependent G; E1tl is n (r₀′/r₀) G_t; E1tt + E1ll is (2n/r₀)(r₀′ G′ + (n−1) G/r₀) = (r₀ⁿ⁻¹ r₀′ G)′ · 2n/r₀ⁿ; and with G = M/(r₀ⁿ⁻¹ r₀′) and the M above, E1tl, E1tt and E1ll equal χ_t χ_l, χ_t², χ_l² once χ obeys its wave equation.
The integration "constant" of M is fixed by regularity at the throat (the even sector). The homogeneous solution of M is #272's translation mode. Only the even sector moves r_th at first order, so the evolution is the half line with Y even.

**Even sector from a one-sided family.** G is one sided (pulses on the + ray only). The solution is Y_even + Y_odd with Y(t, −t) = 0 on the left ray, so Y_even = Y_odd = ½ Y_ray on the right ray: the target is **half** the ray data (mutation `no_half` was dropped; the factor is tested through NL-A and NL-N). The stress is the mirror average, χ_even² + χ_odd².

**From null data to a slice, and what it costs.** The wedge solution depends only on the ray data, so the slice data are any data whose solution has the right values on the ray. They are found by an ingoing wave with the WKB amplitude (Y = r₀′ r₀^{n/2} u, χ = r₀^{-n/2} u), then a fixed-point iteration on the ray residual (Y(t, l = t) − target, t ≤ 20), to 1e-6 of the scale (the naive ingoing wave without the iteration misses the ray by 20 % at D = 5: `no_match`). The data outside the wedge carry a tail that is not a physical energy; the source in the wedge does not use it. The cost of the change is measured, not argued: PL-match (the cached data reproduce the ray to 2e-5 of the scale) and the comparison with the nonlinear solver below.

**The tuning.** #255's tuned member has no growing mode. The linear analogue, as in #272's code, is the removal of the growing component at every step (T1, the estimator of record). The removal is not unique with a source: T2 subtracts only the net growth Λ∞ e^{Wt} v (late-time subtraction; the early transient stays) and T3 is the exactly tuned member A = A_lin*, with Λ∞(A_lin*, B) = 0. T2 and T3 are reported, not gated. A_lin*/B² is a number of the linear theory; the nonlinear p*ₕ differs from it by its h² offset and O(B²) terms ("the linear projection and the nonlinear h-dependent tuning differ").

### Grids and readings

| item | declaration |
|---|---|
| linear grid | #272's `Evo`: staggered, RK4, dt = 0.4 h, h = 0.01 and 0.005, series are the Richardson combination; domain t + 40 |
| amplitudes | A = p*ₕ of #255 at h = 0.00354: 5.179191e-4 (B = 0.02), 1.662513e-3 (B = 0.04), D = 5; also h = 0.00707 (9.501365e-4, 2.092898e-3). D = 4, B = 0.02: #291's p*ₕ at h = 0.005, 5.6939539e-4 (0.01: 5.8719937e-4). Each number is checked against its file by the script |
| speed | v(t) = slope of a linear fit of Y(t, 0) over ±0.5 (#255's estimator, t for τ). Reading of record: #255's fit v = a + c e^{−k(t−6.5)} over t in [6.5, 12], a = ṙ∞, **if** it converges (k in [0.05, 5], se ≤ 25 % of a, a > 0); else the mean speed (Y(12) − Y(6.5))/5.5. Both are always printed |
| exponent | ln(v(0.04)/v(0.02))/ln 2 of the reading of record |
| D = 4 | rate × t = −d ln\|v\|/d ln t by the central difference of ln\|v\| over ±0.5 in t, at t = 10, 12, 15 |
| two h | the linear h = 0.01, 0.005 (their difference is a check, H-D5, H-D4); the nonlinear comparisons at h = 0.00707 and 0.00354 |

### Prediction of acceptance 2 (written before the sourced evolution was run)

The ghost part scales as A* = p*ₕ: 1.6625e-3/5.179e-4 = 3.210, an exponent 1.68 between B = 0.02 and 0.04. The normal part, data and source, scales as B²: ratio 4. If f is the ghost part's fraction of the speed at B = 0.02, the exponent is
**e = log₂(4 − 0.790 f)**: 1.68 for f = 1, 2.0 for f = 0, in [1.68, 2.0] when the two parts have one sign. For the exactly tuned A_lin*(B) ∝ B² it is exactly 2. To reach 2.24 (the bottom of the acceptance band) the parts would need f ≤ −0.92: the normal part larger than the total by a cancellation. So the linear response is predicted at exponent near 2 (declared bar for PRED-D5: 1.9 to 2.1), **not 2.8**, and acceptance 2 is predicted to fail. A miss is then a result; neither the window nor the source is changed to approach 2.8. #272's T6 (ṙ∞/E_net varies by a factor 5) says the same: a linear response has none of the |B|³ of #255's fit.

### Planted truth (same code path, written before the record)

| id | case | known answer | pass rule |
|---|---|---|---|
| PL-kick | #272's Gaussian kick (c = 3, w = 0.5), D = 5, through this driver | `ellis_spectrum_output.txt`: Y(t, 0) = 0.4088, 0.4687, 0.5258, 0.6077 at t = 8, 10, 12, 15 | relative 5e-4 |
| PL-ray-A, PL-ray-B | the linearised ray ODE against `dn.ellis_rays`' constraint solution (A = 1e-5; B = 0.01), D = 5 | the nonlinear data minus the background, with the gauge-invariant term | 2e-3 of max \|Y\|, s in [2, 60] |
| PL-static | the source of the static odd field χ = arctan l at D = 4 (χ′ = 1/r₀²) | S = −arctan l / (2 l √(1 + l²)) | 1e-3 and order in [1.7, 2.3] (h = 0.02, 0.01) |
| PL-match | the cached slice data against the half ray data, t ≤ 8 | the ray values | 2e-5 of the scale |
| PL-energy | a compact χ pulse, even and odd, t = 12 | energy ∫ r^n (χ_t² + χ_l²) conserved | 1e-3 |
| PL-tuned | the T2 series against a literal unprojected evolution of A_lin* y_A + y_N, t in [1, 8] | equal | 2e-3 |
| TUNE-D5, TUNE-D4 | A_lin*/B² of the linear problem against #255's p*ₕ/B² (Richardson in h, B² → 0 from B = 0.04, 0.1) and #291's (Richardson in h, B = 0.02) | the nonlinear tuned amplitude at small B | 2 % |
| NL-A | **small amplitude against `dn.py`**, ghost only, D = 5, A = ±2e-4, h = 0.00707107 and 0.00353553: the odd part of r_th(t) − 1 over 2A (`throat_locus.sweep`'s locus, no tuning) against the linear unprojected y_A, t in [4.0, 5.5] | equal to O(A²) (the odd part removes A²) | Richardson of the two h within 1 %, the finest h within 5 % and no worse than the coarse |
| NL-N | the same for the normal pulse alone, B = 0.02 and 0.04 extrapolated to B² → 0 from [r_th(B) − r_th(0)]/B² | y_N, the source and the second-order data | 5 % (Richardson), 10 % (finest) |

Cost of NL-A and NL-N, posted before they run: 5 `dn` runs per h and per check on one core, 3 to 10 s each at the t ≤ 9 triangle (measured in development); the first window in development was t in [4.5, 7] and failed (the unstable mode amplifies the h² error by e^{1.73 t}), so the window was set to [4.0, 5.5] and B to 0.02, 0.04 before the record.

### Acceptance criteria and controls

| id | rule | what must happen |
|---|---|---|
| ACC1-D5 | linear speed at B = 0.02 (reading of record) within 30 % of 2.1e-4 | can fail |
| ACC2-D5 | exponent between B = 0.02 and 0.04 within 20 % of 2.8 (2.24 to 3.36) | predicted to fail (above) |
| ACC4-D4 | D = 4, B = 0.02: rate × t within 0.1 of 2.13, 2.19, 2.29 at t = 10, 12, 15 | can fail |
| CTL-flip-source | S → −S (data unchanged): D = 5 must fail ACC1 and ACC2; D = 4 must fail ACC4 | the issue's control |
| flip relative | ghost part against normal part, reported (`--mutate=flip_relative` changes the sum of record) | reported |
| PRED-D5, H-D5, H-D4 | exponent in [1.9, 2.1]; the two linear h within 5 % (speed) and 0.05 (rate × t) | |

**Mutations** (`--mutate=NAME`), each effect computed in the development pass (`logs/devmut/`) and declared here before the runs of record:

| mutation | what it breaks | checks that fire in development |
|---|---|---|
| `coef_n` | (n−1) → n in the source | SYM-src_E1tl/E1tt/E1ll at n = 2 and 3 (6); PL-static, PL-match |
| `grad_sign` | sign of the (r₀′/φ₀′) A g term in the ray data | PL-ray-A, PL-match |
| `no_projection` | the growing mode kept | PL-kick |
| `no_match` | the ingoing WKB wave without the iteration | PL-match, PL-tuned |
| `t2_sign` | the sign of the late-time subtraction | PL-tuned |
| `flip_source` | S → −S in the sum of record and in NL-N | record: ACC1-D5, ACC2-D5, ACC4-D4; nonlin: NL-N |
| `flip_relative` | the normal part's sign against the ghost part's | record: ACC1-D5, ACC2-D5 |

The unmutated development record failed ACC2-D5 and ACC4-D4 and passed the rest; those two are results, not repaired.
