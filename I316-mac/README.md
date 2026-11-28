# I316-mac: by-hand reduction of G₈ to weight-7 masters (Ω₆ and f₇), logs and outputs

Machine: the coordinator's Mac (Apple M5, 10 cores, macOS; `~/Source/negative-mass/.venv`, Python 3.14, mpmath 1.3.0 pure-Python backend, sympy 1.14.0), shared and loaded; at most 2 processes of mine, `nice -n 10`.
Runner `negative-mass-mac-i316-me` (Claude Code, Sonnet 5.5, account claude-me), started by the coordinator over hc.
Issue: https://github.com/nmoinvaz/negative-mass/issues/316 ("Reduce G₈ by hand to derive Ω₆ and f₇"). Worktree `~/Source/negative-mass-i316`, branch `wip/i316-g8-reduction`.
Scripts (not in this folder): `notes/wormhole_largeD/order8_reduce.py` (driver, checks, controls), `order8_reduce_chain.py` (the symbolic chain), `order8_reduce_fp.py` (series and finite parts), `order8_reduce_num.py` (hierarchy and nodes).

## What this folder holds

Raw logs (`*.log`, `*.err`, `*.rc`), saved outputs and the declared criteria of the reduction of G₈ (the order-8 matching integral of README.md) by hand: Ω₆ and f₇ from E1–E3, E4 and its successors, the finite-part integrations by parts and the masters.
Reruns are numbered (`run_NN`, `dev_NN`, `ctl_*`); nothing is overwritten.

## Rule of this task

The reduction uses no number and no PSLQ relation of #282 (`omega6.md`) as input. The inputs are: README.md's order equations (E0 of order8.py), the closed forms of Y₀ … Y₃, L₀ … L₃ and of Ω₀ … Ω₅ of #26, #208, #220 and #263 (#264 reviewed E4, E2W, E5),
the Beta-function moments, Parseval's identity and classical Euler sums. The numerical checks use a hierarchy of method B computed here (`omega_chain` on one small grid: Ω₀ … Ω₆ from G₂ … G₈ = 0 with no closed form of Y_k, L_k).
**#282's closed form of f₇ and Ω₆ is compared with the result only at the end (criterion X1 below).**

## Plan

1. **Stage A** (`order8_reduce.py sym rules stageA`): E1 at k = 8 as a functional `Σ_m ∫(α_m L_m + β_m Y_m)dθ`, then the L rule (E2, E2W: ∫αL_m = −2∫P h_m/S, P′ = αu, P(0) = 0) and the Y rule (E3, E4, E5: ∫βY_m = −2∫uW F_{m−1}, W′ = β, W(π/2) = 0)
   at the levels m = 7, 6, 5, 4, which leaves Y₀ … Y₃, L₀ … L₃ (closed forms). The pilot is the rules at levels 7 and 6 (E1–E3 at k = 8, L₆ with its weight 4Ω₀, Y₆ by E4 two levels up); the code runs all four levels.
   Primitives are found in the ring of generators lt = ln(2 cos θ), u = tan θ, 1/u, θ, C, D₃, K₂, K₃ and **N₂ = ∫K₂**, the one new generator (N₂′ = K₂), by a linear ansatz over monomials; the residual of each primitive is checked by sympy.
2. **Stage B**: the closed forms of Y₀ … Y₃, L₀ … L₃ inserted, the integrand as a Laurent polynomial in u, the finite-part integrations by parts (⟨F′⟩ = B[F]) to u-free monomials, then the masters.
3. **Stage C**: the masters (quadrature at 30+ digits; each Euler sum used against its closed form at 30 digits), the assembly Ω₆ = G₈(Ω₆ = 0)/(4π), f₇, the comparison.

## Checks and their controls (stage A)

Each check can fail. A control (`--mutate=NAME`) breaks one step once on purpose and the check must fire; the set of checks that fire is declared before the controls of record run (below).

| id | check | bar (nominal grid) |
|---|---|---|
| TB | S · (c_m/S) = c_m, m = 1 … 8, sympy residual 0 | residual 0 |
| XS | P′ − αu = 0 (L rule) and W′ − β = 0 (Y rule) at every level, sympy residual 0 | residual 0 |
| BND | P(0) = 0 and P = O(θ²) at 0, no pole at π/2; W = O(1/θ) at 0, W(π/2) = 0 and W = O(x lⁿ) at π/2 (series of the generators, `order8_reduce_fp.py`) | exact |
| E1_8 | G₈ of the hierarchy against E1's functional, at Ω₆ = its root, 0 and ½ | ≥ 30 digits relative to the largest term |
| R_Lm, R_Ym | the functional after a rule against the functional before it, at the three Ω₆ | ≥ 30 digits |
| S_Lm, S_Ym | the functional after a rule against G₈ | ≥ 30 digits |

