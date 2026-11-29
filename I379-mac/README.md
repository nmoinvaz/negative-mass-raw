# I379-mac: by-hand reduction of G₉ toward Ω₇ and f₈ with the weight-8 masters of #378, logs and outputs

Machine: the coordinator's Mac (Apple M5, macOS; `~/Source/negative-mass/.venv`, Python 3.14, mpmath, sympy), shared and loaded; at most 2 processes of mine, `nice -n 10`.
Runner `negative-mass-mac-i379-me` (Claude Code, account claude-me), started by the coordinator over hc.
Issue: https://github.com/nmoinvaz/negative-mass/issues/379 ("Reduce G₉ toward Ω₇ by hand"). Worktree `~/Source/negative-mass-i379`, branch `wip/i379-g9` (from `wip/i378-weight8` at 4f1727a, which carries #316, #377, #378).

## What this folder holds

Raw logs (`*.log`, `*.err`, `*.rc`), saved outputs and the declared criteria of the reduction of G₉ (the order-9 matching integral of README.md, G₉ = 0 gives Ω₇) by hand.
Reruns are numbered (`run_NN`, `dev_NN`, `ctl_*`); nothing is overwritten.

## Files (named before the work; all on the branch, not in this folder)

`notes/wormhole_largeD/`: `omega7_g9.py` (driver, checks, controls), `omega7_g9_chain.py` (the symbolic chain at k = 9, generic c_m), `omega7_g9_fp.py` (series and finite parts), `omega7_g9_ibp.py` (closed forms, assembly, integrations by parts),
`omega7_g9_num.py` (hierarchy and nodes at k = 9), `omega7_g9_masters.py` (masters by quadrature), `omega7_g9_mv.py` (translation of I_final into the generators of #378's exact system), the note `omega7_g9.md`.
Copies and edits of `order8_reduce_*.py` (#316); `order9_reduce_mv.py` and `table_270.json` (#378, in `negative-mass-raw/I378-mac`) are inputs.

## Rule of this task

Inputs: README.md's order equations (E0 of order8.py, extended here to k = 9), the closed forms of Y₀ … Y₃, L₀ … L₃ and of Ω₀ … Ω₅ (#26, #208, #220, #263), **Ω₆ of #282 (`omega6.md`, reproduced by #316)**, and #378's 270 masters (`table_270.json`).
The numerical checks use a hierarchy of method B computed here (`omega_chain(B, 9)`: Ω₀ … Ω₇ from G₂ … G₉ = 0 with no closed form of Y_k, L_k, and its own Ω₇).
**No number of #315 (Ω₇, f₈ or any coefficient, `omega7.md`, `order9.py`) enters any check, control or plant. #315's files are not opened before step F.** Step F is made last, after the controls are final, and a difference is reported, not reconciled.
Plants use only numbers with no source in #315: `order8.cc` for m ≤ 8, Ω₀ … Ω₅ closed forms, the Beta function, Euler sums, `mp.quad`.

## Plan

1. **Stage A**: E1 at k = 9, then the L rule (E2, E2W) and Y rule (E3, E4, E5) at levels m = 8, 7, 6, 5, 4 with primitives by an exact linear ansatz over the ring. The pilot (scratch, before this README) shows the ring needs, besides #316's lt, u, 1/u, θ, C, D₃, K₂, K₃, N₂, D₄, N₃,
   **two new generators of weight 5 at level 4**: NL = ∫₀^θ lt K₂ and MX = ∫₀^θ (2C² − lt⁴) (each alone leaves an obstruction; together, and only the one combination of ∫C² and ∫lt⁴, the primitives close). Nothing of the integrand, ΣB or the masters has been read.
2. **Stage B**: closed forms of Y₀ … Y₃, L₀ … L₃ and of Ω₀ … Ω₆ inserted (w7 symbolic), the Laurent integrand in u, the finite-part integrations by parts (⟨F′⟩ = B[F]) to u-free monomials.
3. **Stage C**: the masters of I_final: translation into the generators of #378's system, substitution of `table_270.json`, those not covered derived or named free (identified by PSLQ, d ≤ 97), agreement with the quadrature, Ω₇ = (const + Σ red·value)/(4π), f₈.
4. **Step F** (last): the comparison with #315.

## Checks and their controls

Each check can fail. A control (`--mutate=NAME`) breaks one step once on purpose and the check must fire. Mutations are run in development first, the set of checks that fire is declared in an amendment (A1) before the controls of record, and never changed after.
Grids: nominal `EGRID` = N 40, w 1/2, V 18, 100 working digits (bar 30), control grid `--cgrid` = N 24, w 1, V 12, 60 digits (bar 12). Masters: grid N 80, w 1/4, V 34, 145 digits, a second grid N 76 for the agreement of the quadrature with itself.

| id | check | bar |
|---|---|---|
| E0_9 | h_k (k = 0 … 9) and dY_k/dl (k = 1 … 9) from the ε-expansion of the master equation against the table of c_m (c₉ new) | sympy residual 0 |
| CMG | the generic bracket coefficient c_m (any m) equals `order8.cc` for m = 1 … 8 (planted, nothing of #315) | residual 0 |
| TB | S · (c_m/S) = c_m, m = 1 … 9 | residual 0 |
| XS | P′ − αu = 0 and W′ − β = 0 at every level 8 … 4 | residual 0 |
| BND | P(0) = 0, P = O(θ²) at 0, no pole at π/2; W = O(1/θ) at 0, W(π/2) = 0, W = O(x lⁿ) at π/2 (series of all 13 generators) | exact |
| E1_9 | G₉ of the hierarchy against E1's functional, at Ω₇ = its root, 0 and ½ | ≥ 30 digits |
| R_Lm, R_Ym | the functional after a rule against the one before it, at the three Ω₇, m = 8 … 4 | ≥ 30 digits |
| S_Lm, S_Ym | the functional after a rule against G₉ | ≥ 30 digits |
| CF | closed forms Y₀ … Y₃, L₀ … L₃ against the nodes | ≥ 30 digits |
| RD1 | the Laurent integrand against Σ_m(α_m L_m + β_m Y_m) with the closed forms (Ω₀ … Ω₆ closed, Ω₇ free), at 4 values of θ | ≥ 30 digits |
| RD2 | I − Σ dF − I_final = 0 symbolic over all steps; no u, 1/u in I_final | residual 0 |
| SB | ΣB[F] over all steps is 0 in the parameter ring | exact |
| RD3 | the slope of ⟨I_final⟩ + ΣB in w7 is −4π | exact |
| RD4 | series of the 13 generators at π/2 (x, ln x) and at 0 against the functions at x = θ = 1/200 | ≥ 25 digits |
| RD6 | ∫I (quadrature of the Laurent integrand, Ω₇ = 0) = ΣB[F] + ∫I_final | ≥ 30 digits |
| TR | the translation of K₃, D₄, N₂, N₃, NL, MX into #378's generators: the θ-derivative equals the definition (exact); value at θ = 0 and π/2 against quadrature | exact; ≥ 100 digits |
| C0 | the coefficients of the constants of N₂, N₃, NL, MX not in #378's constant list (π, ζ(3), ζ(5), ζ(7), ζ(5,3)) cancel in ⟨I_final⟩ | exact |
| MA | each master of I_final: in `table_270.json` (translated), or named free; the list is printed | list |
| MQ | each derived master (closed form from the table) against the quadrature | ≥ 100 digits |
| PQ_i | each free master identified by PSLQ: planted relation recovered, perturbed basis finds nothing, relation holds at ≥ 90 digits | as stated |
| RD7 | Ω₇ of the reduction against the hierarchy's own Ω₇ (this grid) | ≥ 40 digits (nominal), 12 (control) |
| LN2 | f₈ = Ω₇ + Σ_{j≤6}Ω_j(4 ln 2)^{7−j}/(7−j)! + (4 ln 2)⁸/8! free of ln 2 (sympy, from the reduction's Ω₇) | d/d ln 2 = 0 |
| F1, F2 | **step F, last**: Ω₇ and f₈ against #315's: (a) every rational coefficient; (b) numerical to the digits the reduction reaches; f₈'s ζ(5,3) coefficient against −2¹²·101 | reported, not reconciled |

Mutations declared now (stage A, 24): `e1_sign`, `l8_alpha`, `cS_drop`, `c9_sign`, and for m = 8, 7, 6, 5, 4: `Pm_const`, `Pm_drop`, `Wm_const`, `Wm_drop`.
Stage B and C (declared with targets in amendment A1 after the development runs): `cf_Y3`, `cf_L3`, `rd_B`, `rd_step`, `rd_master`, `rd_Om6` (a coefficient of the inserted Ω₆), `rd_kit` (a series of a new generator), `tr_NL`, `tr_MX` (a coefficient of a translation), `c0_N2`, `ln2_leak`, `tab_entry` (one entry of the table).

## Status words

*checked symbolically* (sympy or ring residual 0), *numerical evidence* (agreement of integrals at the stated digits), *identified* (PSLQ), *derived* only when no step rests on PSLQ, *certified* not used. Every number in the closing comment is in a log in this folder.
