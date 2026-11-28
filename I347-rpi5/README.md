# I347-rpi5: independent rederivation of #172's closure obstruction (own Ricci tensor, null pair, Frobenius coefficients)

Machine rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores shared with other projects), one process at a time, nice 10, long
runs as transient systemd units `nm-i347-*`. Issue https://github.com/nmoinvaz/negative-mass/issues/347 . Worktree
`~/Source/negative-mass-i347`, branch `wip/i347-closure-ind`, script `notes/warp/conical_closure_ind.py` (frozen at
f42ff1e before the runs of record). Python 3.14.10, sympy 1.14.0, mpmath 1.3.0.

## 0. Order of events, stated plainly

1. I read the issue and the notes the task names (`conical_closure.md`, `conical_limit.md`, `det_classify.md` Setup and
   sections 1 to 3, `bessel_closure.md` through section 6, `two_scalars.md` Setup). I did not open `conical_closure.py`
   or `conical_closure_output.txt`, and never ran them.
2. I wrote the code and ran it in development (`dev/`). **The series result came out as the issue states before this
   README existed** (`dev/dev_run01.log`: 11 of 11 checks pass). The criteria below are the issue's three, plus checks
   I added; none was written after seeing a number that it is compared with, except the corrections listed in section 7.
3. Development runs of every control (`dev/ctl_dev1/`, `dev/ctl_dev2/`) computed the declared effects of section 5. Three
   controls were silent in `ctl_dev1` and were rewritten (section 7).
4. This README is committed to negative-mass-raw before the first run of record. Then: run_01 (planted checks), the post
   of its result, the post "criteria declared", run_02 (all checks, then all controls).

## 1. What is computed