Grids: nominal `EGRID` = N 40, w 1/2, V 18, 100 working digits (≈ 48 digits of Ω₀ … Ω₆ against the closed forms of #26 … #263 for Ω₀ … Ω₅), control grid `--cgrid` = N 24, w 1, V 12, 60 digits (≈ 22 digits; bar 12).
Mutations of stage A (21): `e1_sign` (the F − L terms of E1 with the wrong sign), `l7_alpha` (4 L₇ as 3 L₇), `cS_drop` (c₁/S without its 1/(RS) part), and for each level m = 7, 6, 5, 4 and each of P, W: `Pm_const`, `Wm_const` (the constant +1/100: P(0) ≠ 0, W(π/2) ≠ 0), `Pm_drop`, `Wm_drop` (the highest-weight term removed).

## Status words

*checked symbolically* (sympy residual 0), *numerical evidence* (agreement of integrals at the stated digits), *identified* (PSLQ), *derived* only when no step rests on PSLQ. Every number in the closing comment is in a log in this folder.


## Stage B and C criteria (declared before the first assembly of Ω₆ from the masters)

Declared at this point: the pilot (run_01, stage A: 20 of 20 checks, 43 to 50 digits) is done; the integrand after the chain is a Laurent polynomial in u with 171 generator monomials; 99 integrations by parts (`order8_reduce_ibp.py`, `Red.remove_u`) leave
40 u-free monomials of weight ≤ 7 and no 1/u term; the numerical identity ∫I = ΣB[F] + ∫I_final held to 30 digits and the slope in Ω₆ to −4π (a development script of mine, scratch only, before this declaration).
The sum ΣB[F] of the 99 boundary terms is 0 in the parameter ring (symbolic). No master has been identified or evaluated in closed form yet, and nothing has been compared with #282.

**The comparison with #282 (X1), declared here and made only at the end.** `omega6.md` (#282, merged) gives f₇ = (7656704/2835)π⁶ + (328672/45)π⁴ζ(3) − (74752/5)π⁴ + 30720π²ζ(3) − 2176π²ζ(5) + 36864ζ(3)² + 565248ζ(3) − 307200ζ(5) + 974336ζ(7) and Ω₆ in 24 terms in q = ln 2, π, ζ(3), ζ(5), ζ(7).
The reduction's Ω₆ = ⟨I_final⟩(w6 = 0)/(4π) and f₇ = Ω₆ + Σ_{j≤5}Ω_j(4 ln 2)^{6−j}/(6−j)! + (4 ln 2)⁷/7! are expressions in q, π, ζ(3), ζ(5), ζ(7) with rational coefficients (after the masters). X1 compares them with #282's:
(a) **exact**: every rational coefficient of every monomial in q, π, ζ(3), ζ(5), ζ(7) equal, for f₇ and for Ω₆; (b) **numerical**: the two evaluated at 120 digits agree to ≥ 100 digits (the acceptance of the issue). A mismatch is reported as such, with the differing monomials, and not repaired.

| id | check | bar |
|---|---|---|
| CF | closed forms of Y₀ … Y₃, L₀ … L₃ (the generator form of `closed_forms_sympy`) against the hierarchy's nodes, Ω's of the grid | ≥ 30 digits |
| RD1 | the Laurent integrand (after S_ = u²/(1+u²), the exact division by 1 + u², Ω₀ … Ω₅ at their closed forms) against Σ_m(α_m L_m + β_m Y_m) with the closed forms, at 4 values of θ | ≥ 30 digits |
| RD2 | I − Σ dF − I_final = 0 (symbolic, over the 99 steps); no u or 1/u in I_final | residual 0 |
| RD3 | the slope of ⟨I_final⟩ + ΣB in w6 is −4π (symbolic) | exact |
| RD4 | series of lt, u, 1/u, θ, C, D₃, K₂, K₃, N₂, D₄, N₃ at π/2 and 0 against the functions at x = θ = 1/200 | ≥ 25 digits |
| RD5 | each master ⟨lt^a θ^j C^c D₃^d K₂^k K₃^m N₂^n⟩ of I_final: closed form against quadrature (node quadrature at 48 digits, a second grid at 100) | ≥ 30 digits (identified ones: ≥ 90 at 100 digits) |
| RD6 | ∫I (quadrature of the Laurent integrand, Ω₆ = 0) = ΣB[F] + ∫I_final | ≥ 30 digits |
| RD7 | Ω₆ of the reduction (masters at their values) against the hierarchy's own Ω₆ (this grid, 48 digits) | ≥ 40 digits |
| LN2 | F(ε) = e^{4 ln 2 ε}(1 + Ω₀ε + … + Ω₆ε⁷) has f₇ free of ln 2 (sympy, from the reduction's Ω₆) | d/d ln 2 = 0 |
| X1 | the comparison with #282, (a) and (b) above | exact; ≥ 100 digits |
| PQ_i | each master found by PSLQ: a planted relation recovered, a perturbed basis (a constant + √2·10⁻³) finds nothing, the relation holds at 100 digits | as stated |

Mutations of stage B and C (each runnable with `--mutate=NAME`; targets are declared after the development runs, in an amendment): `cf_Y3` (16D₃ as 15D₃ in Y₃), `cf_L3` (a coefficient of L₃), `rd_B` (the sign of one B[F]), `rd_step` (a wrong primitive F in one step, so RD2 fires), `rd_master` (a master's coefficient),
`rd_J7` (the ζ(7) term of J̃₇), `rd_Om5` (a coefficient of Ω₅), `rd_kit` (the sign of q in C's series at π/2), `ln2_leak` (a ln 2 term in the reduction's Ω₆).

The status words: the chain (stage A) and the integrations by parts are *checked symbolically* (sympy or ring residual 0) and numerically; the masters are *identified* (PSLQ) until derived by hand with their Euler sums; Ω₆ is *derived* only if every master is derived.
