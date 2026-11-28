# I181-rpi5: two products with a constant-coefficient x-side, complex exponents and the double root

Machine rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores shared), one process, one thread, nice 10. Issue
https://github.com/nmoinvaz/negative-mass/issues/181 . Worktree `~/Source/negative-mass-i181`, branch
`wip/i181-two-product-cc`. sympy 1.14.0, mpmath 1.3.0, Singular 4.4.1 (an independent confirmation of unit ideals, check C11).
Script `notes/warp/sum_products_cc.py`, its stdout `notes/warp/sum_products_cc_output.txt`, note `notes/warp/sum_products_cc.md`.
Imported read-only: `sum_products.py` (E = 8D, 376 terms, the jet symbols, `blocks`, `D_of`, `zero`, `XEXP_Q`, `bessel_R`) and
`det_classify.py` (`E_add_poly`, a comparison target only).

**Order of events, stated plainly.** Development runs 1 and 2 (`dev/`, probes `dev1.py` … `dev5.py`) came before this README
was pushed. They found the structure below (the top coefficients, the unit ideals, the planar plant) and the mutation effects
of §6. The criteria of §5 are coded exactly as worded; the script is frozen before the runs of record at `5837cc4` (`wip/i181-two-product-cc`).

## 1. Setting

I ⊂ ℝ and J ⊂ (0, ∞) open intervals, u = X₁(x)R₁(ρ) + X₂(x)R₂(ρ) + v, v real, D = det R₃ = 0 as in #169 (E = 8D). The x-side
has constant coefficients: X″ = βX′ + αX with α, β constants. By #169 Theorem E the roots real and distinct are decided. Here:

- **(C)** complex roots a ± ib, b ≠ 0: (X₁, X₂) = (e^{ax}cos bx, e^{ax}sin bx), a ≠ 0, and the trigonometric case a = 0.
- **(D)** the double root k: (e^{kx}, xe^{kx}), k ≠ 0 and k = 0 (the pair (1, x)).

E is invariant under (X, R) → (XT, RT⁻ᵀ), so any basis may be used. W_x ≠ 0 holds in every case; W_ρ ≠ 0 is the hypothesis.

## 2. Method

E is a polynomial of degree 6 in the jets of u, so on an x-side of exponentials it is a finite sum Σ c_{ij}(ρ) z₁ⁱ z₂ʲ
(z_i = e^{k_i x}), and on the double root a finite sum Σ c_{nm}(ρ) zⁿ xᵐ. Exponentials with distinct exponents (times
powers of x) are independent on an interval, so each class coefficient vanishes. The coefficient of z₁ⁱ z₂ʲ has degree i in
(a₀, a₁, a₂) = (R̃₁, R̃₁′, R̃₁″ + R̃₁′/ρ) and degree j in the b-jets of R̃₂, and degree ≤ 6 − i − j in v.