Metric ds² = −dt² + (dx + u dt)² + dρ² + ρ²dφ², u(x, ρ) static, coordinates (t, x, ρ). Where det R₃ = 0, R(ξ, ξ) =
k(ξ)m(ξ)/2, with k, m fixed by R up to k → λk, m → m/λ and a swap (#162). Normalized by k_ρ = m_ρ = u_ρ (#162's
normalization), O₊ and O₋ are the coefficients of dt ∧ dx ∧ dρ in k ∧ dk and m ∧ dm. Closure needs both to vanish (#162 §1).

Own code (all in `conical_closure_ind.py`):

- **Ricci tensor.** Christoffel symbols and R_bd = ∂_aΓ^a_bd − ∂_dΓ^a_ba + Γ^a_aeΓ^e_bd − Γ^a_deΓ^e_ba of the 4D metric
  with an undefined u(x, ρ) (sympy), then the jets of u as symbols.
- **Null pair, by a quadratic and not by a Schur complement.** The null cone of R is two planes through the kernel. Its
  trace on t = 0 is the pair of lines l = (0, 1, s) with R_xx + 2R_xρ s + R_ρρ s² = 0, two roots of a quadratic. For l in
  ker k, Rl = (k m(l) + m k(l))/4 is proportional to k, so k = Rl, scaled to k_ρ = u_ρ. The same for m with the other root.
  On the series the dominant root is taken from s = (−R_xρ − √Δ)/R_ρρ, Δ = R_xρ² − R_xxR_ρρ, and the other from s₁s₂ =
  R_xx/R_ρρ, so that no cancellation is lost.
- **Frobenius coefficient.** O = k·curl k = k_t(∂_xk_ρ − ∂_ρk_x) + k_x∂_ρk_t − k_ρ∂_xk_t for a covector independent of t.
- **Series.** u = F(x/ρ) is homogeneous: R_ab ~ ρ⁻², k_a ~ ρ⁻¹, so everything is evaluated at ρ = 1, x = η with ∂_xf = f′ and
  ∂_ρf = −f − ηf′. Truncated Laurent series in ν = 1/η whose coefficients are polynomials in T = ln η over Q(F, C, B)
  (F = F_∞, C = a₄,₀, B = a₄,₁ when free): class `Ser`, own product, inverse, square root (perfect-square test on the
  leading coefficient, positive branch) and d/dη, with the first unknown order tracked through every operation.
- **Direct path** (`direct`, `homog`, `planted_*`): sympy differentiation in (x, ρ) of explicit functions, evaluated
  at 100 digits. It uses neither `Ser` nor the ρ = 1 reduction.

Off shell the pair of this route is the pair of #172's Schur route: both drop the same defect D/(hS₁₁) of the tt entry
(l has no t component, so Rl does not contain R_tt). That is a by-hand statement; the check that fits it is
`truncation` (the free-a₄,₁ run gives O₊ = 16(B − 5F³ − 7F)ν⁴ and O₋ = 64Fν⁴, the values printed in #172 §4, which this
script reaches without having used them) and `direct`.

## 2. Shared with #172, and not shared

Shared (inputs): the metric; the normalization of k, m and the closure ⟹ Frobenius step (#162 §1); the reduction to
u = F(x/ρ) with det R₃ = 0 (#80); **#159's series** F = F_∞ + Σ aₙ,ⱼ νⁿ Tʲ through n = 8, typed in the script from
`conical_limit.md` §3 and the printed n = 8 lines of `conical_limit_output.txt` (`SERIES159`); sympy and mpmath.
Typed comparison targets, never inputs: R₃ of `det_classify.md` Setup, the printed frame entries `P, Q, Z, Y, h` and the
θ-form A₀, A₁, A₂ of N, the table of #162 (5 exact jets, both ε) and the table of #172 (O± through ν⁸).

Not shared: the Ricci code, the factorization, the Frobenius coefficient code, the series arithmetic and the numerics.
A defect in a shared input would pass: #159's series is tested here only by `series_resid` (my own det R₃ vanishes on it
through ν¹⁴, and a₂,₀, a₄,₁, a₄,₀ or a₆,₀, a₈,₃ moved by 1 shows at ν⁸, ν¹⁰, ν¹², ν¹², ν¹⁴).

## 3. Planted cases (run first, through the same functions)

- `planted_pairs`: R = (k m + m k)/4 of explicit pairs, run through `pencil_sym` and `frob_xy`. Closed pairs
  k = e^−χ d(t + x + ρ), m = e^χ d(t − x + ρ²/2), χ = 2x + ρ³/3, and k = e^−χ d(t + xρ), m = e^χ d(t + ρ − x²/2), χ = xρ:
  must give (O₊, O₋) = (0, 0). Non-integrable pairs (d(x − t) + x dρ, d(x − t) − x dρ) and (e^x(−1, 1, xρ), ρ(−1, 1, −xρ)):
  must give the values of direct differentiation of k and m, scaled by (N/k_ρ)², nonzero, and for the first the hand value
  (−(N/x)², +(N/x)²). R must be rebuilt from the recovered pair. Two points each.
- `planted_bessel`: u = c x + g(ρ) with g″ + g′/ρ = ε(g′² + 2c²), through the same functions: det R₃ = 0, Δ = g′²(g′² + 2c²)/4,
  O₊ + O₋ = 2g′(g′² + 4c²) exactly (symbolic), {O₊, O₋} = {O_k, O_m} of #162 in closed form, and the 5 exact jets of
  #162's table for ε = ±1.

## 4. Criteria (each can fail; written before the runs of record)

| check | passes iff |
|---|---|
| `ricci` | R(φ,·) = 0; no third derivative and no undefined function in R; symmetric; frame block (e₀ = ∂_t − u∂_x, e₁, e₂) equals [[P−h, Q, Z], [Q, −P−h, Y], [Z, Y, h]] of `det_classify.md` identically |
| `conical` | chain-rule jets of F(x/ρ) = sympy differentiation at 4 exact points for 2 functions (to 1e-25); ρ²R₃ = the printed P, Q, Z, Y, h; 8 det R₃ = A₀ + ν²A₁ + ν⁴A₂ identically |
| `planted_pairs` | section 3; zero means below 1e-12, "same" means within 1e-9 relative at 30 digits, rebuilt R within 1e-20 |
| `planted_bessel` | section 3; all identities exact, jets exact |
| `homog` | ρ³O of full (x, ρ) differentiation = the ρ = 1 formula, to 1e-30 relative, at 4 points, 2 functions, both roots |
| `series_resid` | det R₃ and N (typed) have no nonzero coefficient below ν¹⁵ on the K = 8 series; a₂,₀, a₄,₁, a₄,₀, a₆,₀, a₈,₃ each moved by 1 makes det R₃ first nonzero at ν⁸, ν¹⁰, ν¹², ν¹², ν¹⁴ |
| `series_pair` | Δ = 16F⁴ν⁶ + … with √Δ = 4F²ν³ + … (a square, so the roots are real for every real F ≠ 0); k_x/k_ρ ~ ν⁻¹ for k₊ and ν for k₋; R_ab − (k₊_a k₋_b + k₋_a k₊_b)/4 has no known nonzero coefficient in all six entries, known through ν⁸ at least |
| `obstruction` (**the issue's criterion 2**) | ρ³O₊ = −64F³ν⁴ + …, ρ³O₋ = 64Fν⁴ + …, no C; ρ⁶O₊O₋ = −4096F⁴ν⁸ exactly (no C, no T), ν⁹ and ν¹¹ coefficients 0, ν¹⁰ coefficient of T-degree 1 containing C, known through ν¹²; O₊ + O₋ real zeros {−1, 0, 1}, O₊ − O₋ real zeros {0} |
| `compare172` | ρ³O± equal, as polynomials in F, C, T, to the table of `conical_closure.md` §3 at ν⁴, ν⁶, ν⁸ |
| `truncation` | K = 4, 6 equal K = 8 wherever both are known; K = 4 with a₄,₁ = B free gives ρ³O₋ = 64Fν⁴, ρ³O₊ = 16(B − 5F³ − 7F)ν⁴, product 1024F(B − 5F³ − 7F)ν⁸ |
| `direct` | on the K = 6 explicit function at F = 3/2, C = −5/7: remainder ratio r(1e−5)/r(1e−2) < 10^(−3(prec−1))/10 for O₊ and O₋ (prec the first unknown order); at ν = 1e−12 and a₄,₁ = B ∈ {F(F²+7), F(F²+8), 5F³+7F}: ρ³O₊/ν⁴ = 16(B − 5F³ − 7F), ρ³O₋/ν⁴ = 64F (1e−9 relative) and det R₃/ν¹⁰ = 64F³(B − F(F²+7)) (1e−9 absolute floor); for B = 5F³+7F the quantity \|O₊/ν⁴\| falls by a factor below 1e−3 from ν = 1e−3 to 1e−6 |

The issue's criteria: (1) planted Bessel and closed pair: `planted_bessel`, `planted_pairs`; (2) `obstruction`; (3) the a₄,₁
mutations, section 5.

## 5. Mutations and their computed effects

`--mutate=NAME` makes the run fail exactly on the declared checks (computed in `dev/ctl_dev1`, and for the three rewritten
ones in `dev/ctl_dev2`). The control fires iff the set of failed checks equals the declared one.

| mutation | what it changes | checks that fail |
|---|---|---|
| `ric-typed-y` | typed Y of det_classify with the sign of u_x u_ρ flipped | `ricci` |
| `ric-gamma` | own Ricci: sign of the last ΓΓ term flipped | `ricci, conical, planted_bessel, series_resid, series_pair, obstruction, compare172, truncation, direct` |
| `jets-urr` | u_ρρ = (2ηF′ − η²F″)/ρ² | `conical, homog, series_resid, series_pair, obstruction, compare172, truncation, direct` |
| `typed-a1` | typed A₁ with 5p⁶ for 4p⁶ | `conical` |
| `plant-pass` | closed pair closed-2 with a non-integrable m | `planted_pairs` |
| `plant-fail` | nonint-1 replaced by a closed pair | `planted_pairs` |
| `bes-sum` | expects 2g′(g′² + 2c²) | `planted_bessel` |
| `bes-ode` | ODE with −ε | `planted_bessel` |
| `frob-rho` | ∂_ρf = −f − f′ (η dropped) | `homog, obstruction, compare172, truncation, direct` |
| `pair-vieta` | s₂ = s₁R_xx/R_ρρ in place of the quotient | `series_pair, obstruction, compare172, truncation, direct` |
| `ser-a2` | a₂,₀ = −F | `series_resid, series_pair, obstruction, compare172, truncation, direct` |
| `b41-plus` | a₄,₁ = F(F² + 8) | `series_resid, series_pair, obstruction, compare172` (and `b41_effect` passes) |
| `b41-kill` | a₄,₁ = 5F³ + 7F | `series_resid, series_pair, obstruction, compare172` (and `b41_effect` passes) |
| `obs-sign` | expects +64F³, −64F | `obstruction` |
| `cmp-sign` | typed ν⁶ O₋ of #172 negated | `compare172` |
| `trunc-coef` | expects 16(B − 5F³ − 6F) | `truncation` |
| `dir-norm` | direct path normalized by 2u_ρ | `direct` |

`ric-gamma`, `jets-urr`, `frob-rho`, `pair-vieta` and `ser-a2` change code that every series check shares, so they fail
several checks; `homog` and `direct` are the two that do not share the ρ = 1 reduction with `Ser`. `frob-rho` first
dropped the term −f of ∂_ρf; that is silent because k_t(+k_x) + k_x(−k_t) = 0 in O for any multiple of f (section 7).

**The a₄,₁ mutations, predicted before the mutated runs** (the formulas are coded in `b41_effect`; the numbers were
computed by the `direct` check of `dev/dev_run01.log` at F = 3/2, which differentiates an explicit function and does not use
`Ser`). With B = a₄,₁ and the series otherwise as typed:

| quantity | B = F(F²+7) (the series) | B = F(F²+8) (`b41-plus`) | B = 5F³+7F (`b41-kill`) |
|---|---|---|---|
| ρ³O₊/ν⁴ → 16(B − 5F³ − 7F) | −64F³ (−216) | 16F(1 − 4F²) (−192) | 0 |
| ρ³O₋/ν⁴ → 64F | 96 | 96 | 96 |
| ρ⁶O₊O₋/ν⁸ → 1024F(B − 5F³ − 7F) | −4096F⁴ (−20736) | 1024F²(1 − 4F²) (−18432) | 0, so the order rises to ν¹⁰ |
| det R₃/ν¹⁰ → 64F³(B − F(F²+7)) | 0 | 64F⁴ (324) | 256F⁶ (2916) |

So `b41-plus` changes the coefficient of η⁻⁸ and keeps the order; `b41-kill` removes the η⁻⁸ term and the product starts at η⁻¹⁰.
In `b41_effect` the series result has to equal these.

## 6. Runs of record

`run_controls.sh OUTDIR [NAMES]` ran the development controls. Records: `logs/run_01.log` (planted checks, `--only=ricci,conical,
planted_pairs,planted_bessel,homog`), `logs/run_02.log` (all 11 checks, then all 17 controls; its stdout is
`notes/warp/conical_closure_ind_output.txt`), every control's log in `logs/ctl_02/`. Logs are never overwritten; a rerun gets
a new number. Exit codes are in `logs/*.rc`.

## 7. Corrections made in development, before this README

- `series_resid`: I first coded the sensitivity order of a₄,₀ as ν¹⁰. C = a₄,₀ is free and a₆,₀ is tied to it, so moving
  a₄,₀ alone shows at ν¹². Corrected.
- `series_pair`: the first floor on the known order of the reconstruction residual was ν¹¹, chosen without computing the
  orders; the entries are known through ν⁸ (tt, tx) up to ν¹⁰ (xx, ρρ). The floor is now "every entry verified through ν⁸".
- `obstruction`: `sp.solve` returned complex roots of −64F(F² + 1); the zero set is now taken over the reals.
- `direct`: the first version also ran K = 8 (the symbolic build takes 93 s) and used ν = 1e−7, where the corrections
  ν²T⁶ of the truncated function exceeded my 1e−8 absolute floor at the zero target det R₃/ν¹⁰ for B = F(F²+7). It now
  runs K = 6 only and ν = 1e−12.
- Three controls were silent in `ctl_dev1`: `frob-rho` (inert, section 5), `plant-pass` and `plant-fail` (the planted check
  compared the pencil result with direct derivatives of the already mutated pair, so it agreed). The planted check now asserts
  zero for closed pairs and a nonzero value (and the hand value for nonint-1) for the others.
