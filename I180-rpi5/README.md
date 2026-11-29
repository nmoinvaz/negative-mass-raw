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

Targets are the checks that failed in the development run of each mutation (§7, A11-A12), declared in `MUTATIONS` of the script before the
run of record. A mutation of code that several checks share (the certificate, the integrator's phase) has several targets.
The first development batch crashed on four mutations (an unhandled `None` in `eta_table`, a singular matrix in `newton_solve`); the
logs of that batch are kept as `dev/ctl/<name>.crash1.log`, and the script now records a raised exception as a failed check.

| name | change | target checks (observed in the development run, `dev/ctl/<name>.log`) |
|---|---|---|
| `E-sign` | E typed with -(b - sigma) omega | algebra, E_numeric |
| `KE-half` | K_E = 1/2 in place of 1 | E_bound, E_numeric |
| `phi1-6` | phi_1 = -4 (g + 6) in the extraction of c | planted_map, planted_cert, planted_neg, remainder, link_m11, direct_n |
| `link-15` | C = F (F^2 + 14 - c)/4 | link_m11, direct_n |
| `R-drop3` | R without the zeta z/2 term | remainder |
| `faces-swap` | the two c-face inequalities exchanged | planted_cert, certificate, eta_table, suff, realize |
| `Gb-low` | G_b = F_inf (1 - 2 sigma_0) in place of (1 - 3 sigma_0/2) | planted_cert, certificate, eta_table, suff, realize |
| `box-shift` | the box of realize shifted by 1/(1 + 2 sigma_0) | realize |
| `c-nozeta` | the face values without the eta_0^2/4 term | planted_cert, certificate, eta_table, suff, realize |
| `f-zeta` | f typed with an extra zeta/10 | f_shape |
| `int-zeta` | the integrator's f with an extra zeta/10 | remainder, link_m11, direct_n, jacobian |
| `phi-noz` | the integrator starts at z_0 = 0 whatever zeta_0 | planted_map, planted_cert, remainder, link_m11, realize, direct_n, jacobian |
| `plant-E1` | the planted closed form with E1(2 sigma_0) in place of E1(4 sigma_0) | planted_map, planted_cert |
| `plant-const` | the planted certificate with G_inf in [G_0 e^{sigma_0}, G_0 e^{sigma_0}] | planted_cert |
| `plant-neg-accept` | the rate-1 plant integrated with rate 2 | planted_neg |
| `a-form-typo` | a_2 of the a-form with an extra F F' eta | symmetry, direct_n |
| `deps-mut` | #168's theorem_a run with --mutate=A-u0 | deps |
| `K1-low` | K_1(f) = 1/2 + f^2/10 | suff |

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

Before the first development run of the full script, the first draft of `conical_params.py` was written (it differs from §2 in the
items below). Each change is listed with its reason. None was made after seeing a check fail on real data.

| id | change | reason |
|---|---|---|
| A1 | `link_m11` tolerances \|ΔF_∞\| ≤ 1e-12, \|ΔC\| ≤ 1e-8 (§2 said 1e-9, 1e-5) | the exploration run gave 4e-17 and 2e-10 (the dev run of the script 0 and 1.7e-10); the §2 values left 3 to 5 orders of room |
| A2 | ln η₀ bounds are an exact-rational atanh series on integers (`ln_bounds`), no `mp.iv` | removes an assumed fact; `certificate` is now pure `Fraction` arithmetic |
| A3 | `planted_cert`: targets from the closed form, Newton on the integrator (started away from the exact preimage) finds the preimage, in the box | the exact preimage reproducing itself is not a test of the certificate |
| A4 | `E_numeric`: 1500 points at 40 digits with tolerances 1e-25 u, 1e-20 u², 1e-3 (§2 said 2e4 points, 1e-13, 1e-5, 1e-2) | mpmath at 40 digits is affordable and the tolerances are then limited by the identity, not by roundoff |
| A5 | `algebra` has eight identities A1-A8 (the fixed-point form, κ - M, κE, (1-e)² - Q, the θ-form, the first order of e, f, z′); f_ζ, f_σ moved to `f_shape` (implicit function in sympy) | the first order of e is the statement that E = O(2) |
| A6 | `direct_n`: float64 RK4 in ln η (h = 1e-3) from η₀ to 200, F″ by Newton on #167's printed a-form, tolerance 1e-13 on F(200) and 1e-10 on the start residual (§2 said mpmath odefun, η = 100, 1e-10) | dev run: differences 2.7e-15 and 4.1e-15; the tolerance is set above them by a factor 25 and the control `link-15` moves F(200) by orders more |
| A7 | `realize`: Newton tolerance \|G_∞ - F_∞\| ≤ 1e-14 F_∞, \|c - c*\| ≤ 1e-9(1 + \|c*\|); a second start must give the same solution; 12 face signs per target are tested on the integrator (§2 said 1e-9, 1e-6) | uniqueness and the face signs are what Theorems D and E need |
| A8 | `eta_table`: 28 values of F_∞ × the 35 values of C of #183 (0, ±{1, 3, 10, … 1e8}); no scaling of C by F_∞ | simpler; the grid is a superset of what §2 described |
| A9 | `planted_map` at 4 data (§2: 3) | one more η₀ |
| A10 | new check `suff` (the closed-form η_* of the note is sufficient: R ≤ 0.0225η² + K₁(f) for η² ≥ 2000(1 + f²), and `certificate` holds at η_*, 2η_*, 10η_* on the grid and at 300 random pairs) | the hand proof of "every pair" uses η_*, the table only η_R |
| A11 | new controls `K1-low`, `c-nozeta`, `int-zeta`, `phi-noz`, `plant-const`, `a-form-typo`, `deps-mut`; `jac-nozeta` removed (replaced by `c-nozeta` for the certificate and `phi-noz` for the integrator) | each new constant or code path needs a control that can fail |

| A12 | a raised exception inside a check is recorded as that check failing; `newton_solve` returns "not converged" on a singular Jacobian; `eta_table` prints `none` for a pair that never certifies | the first development batch crashed on `faces-swap`, `Gb-low`, `c-nozeta` (None in the table printout) and `phi-noz` (singular matrix); a control must fail a check, not end the run |

Superseded wording above this section: every mention of `mp.iv` for ln η₀ (§1, §2 `certificate` row, §5) is replaced by A2; the data list of
the §2 `remainder` row is replaced by the eight data of `c_remainder` in the script.

Targets of the controls are declared in the script after the development run of each (see `dev/ctl_*.log` and the final table of the
note); they are the checks whose result the mutated line enters. `phi1-6`, `int-zeta` and `phi-noz` change the integrator's phase,
which every numeric check shares, so their target lists are long by design.

## 8. Run of record

Script `notes/warp/conical_params.py`, branch `wip/i180-conical-params`, commit d95d81d, sha256
`0a12853e12f4a142ca34c1cb753bd4d0bb9390b53e5364c3525d2af0bfd051be`; `conical_attraction.py` sha256
`b37fa7529a80402ab805e968a81c7e0edfab6e6fc63dedf176565b8431092b31`. Launched as systemd user unit `nm-i180-run01`
(`nice -n 10`, `OMP_NUM_THREADS=1`), `--logdir=I180-rpi5/logs`. The script is not edited between the freeze and the end of the run.