- **(C), a ≠ 0.** (X̃₁, X̃₂) = (e^{k₁x}, e^{k₂x}), k₁ = a + ib, k₂ = k̄₁, R̃₁ = (P − iQ)/2, R̃₂ = R̃₁‾ for u = e^{ax}(P cos bx +
  Q sin bx) + v. The frequency of z₁ⁱ z₂ʲ is (i + j)a + i(i − j)b, so all monomials have distinct frequencies. The class (6, 0)
  gives c₆₀ = a₁²(a₁² + 4k₁²a₀²)(a₁² + 5k₁²a₀²) = 0, the five **branches** R̃₁′ = λR̃₁, λ ∈ {0, ±2ik₁, ±i√5k₁}
  (the product of six continuous factors vanishes; one factor vanishes on a subinterval). λ = 0: R̃₁, R̃₂ constants, W_ρ = 0.
  λ ≠ 0: R̃₁ = c e^{λρ} (c ≠ 0, else W_ρ = 0), and the classes (i, 0), i = 3..6, which involve R̃₁ and v only, are
  (c e^{λρ})ⁱ times a polynomial in ι = 1/ρ whose coefficients must all vanish: the unit ideal in ℚ[t, λ, k₁, v] with λ² =
  −4k₁² or −5k₁² and t λ k₁ − 1. The ι² coefficient of the class (4, 0) is −λ⁴ (the −u_ρ⁴ of #169 Theorem K).
- **(C), a = 0.** Classes merge by i − j, the class 6 is still (6, 0) alone, c₆₀ = 0 gives the same branches, and
  λ ∈ {0, ±2b, ±√5b} are real, so (P, Q) ∝ e^{λρ} and W_ρ = −4 Im(λ)|c|² e^{2Re(λ)ρ} = 0.
- **(D), k ≠ 0.** The class z⁶x⁶ is b₁²(b₁² + 4k²b₀²)(b₁² + 5k²b₀²), a sum of nonnegative terms with real k, b, so b₁ ≡ 0, R₂ = c, and
  W_ρ = −cR₁′ ≠ 0 gives c ≠ 0, a₁ ≠ 0 pointwise. The class z⁶x⁴ is then 20a₁²c⁴k⁴ ≠ 0. No shrinking is needed.
- **(D), k = 0.** E is a polynomial in x of degree 6 with x⁶ coefficient b₁⁶, so R₂ = c constant, and E = a₁²((a₁² + 2c²)² − a₂²)
  = 4a₁² E_add(cx + v, c, 0, a₀, a₁, a₂): the additive family of #80, 1 ∈ V_R, the excluded form (N3) of #169. Its closure is
  decided in #162 (`bessel_closure.py`, the ODE g″ + g′/ρ = ε(g′² + 2c²) is the one found here).

By hand (not in the script): the independence of the exponential classes, the shrinking to a subinterval on which one branch
factor vanishes, the integration of R̃₁′ = λR̃₁, the sign argument for real b₁, the Wronskian of the real pair.

## 3. Branches to decide, as the task names them

| x-side | branch | decided by |
|---|---|---|
| complex, a ≠ 0 | R̃₁′ = 0 | W_ρ = 0 |
| complex, a ≠ 0 | R̃₁′ = ±2ik₁R̃₁ | unit ideal (C7) |
| complex, a ≠ 0 | R̃₁′ = ±i√5k₁R̃₁ | unit ideal (C7) |
| trigonometric, a = 0 | the same five | W_ρ = 0 (C8) |
| double root, k ≠ 0 | b₁ = 0 then c₆₄ | C9 |
| double root, k = 0 | b₁ = 0, then the ODE | additive family (C10), closure #162 |

## 4. Planted cases (first, through the same code)

- **P1 `pl_real`** (C2). The real pair (e^{k₁x}, e^{k₂x}) through the same coefficient extraction, class merging (`merge_classes`)
  and unit-ideal test (`is_unit`): c₆₀ as in #169, support i + j ≤ 6, E = z₂²b₁²E″ at R₁ = c₁, the generic unit ideal, and the
  7 resonant ratios −2, −1, 4/3, 3/2, 2, 3, 4 recovered by enumeration, each a unit ideal.
- **P2 `pl_planar`** (C3). The planted system is E without the u_ρ/ρ term (the planar analog). Known solution:
  u = c e^{k(x + 2iρ)}, v = 0, on the branch R̃₁′ = 2ik₁R̃₁ (one complex product), D_planar = 0 identically (checked symbolically, and by hand:
  h = −2k²u², P = −2k²u², Q = 2k²u, Z = ik²u, Y = 3ik²u², D = 0). The engine, given only E and the branch, must return the ideal containing v and
  λ² + 4k₁² on the branch 2ik₁, and the unit ideal on i√5 k₁. With the 1/ρ term (the real E) both branches are the unit ideal (C7).
- **P3 `pl_additive`** (C4). The double root at k = 0 on the branch b₁ = 0 finds the additive family u = cx + g(ρ): S = ε(R′² + 2c²)
  exactly for R = −ε ln ψ, ψ″ + ψ′/ρ + 2c²ψ = 0, and numerically for the Bessel members c ∈ {3/10, 1/2, 1, 3/2, 2}, ε = ±1
  (`S.bessel_R`), residual of the engine's E below 1e-40 at 60 digits.

## 5. Criteria (each can fail; a check passes iff every item holds)

- **C1 `engine`.** E expanded on the x-jets of the double root (k = 3/7), of (1, x) and of the conjugate pair (a = 1/3, b = 3/2)
  equals 8D from sympy derivatives of explicit u (R's polynomial, v = 2/5) at three points each: relative difference < 1e-40 at 60 digits.
  *Shared with the engine:* the formula for D (`D_of`, `blocks`).
- **C2 `pl_real`.** All items of P1 hold.
- **C3 `pl_planar`.** Exact D_planar = 0 for u = c e^{k(x + 2iy)}; D with the 1/y term ≠ 0; the planar branch ideal at λ² = −4k₁² is not the unit
  ideal and contains v and λ² + 4k₁², at λ² = −5k₁² it is the unit ideal; the planted jets (v = 0, λ = 2ik₁) are a common zero of the coefficients.
- **C4 `pl_additive`.** As P3.
- **C5 `cc_top`.** The z₁⁶ coefficient of E equals a₁²(a₁ − 2ik₁a₀)(a₁ + 2ik₁a₀)(a₁ − i√5k₁a₀)(a₁ + i√5k₁a₀); the z₂⁶ coefficient is the same with
  (a₀, a₁, k₁) → (b₀, b₁, k₂); the roots of a₁²-free part in a₁/a₀ are exactly ±2ik₁, ±i√5k₁.
- **C6 `cc_freq`.** The 22 monomials of E in (z₁, z₂) (3 ≤ i + j ≤ 6) have the pairs (i + j, i − j) all distinct (a ≠ 0, b ≠ 0), the class of (6, 0) is alone;
  for a = 0 the class i − j = 6 is {(6, 0)} and the class 4 is {(4, 0), (5, 1)}; Re(ik₁ + jk₂) = (i + j)a, Im = (i − j)b.
- **C7 `cc_branch`.** The z₁ⁱ coefficients are present exactly for i = 3..6, each homogeneous of degree i in (a₀, a₁, a₂); with a₀ = 1, a₁ = λ, a₂ = λ² + λι the
  ι-coefficients of these four, with λ² + 4k₁² (resp. λ² + 5k₁²) and tλk₁ − 1, generate the unit ideal of ℚ[t, λ, k₁, v] (sympy grevlex Gröbner basis = [1]), both cases.
- **C8 `cc_wronskian`.** W_ρ of (P, Q) = (2 Re R̃₁, −2 Im R̃₁) for R̃₁ = c e^{λρ} is −4 Im(λ)|c|²e^{2Re(λ)ρ} (zero for real λ); at a = 0 all four exponents ±2ik₁, ±i√5k₁
  are real; for a ≠ 0 their imaginary parts are ±2a, ±√5a.
- **C9 `dr_top`.** The z⁶x⁶ coefficient is b₁²(b₁² + 4k²b₀²)(b₁² + 5k²b₀²); the support is z^n x^m, m ≤ n ≤ 6, 22 monomials; at b₀ = c, b₁ = b₂ = 0 the z⁶x⁴ coefficient is 20a₁²c⁴k⁴;
  the 14 nonzero coefficients with tcka₁ − 1 generate the unit ideal of ℚ[t, a₀, a₁, a₂, c, v, k].
- **C10 `dr_zero`.** On (1, x): degree 6 in x, x⁶ coefficient b₁⁶; at b₀ = c, b₁ = b₂ = 0, E = a₁²((a₁² + 2c²)² − a₂²) = a₁²(a₁² − a₂ + 2c²)(a₁² + a₂ + 2c²) = 4a₁²E_add(cx + v, c, 0, a₀, a₁, a₂).
- **C11 `singular`.** Singular over ℚ, `std` of the three ideals of C7 and C9 (rebuilt without mutation) has `std = 1` (no shared code with the sympy Gröbner basis beyond the polynomials).
- **R1 (run).** Exit 0, 11 of 11 checks, all 14 controls fire on their target only (`--mutate=` runs, no extra check fails).
- **R2 (reference).** `notes/warp/bessel_closure.py --no-controls` (read-only, #162) exits 0, 10 of 10 checks: the closure verdict used for the k = 0 family.

## 6. Mutations and their computed effects (dev run 2, `dev/ctl_dev2/`)

Each `--mutate=` was run once before this declaration; each fails exactly its target.

| mutation | target | what it changes | computed effect |
|---|---|---|---|
| `s-xjet` | C1 | B₁ jet of the double root without the 1 | relative difference 0.813 |
| `s-plreal-coef` | C2 | 6k₁²a₀² for 5k₁²a₀² | z₁⁶ coefficient identity False |
| `s-plreal-planar` | C2 | coefficients of E, no division by z₂²b₁² and no b₁ in the saturation | generic and 7 resonant ideals not unit (planar family in the variety) |
| `s-plplanar-iota` | C3 | branch ideal with the u_ρ/ρ term | both branches unit, "found" False |
| `s-pladd-sign` | C4 | S = ε(R′² − 2c²) | exact identity False |
| `s-cctop-coef` | C5 | 6 for 5 in the second factor | z₁⁶ factorization False |
| `s-ccfreq-real` | C6 | exponent i + j | 4 classes, not distinct, (6, 0) not alone |
| `s-ccbranch-iota` | C7 | a₂ = λ²a₀ | branch 2ik₁: basis [4k₁³t + λ, k₁λt − 1, 4k₁² + λ², v], not unit |
| `s-ccbranch-sat` | C7 | no tλk₁ − 1 | basis [k₁⁴, 4k₁² + λ²] and [k₁⁴, 5k₁² + λ²], not unit |
| `s-ccwr-lam` | C8 | λ = ±2k₁ for ±2ik₁ | exponents at a = 0 not real (imaginary parts ±2b) |
| `s-drtop-coef` | C9 | 6k²b₀² for 5k²b₀² | z⁶x⁶ identity False |
| `s-drtop-sat` | C9 | no tcka₁ − 1 | ideal not unit |
| `s-drzero-sign` | C10 | (a₁² − 2c²)² expected | E identity False |
| `s-singular-sat` | C11 | Singular without tλk₁ − 1 | std = (λ² + 4k₁², …), not 1 |

## 7. Plan

Run of record: `launch_record.sh` (`systemd-run --user --unit=nm-i181-record`, `OOMScoreAdjust=500`, nice 10), log, err and rc in `logs/`.
Then `bessel_closure.py --no-controls` into `logs/`. Nothing here stops on memory. Stop condition: 2 h for any run (expected under 10 min).

## 8. Run of record (run 1)

Started 2026-11-28 13:00:35, transient unit `nm-i181-record` (`launch_record.sh 01`, `OOMScoreAdjust=500`, nice 10), script at `5837cc4`
(the note and output were committed after it at `9605546`, no change to the script).

| item | result |
|---|---|
| `logs/run_01.log` (stdout, copied to `notes/warp/sum_products_cc_output.txt`) | exit 0 (`run_01.rc`), 11 of 11 checks pass, 14 s |
| controls (`logs/run_01_ctl/`) | 14 of 14 fire on their target only (R1 met) |
| wall time and memory (`run_01.time`) | 3 min 49 s, 69 MB peak resident |
| `logs/bessel_closure_ref_01.log` (`bessel_closure.py --no-controls`, read-only, #162) | exit 0, 10 of 10 checks, 1 min 40 s, 71 MB (R2 met) |

Every criterion of §5 held; none was changed after the dev runs. The dev folder keeps the probes `dev1.py` … `dev5.py`, dev runs 1 and 2 of
the script, the controls of dev runs 1 and 2 (`ctl_dev1/` had three controls firing on two checks because the Singular check reused the
mutated ideals of `cc_branch` and `dr_top`; `singular` was changed to rebuild its ideals without mutation before dev run 2, `ctl_dev2/`), and
the reference run `bessel_closure_ref.log`.
