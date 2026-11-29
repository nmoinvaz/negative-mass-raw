# I180-rpi5: which (F_∞, C) the conical limit family realizes (Poincaré–Miranda on Theorem A's box, uniqueness, planted model, controls)

Machine rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores shared with other projects), nice 10, one process at a time, runs of record as
transient systemd units `nm-i180-*`. Issue https://github.com/nmoinvaz/negative-mass/issues/180 . Worktree
`~/Source/negative-mass-i180`, branch `wip/i180-conical-params` (from origin/main 40a0c5c), script `notes/warp/conical_params.py`.
Python 3.14.10, sympy 1.14.0, mpmath 1.3.0, numpy 2.5.4, scipy 1.18.1. This file is committed before the first run of record.

## 0. Order of events, stated plainly

1. I read the issue, `conical_attraction.md` and `.py` (#168: Theorems A, B, C, Lemmas 1-2, checks M1-M16), `conical_global.md`
   (#167) and the #183 grids.
2. **Exploration before any criterion existed** (`dev/explore/dev_E.py`, `dev_num.py`): sympy confirms the exact fixed-point form of
   the huge root's e = 1 - 2ax and the exact remainder E (below), and 2e5 random points show max |E|/u² = 0.57. So the bound K_E = 1
   below was chosen after seeing that the true maximum is 0.57. Nothing else was computed before these criteria were written.
3. The route (what is proved by hand and what the code certifies) is in §1. The checks, tolerances and controls are in §2-§4.
   Thresholds below are fixed here. Any change after the first run is listed in §7 with the reason.

## 1. The route

Variables as in #168: G = F, σ = η⁻², t = ln η, y = η³F′/F, ζ = y - 4, g = G², b = gσ, a² = σb, u = σ + b, ω = 2/y. The huge root of
the cubic P is w = -x, x = (1 - e)/(2a), ê = y²e, and (ln G)′ = σy, ζ′ = -2ζ + f(ζ, σ, g), f = -ζ²/2 + ê/2 - σy².

**New algebra (checked symbolically, `algebra`).** With κ, M, c from `cubic_params`, Q = ω² + 2c(1 - e) - c²:
(a) P(-x) = 0 iff (1-e)²(κ(1-e) - M) = 4a²Q; (b) κ - M = -(2σ + 2σ² - 6bσ) - (b - σ)ω; (c) E := e + 2σ + (b - σ)ω obeys
κE = 4a²(1 - Q/(1-e)²) - (b - σ)²ω; (d) f = -ζ²/2 - σy(2y + g - 1) + y²E/2; (e) z = ζ/σ obeys
z′ = -4(g + 7) - ζ(15 + g) - ζz/2 - 2ζ² + y²E/(2σ).

**Asymptotic phase.** c := lim (z - φ₁t), φ₁ = -4(G_∞² + 7). It exists on all of Theorem A's class:
c = η₀²ζ₀ + 4(G_∞² + 7)ln η₀ + ∫₀^∞ρ dτ, ρ = -4(g - g_∞) - ζ(15 + g) - ζz/2 - 2ζ² + y²E/(2σ), and every term of ρ has an
explicit integrable majorant from Theorem A (a)-(e) and |E| ≤ K_E u². #168's link (M10 + Theorem B): C = F_∞(F_∞² + 15 - c)/4.

**Theorem D (every pair).** For η₀ with σ₀(1 + F_∞²) ≤ 1/1000 take the box [G_a, G_b] × [-1/4, 1/4], G_a = F_∞(1 - 5σ₀/2),
G_b = F_∞(1 - 3σ₀/2). The map Φ(G₀, ζ₀) = (G_∞, c) is continuous. G_∞ < F_∞ on G₀ = G_a and > F_∞ on G₀ = G_b (Theorem A (e)).
c < c* on ζ₀ = -1/4 and c > c* on ζ₀ = +1/4 iff the two exact-rational inequalities of `certificate` hold. Then Poincaré–Miranda gives
a zero of Φ - (F_∞, c*), c* = F_∞² + 15 - 4C/F_∞. F_∞ < 0: the symmetry F -> -F.

**Theorem E (uniqueness, injective, open).** Two solutions of the class with the same (G_∞, c) coincide (contraction on the
difference for t large, with finite constants k₁, k₂ from analyticity and compactness; then ODE uniqueness). So Φ is injective on the
box, and by invariance of domain open on its interior.

**Assumed, not checked here:** Poincaré–Miranda and invariance of domain (cited); #168's Theorem A, Lemmas 1-2 and Theorem B
(the checks M1-M6, M10 are re-run as `deps`); N from #65/#80/#159; the existence of k₁, k₂ (not computed); `mp.iv` for ln η₀.

## 2. Checks, tolerances, planted cases (all fixed before the first run of record)

Planted first, through the same functions: the planted model is (ln G)′ = 4σ, ζ′ = -2ζ - 4σ(g + 7) (same Jordan coupling, G =
G_∞e^{-2σ} exactly). Its map is closed form: G_∞ = G₀e^{2σ₀}, c = η₀²ζ₀ + 4(g_∞ + 7)ln η₀ + 2g_∞·Ein(4σ₀), Ein(x) = γ + ln x + E1(x).

| check | what | pass criterion |
|---|---|---|
| `planted_map` | P1: the integrator (`integrate`, scipy DOP853, rtol 1e-13) on the planted model at 3 data vs the closed form | \|c - c_closed\| ≤ 1e-7 and \|G_∞/G_closed - 1\| ≤ 1e-11 |
| `planted_cert` | P2: `certificate` with the planted model's constants (lo = hi = 2, R = 8 g_hi σ₀) at 6 targets inside the window: certified, and the exact planted preimage lies in the box and reproduces (F_∞, c*) (integrator, same tolerances); at 3 targets with \|c*\| ≥ 2η₀²: not certified, and the exact preimage lies outside the box | all 9 verdicts as stated |
| `planted_neg` | P3: the plant ζ′ = -ζ - 4σ(g + 7) (rate 1, z grows like e^t): the Cauchy test of c (`limit_test`, \|c(t_end) - c(t_end - 3)\| ≤ 1e-6(1 + \|c\|)) must reject it, and accept the rate-2 plant | reject / accept |
| `algebra` | the five identities of §1, sympy, and E = O(2): the order-1 coefficient of E vanishes, the order-2 coefficient is -4σbω² - (b - σ)²ω; f_ζ(0,0,g) = 0, f_σ(0,0,g) = -4(g + 7) | exact |
| `symmetry` | N(-F, -F′, -F″; η) = N(F, F′, F″; η) with #167's printed a₃…a₀, and equal to #168's typed θ-form | exact |
| `E_bound` | \|E\| ≤ K_E u² for θ = σ/u ∈ [0,1], u ≤ 1/500, ω ∈ [4/9, 4/7], \|e\| ≤ 3.08u (from Lemma 2), K_E = 1; exact rational interval arithmetic (θ in 32 pieces, ω in 4, e/u in 4) | upper bound of every box ≤ K_E |
| `E_numeric` | 20000 random points: the Newton huge root vs the fixed-point e to 1e-13; E from the formula vs e + 2σ + (b - σ)ω to 1e-5 u²; sup \|E\|/u² ≤ K_E; \|e\| ≤ 3.08u; at u ≤ 1e-4 \|E/u² - E₂/u²\| ≤ 1e-2 | all |
| `remainder` | I_true = c - η₀²ζ₀ - 4(g_∞ + 7)ln η₀ from the integrator at 8 data (η₀ = 45, 60, 100, 300; ζ₀ = ±1/4, 1/5, 0; G₀ = 0.5 … 1.5) vs the bound R(η₀, G₀, \|ζ₀\|) | \|I_true\| ≤ R at all 8; the ratio \|I_true\|/R is printed |
| `link_m11` | the integrator at M11's data (G₀ = 1, ζ₀ = 1/5, η₀ = 45) gives F_∞ and c; C = F_∞(F_∞² + 15 - c)/4; compared with the values printed in `conical_attraction_output.txt` (M11, a different integrator and a series fit at η = 1000) | \|F_∞ - 1.00101194680117415\| ≤ 1e-9, \|C + 123.013983339\| ≤ 1e-5 |
| `certificate` | `certificate` (exact rationals, ln η₀ by `mp.iv`) on M11's pair at η₀ = 45: certified, and (1, 1/5) lies in its box | yes |
| `eta_table` | η_R for every pair F_∞ ∈ #167/#183's \|F_∞\| values × C ∈ #183's 35 values with \|C\| ≤ 1e8\|F_∞\| (F_∞ > 0, the rest by symmetry): first integer η₀ (geometric search, then bisection) at which `certificate` holds, and the certificate also holds at 1.5η_R and 2η_R | every pair certified at some η₀ ≤ 1e8, the two re-checks hold; counts at η₀ = 200 and 1000 are printed |
| `realize` | 5 targets (F_∞, C): at η_R the 2-D Newton on Φ (the integrator) finds (G₀, ζ₀), with \|G_∞ - F_∞\| ≤ 1e-9 F_∞, \|c - c*\| ≤ 1e-6; the solution lies in the certificate's box | all 5 |
| `direct_n` | for 2 of the 5: the state (F, F′, F″) at η₀ from (G₀, ζ₀), integrated as N = 0 directly (mpmath odefun, 30 digits, Newton on F″ of the a-form, started at the huge root of P) to η = 100, vs the series (`solve_series`, m = 4) at the integrator's own (G_∞, C) | \|ΔF\| ≤ 1e-10 (a shift ΔC = 0.01 moves F(100) by 1e-10; the truncation of the series at 100 is 2.4e-13) |
| `f_shape` | f from the original form (-ζ²/2 + ê/2 - σy², e as a series in the scale ε of (σ, b) to order 2): f(0,0,g) = 0, f_ζ(0,0,g) = 0, f_σ(0,0,g) = -4(g + 7), ∂f/∂g = O(σ) | exact |
| `jacobian` | finite-difference Jacobian of Φ on a 5 × 5 grid of the box at η₀ = 100, F_∞ = 1: det/η₀² in [0.8, 1.3] (evidence of injectivity, not the proof) | all 25 |
| `deps` | #168's checks `n_identity,shape,ehat,theorem_a,reduction,expansion_link` run as subprocesses | exit 0, 6 of 6 |

Error bars: the integrator's accuracy is stated as the spread between rtol 1e-12 and 1e-13 runs (an estimator range, not a bound);
R, K_E and the certificate are rigorous given the assumed facts of §1.

## 3. Controls (each `--mutate=NAME` must make its target checks fail, and no others)

Targets are declared after the development run (§7). Intended effects:

| name | change |
|---|---|
| `E-sign` | E typed with -(b - σ)ω in the identity |
| `KE-half` | K_E = 1/2 (below the true maximum 0.57) |
| `phi1-6` | φ₁ = -4(g + 6) in the extraction of c |
| `link-15` | C = F_∞(F_∞² + 14 - c)/4 |
| `R-drop3` | the ζz/2 term left out of R |
| `faces-swap` | the two face inequalities exchanged |
| `Gb-low` | G_b = F_∞(1 - 2σ₀) |
| `box-shift` | the box of `realize` shifted to G_a/(1 + 2σ₀), G_b/(1 + 2σ₀) |
| `f-zeta` | f typed with an extra +ζ/10 |
| `jac-nozeta` | Φ's c without the η₀²ζ₀ term |
| `plant-E1` | the planted closed form with E1(2σ₀) in place of E1(4σ₀) |
| `plant-neg-accept` | the negative plant given rate 2 |

## 4. Launch plan

Dev runs: `dev/` here, each `--only=<check>` and each `--mutate=` with `--no-controls`. The run of record (`run_01`): detached
`systemd-run --user --unit=nm-i180-run01 nice -n 10 python3 notes/warp/conical_params.py --logdir=<this folder>/logs`, which runs all
checks then all controls as subprocesses, one at a time. Estimated 10-20 minutes.

## 5. Shared machinery

`Iv`, `exp_upper`, `cubic_params`, `solve_series` and `N_TH` are imported from `conical_attraction.py` (#168). `direct_n` shares N
with #168 (the a-form of #167 equals #168's θ-form: `symmetry`) but none of the reduced system, the fixed-point e or the link. The
reduced-system integrator shares P, κ, M, c, ω with #168.

## 6. Order of the posts

Start comment posted. Progress post after run_01's checks, closing comment after the controls.

## 7. Amendments

(none yet)
