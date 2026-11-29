# I377-mac: Euler-sum derivation of #316's four weight-7 masters, logs and outputs

Machine: the coordinator's Mac (Apple M5, macOS, shared and loaded; `~/Source/negative-mass/.venv`, Python 3.14.7, mpmath 1.3.0 pure-Python backend, sympy 1.14.0). At most 2 processes of mine, `nice -n 10`.
Runner `negative-mass-mac-i377-me` (Claude Code, Sonnet 5.5, account claude-me), started by the coordinator over hc.
Issue: https://github.com/nmoinvaz/negative-mass/issues/377 ("Derive #316's four weight-7 masters by Euler sums"). Worktree `~/Source/negative-mass-i377`, branch `wip/i377-euler-masters` (from `wip/i316-g8-reduction`, 0fbd8f9).
Scripts (not in this folder): `notes/wormhole_largeD/order8_masters.py` (driver, checks, `--mutate=NAME`), `order8_masters_mzv.py` (multiple zeta values: stuffle, shuffle, relations, exact solver, numeric evaluator).
Reruns are numbered (`run_NN`, `dev_NN`, `ctl_*`); no log is overwritten.

## What this folder holds

Logs (`*.log`, `*.err`, `*.rc`), saved outputs and the declared criteria of the derivation by Euler sums of the four masters #316 identified by PSLQ:
⟨lt⁴D₃⟩, ⟨lt⁴θC⟩, ⟨lt³θK₂⟩, ⟨lt²CK₂⟩ (⟨f⟩ = the integral of f over (0, π/2); lt = ln(2 cos θ), C = Cl₂(π − 2θ), D₃ = Cl₃(π − 2θ) + ¾ζ(3), K₂ = ∫₀^θ lt²).

## Rule of this task

**#316's four closed forms (`omega6_reduction.md`, from PSLQ; and the 119-digit quadrature `I316-mac/masters_119.json`) are not an input.** They are the target and are read only by the final comparison (criterion F below, declared here, made last).
The exact relations among the masters of #316 (`order8_reduce_mv2.py`: Beta function, mean value of holomorphic monomials, integrations by parts) are an input: they use no PSLQ and leave four free masters (re-run here, 4 s).
No sentence in the note will claim novelty. The prior work used: #263, #264, #316 and the literature below.

## The derivation (what is computed)

1. **Generating function.** For g(x) = Σ_{n≥1} ã_n xⁿ holomorphic on |x| < 1 and z = e^{2iθ} = −x:
   ⟨(2 cos θ)^b Re g(−z)⟩ = (π/2) G(b) Σ_n ã_n (−b/2)_n/(1 + b/2)_n, G(b) = Γ(b + 1)/Γ(b/2 + 1)², from ∫₀^{π/2}(2 cos θ)^b cos 2nθ dθ = (π/2) G(b)(−1)ⁿ(−b/2)_n/(1 + b/2)_n (the issue's formula, g_n there is (−1)ⁿã_n... i.e. the Taylor coefficient in z).
   With β = b/2: (−β)_n/(1 + β)_n = −β/(n + β) · exp(−2Σ_{j odd} β^j H^{(j)}_{n−1}/j).
2. **The four g** (x = −z, f = ln(1 + z) = ln(1 − x) = lt + iθ): Li₃(x), ã_n = 1/n³; f·Li₂(x), ã_n = −[H^{(2)}_{n−1}/n + 2H_{n−1}/n²]; S₁,₂(x), ã_n = H_{n−1}/n²; f·S₁,₂(x), ã_n = −[S_{2,1}(n−1)/n + 3S_{1,1}(n−1)/n²],
   S_{s…}(m) = Σ_{m ≥ k₁ > … ≥ 1} Π k_i^{−s_i} (nested harmonic sums). Real parts on |z| = 1: Re Li₃(−z) = D₃ − ¾ζ(3); Re(f Li₂(−z)) = lt(θ² − π²/12) + θC; Re S₁,₂(−z) = P₁₂ (generator of #316); Re(f S₁,₂(−z)) = lt P₁₂ − θ(K₂ − θ³/3).
   Hence ⟨lt⁴D₃⟩ from Li₃ at b⁴; ⟨lt⁴θC⟩ from f Li₂ at b⁴ (with ⟨lt⁵θ²⟩, ⟨lt⁵⟩ from the Beta function); ⟨lt⁴P₁₂⟩ from S₁,₂ at b⁴; ⟨lt³θK₂⟩ from f S₁,₂ at b³ (with ⟨lt⁴P₁₂⟩ and ⟨lt³θ⁴⟩); ⟨lt²CK₂⟩ from the exact relation of the system (it is linear in the other four, with ζ-coefficients).
   The task text says "expanded to b⁴" for all four: f S₁,₂ has weight 4, so its weight-7 coefficient is b³.
3. **Euler sums.** The b^j coefficient of the sum is a Q-combination of Σ_n n^{−p} Π nested harmonic sums of n − 1, of total weight 3 + j (4 + j for f S₁,₂). By the stuffle (quasi-shuffle) product it is a Q-combination of multiple zeta values ζ(p, s₂, …) (n > k₁ > …), all convergent (p ≥ 2), all non-alternating.
4. **Reduction of the multiple zeta values** to Z₂ = ζ(2), ζ(3), ζ(5), ζ(7) by exact linear algebra over Q on the relations: stuffle and shuffle products of every pair of admissible compositions, duality, and Hoffman's relation, weight by weight from 2 to 7. The result is a closed form in π, ζ(3), ζ(5), ζ(7) for every MZV of weight ≤ 7 and so for every Euler sum.
   If the rank test shows these relation families do not determine every weight-7 value, I add the regularized double shuffle relations and record it as an amendment.
5. **Assembly.** Masters = (j!)[b^j](π/2)G(b)·Σ(…) plus the Beta moments, exact in sympy.

**Taken from the literature (named in the note, verified there):** the Beta integral; stuffle and shuffle products and duality of multiple zeta values; Hoffman's relation; Cauchy's theorem (the exact system of #316). **Derived here:** every closed form of an Euler sum and every MZV of weight ≤ 7 (exact linear algebra, each against a numeric evaluation to 40 digits), and the four masters.
**Not used:** the published closed forms of classical Euler sums as inputs (a few known values, ζ(2,1) = ζ(3), ζ(3,1) = π⁴/360, ζ(4,1) = 2ζ(5) − ζ(2)ζ(3), are compared in MZ2 as a test of the numeric evaluator, not used).

## Checks and bars

Each check can fail; each has a mutation below that fires it. Working precision 60 digits; every bar is for the nominal run.

| id | check | bar |
|---|---|---|
| MZ1 | stuffle conversion: every product of nested harmonic sums used, at m = 12 and m = 25, equals its stuffle expansion (exact rationals) | exact |
| MZ2 | numeric MZV evaluator (iterated integrals split at ½, power series) against ζ(2), ζ(3), ζ(2,1) = ζ(3), ζ(3,1) = π⁴/360, ζ(2,2) = π⁴/120, ζ(4,1) = 2ζ(5) − ζ(2)ζ(3) | ≥ 40 digits |
| MZ3 | every admissible MZV of weight 2 … 7 (60 values) from the exact reduction against the numeric evaluator | ≥ 40 digits each |
| MZ4 | the relation system is consistent (residual 0 on all relations) and its solution space has dimension 1 at odd weight (ζ(w) free) and 0 at even weight, at every weight ≤ 7 | exact |
| BT1 | ⟨(2 cos θ)^b Re g(−e^{2iθ})⟩ against quadrature of the polylogarithm form, b = 2, 4, 6 (the series terminates) and b = 1, 3 (series to n = 4000 with a tail estimate), for the four g | ≥ 30 digits (b even), ≥ 8 digits (b odd) |
| BT2 | the Taylor coefficients ã_n of the four g: exact against the product of the series, n ≤ 40; the generating function against mpmath's polylogarithms at x = 0.4e^{0.7i} | exact; ≥ 30 digits |
| BT3 | the expansion of (−β)_n/(1 + β)_n in β through β⁴ against the exact series in β of the rational function, n = 1, 2, 7, 12 | exact |
| BT4 | the expansion of G(b) = Γ(b + 1)/Γ(b/2 + 1)² through b⁷ against mpmath at b = 10⁻³, 10⁻² | residual below the first omitted term |
| BETA | the Beta moments ⟨lt^n θ^{2j}⟩ (n + 2j ≤ 7) against the table of `order8_reduce_mv2.py` and, for the five used, against quadrature | exact; ≥ 30 digits |
| ES | for each g and each order j = 1 … 4 (3 for f S₁,₂ ... the orders up to weight 7): the Euler sum T_j as a combination of MZVs, numerically (the evaluator) against its closed form (the reduction), and against the partial sum to n = 4000 with a tail fit | ≥ 40 digits; ≥ 7 digits |
| LOW | the masters of weight ≤ 6 that the same code gives (⟨lt^j Re g⟩ for j ≤ 3, i.e. ⟨lt D₃⟩, ⟨lt²D₃⟩, ⟨lt³D₃⟩, ⟨ltθC⟩, ⟨lt²θC⟩, ⟨lt³θC⟩, ⟨lt^jP₁₂⟩ …) against the values the exact system of #316 gives (known, no free master below weight 7): **planted truth**, declared before the weight-7 orders are evaluated | exact (sympy residual 0) |
| MV | the exact system of #316 re-solved: four free masters, ⟨lt²CK₂⟩ = (2/3)⟨lt³θK₂⟩ − (1/6)⟨lt⁴P₁₂⟩ + (1/18)⟨lt⁴D₃⟩ − (1/18)⟨lt⁴θC⟩ + (713/34560)π⁵ζ(3) + (5/96)π³ζ(5) − (27/16)πζ(7) (read from the run, not typed) | exact |
| XR | second route: ⟨lt⁴D₃⟩ from f Li₃ at b³ (ã_n = −[H^{(3)}_{n−1}/n + H^{(2)}_{n−1}/n² + 2H_{n−1}/n³], a different set of Euler sums) equals the first route | exact |
| F | final comparison (below) | exact; ≥ 100 digits |

### Mutations (`--mutate=NAME`); the set of checks that fire is declared here, before the controls of record

| name | what is broken | fires |
|---|---|---|
| `beta_sign` | (−1)ⁿ dropped in the Fourier integral | BT1, LOW, F |
| `an_fL2` | the 2H_{n−1}/n² term of f Li₂ dropped | BT2, BT1, LOW, F |
| `an_S12` | H_n in place of H_{n−1} in S₁,₂ | BT2, BT1, LOW, F |
| `an_fS12` | the 3 S₁,₁(n−1)/n² term of f S₁,₂ dropped | BT2, BT1, LOW, F |
| `rho_h3` | the −(2/3)β³H^{(3)} term of the expansion dropped | BT3, LOW, F |
| `G_coef` | one coefficient of G(b)'s series changed | BT4, LOW, F |
| `beta_moment` | ⟨lt⁵θ²⟩ changed by a rational multiple of π⁷ | BETA, F |
| `stuffle_diag` | the merge term of the stuffle product dropped | MZ1, ES (partial sums), LOW, F |
| `shuffle_drop` | one term of the shuffle product dropped | MZ4 (inconsistent), MZ3, F |
| `hoffman_sign` | the sign of one term of Hoffman's relation flipped | MZ4, MZ3, F |
| `no_hoffman` | Hoffman's relation not used | MZ4 (rank), F |
| `mid_split` | the evaluator's split at ½ replaced by 0.6 in one factor | MZ2, MZ3, ES, F |
| `zeta_closed` | the closed form of one MZV of weight 7 changed by a rational multiple of ζ(7) | MZ3, ES, F |
| `mv_coef` | the coefficient of ⟨lt⁴D₃⟩ in the relation for ⟨lt²CK₂⟩ changed | MV, F |
| `xr_term` | the f Li₃ coefficient's 2H/n³ term dropped | XR |
| `assemble_third` | the ⅓⟨lt³θ⁴⟩ term of ⟨lt³θK₂⟩ dropped | F |

`LOW` fires on `rho_h3`, `G_coef`, `stuffle_diag`, the three `an_*` and `beta_sign` because the weight ≤ 6 orders use the same code; `an_fS12` reaches LOW only through the orders j ≥ 1 of f S₁,₂ whose weight is ≥ 5.
A silence is a result and is reported as such. `F` is the final comparison and fires whenever a master of weight 7 is wrong.

## Criterion F (declared here, made last)

After every other check has passed, and not before: the four derived masters (exact, in π, ζ(3), ζ(5), ζ(7)) are compared with #316's identified closed forms in `I316-mac/masters_119_ident.json` (read by the script; the closed forms are not typed) and with its quadrature `masters_119.json` (80 panels, 150 digits).
(a) **exact**: the rational coefficient of π⁵ζ(3), π³ζ(5), πζ(7) of each master equals #316's; (b) **numeric**: the derived value evaluated at 130 digits agrees with the quadrature to ≥ 100 digits.
A mismatch is reported as such and the derivation is not changed to meet it. I have **not** evaluated any derived master, nor compared one with #316's, at the time of this declaration.
The values the issue names for the four are read in the brief (the closed forms of `omega6_reduction.md`); I have not used them in the design beyond naming which master each g yields.

## Stop conditions

- 8 h of work, or a master whose Euler sums I cannot reduce to ζ(7), π²ζ(5), π⁴ζ(3): stop, commit what is checked, report how far it got.
- Per run: 2 h. Runs longer than a few minutes run detached with `nohup`, log, err and rc here.

## Status words

*checked symbolically* (sympy residual 0, exact rationals), *numerical evidence* (the stated digits), *identified* (PSLQ, #316), *derived* (every step checked; relations taken from the literature are named).

## Amendment A1 (after run_01, before the runs of record)

Written after `run_01_nominal` (commit 3d6dc14, the first complete run) and before `run_02_nominal` and the controls.

- **What run_01 showed.** Every check but F passed, and F's exact part (a) held for all four masters: the derived closed forms equal #316's identified ones coefficient by coefficient. F's numeric part (b) read 61.4 … 62.6 digits and was marked FAIL.
  That was my bug in the check, not a discrepancy: the 119-digit quadrature strings were parsed at the 60-digit working precision of the run. Fixed (the comparison runs at 140 digits, `part_final`), the derivation code is unchanged by it. **I have seen F's exact part; the derivation was not changed in response.**
- **What changed in the script since the declaration** (checks, not the derivation): (1) MZ3 covers 63 admissible values (weight 2 … 7: 1 + 2 + 4 + 8 + 16 + 32), not 60. (2) MZ1 and MZ2 run before the reduction and do not depend on it. (3) BT2 uses n ≤ 100 and 100 terms of the generating function at |x| = 0.4 (bar 30 digits). (4) BT1 for b = 2, 4, 6 compares absolute errors (bar 1e-30): several values are exactly 0 (a_n = 0 for n ≤ b/2), so a relative error is meaningless; for odd b (`BT1odd`) the bar is 1e-7 absolute. (5) ES is per (g, i) with weight ≤ 7: 18 sums.
- **New checks.** `ID`: the generators' definitions against the polylogarithm forms (K₂ = ∫lt², Re S₁,₂ = ζ(3)/8 − 2∫φ lt, C = −Im Li₂, D₃ = Re Li₃ + ¾ζ(3)), 35 digits. `MVq`: the relation for ⟨lt²CK₂⟩ against **my own** quadrature of the five masters through mpmath's polylogarithms (30 digits; MV as declared only re-solved the system and could not see a wrong coefficient). `QD`: the derived masters against that quadrature (30 digits); it uses none of #316's files.
- **F** runs last, and in a nominal run only if every other check of that run passed (under `--mutate` it always runs).
- **New mutation `conv_stuffle`** (the stuffle product without its merge term in the conversion of sums to MZVs only; the reduction keeps the correct product): fires BT3, ES, LOW, QD, XR, F in its development run.
- **Broken relation sets.** `shuffle_drop`, `hoffman_sign`, `no_hoffman` and `stuffle_diag` break the solver, which then has no closed forms: every check that needs them is marked FAIL ("no closed forms") instead of the run crashing.
- **`mid_split`** changes only the numeric evaluator, so F cannot fire (the closed forms do not use it); the declared set above was wrong on that point. `beta_sign` is implemented as (b/2)_n/(1 + b/2)_n = (b/2)/(n + b/2) in every place the formula is used.
- **`run_01_nominal`** (commit 3d6dc14, log, err, rc) is kept; `run_02_nominal` is the nominal run of record.

## Amendment A2: the declared sets of the controls of record

Written after the development runs `dev_*` (17 mutations, commit 2138fbd; 13 completed) and `dev2_*` (the four that broke the solver and crashed at the table output of `dev_*`; fixed in 2bacd42) and before the controls of record `ctl_*` and the final nominal run `run_03_nominal`, both at commit 2bacd42.
The sets below (also `declared_sets.json`, read by `ctl_summary.py`) replace the table of the first declaration. They are the sets the development runs gave, and I checked that each mutation fires the check of its own step (`beta_sign` BT3 and BT1; the three `an_*` BT2; `rho_h3` BT3; `G_coef` BT4; `beta_moment` BETA; `stuffle_diag` MZ1; `conv_stuffle` BT3 and ES;
`shuffle_drop`, `hoffman_sign` and `no_hoffman` MZ4; `mid_split` MZ2; `zeta_closed` MZ3z and MZ5; `mv_coef` MVq; `xr_term` XR and BT2; `assemble_third` F and QD).

| mutation | fires |
|---|---|
| `beta_sign` | BT1, BT1odd, BT3, F, LOW, QD, XR |
| `an_fL2`, `an_S12`, `an_fS12` (each) | BT1, BT1odd, BT2, F, LOW, QD |
| `rho_h3` | BT3, ES, F, QD, XR |
| `G_coef` | BT4, F, QD, XR |
| `beta_moment` | BETA, F, QD |
| `stuffle_diag` | BT3, ES, F, LOW, MZ1, MZ3, MZ4, QD, XR |
| `conv_stuffle` | BT3, ES, F, LOW, QD, XR |
| `shuffle_drop`, `hoffman_sign`, `no_hoffman` (each) | ES, F, LOW, MZ3, MZ4, QD, XR |
| `mid_split` | ES, MZ2, MZ3 |
| `zeta_closed` | ES, F, MZ3z, MZ5, QD, XR |
| `mv_coef` | F, MVq, QD |
| `xr_term` | BT1, BT1odd, BT2, LOW, XR |
| `assemble_third` | F, QD |

Where the first declaration was wrong: `beta_sign` was declared with LOW and F but without BT1odd, BT3, QD, XR; `an_*` without BT1odd and QD; `xr_term` was declared XR only and also breaks BT1, BT1odd, BT2 and LOW (f Li₃ is one of the five g of those checks);
`mid_split` was declared with F (it cannot: the evaluator is not on the path of the closed forms); `mv_coef` with MV (MVq sees it); `G_coef` with LOW (silent: the b³ coefficient enters first at weight 7); `rho_h3` with LOW (silent: H^{(3)} enters first at β⁴).
`zeta_closed` changes ζ(4, 3) and ζ(6, 1) by ζ(7)/7. In the solver-breaking runs every check that needs the closed forms is marked FAIL ("no closed forms") and the others run.
A silence is a result and is reported as such. The nominal run has no FAIL.

## Results of record

Commit of the scripts for `run_03_nominal` and `ctl_*`: 2bacd42 (`run_01_nominal` 3d6dc14, `run_02_nominal` d3f4a16; the note and its output are 420cc33 and a later correction of one sentence).

- **Nominal runs.** `run_03_nominal`: 19 checks (MZ1–MZ5, BT1–BT4, BT1odd, BETA, ES, ID, MVq, MV, LOW, QD, XR, F) all pass, exit status 0, no stderr, about 3 min. `run_02_nominal`: 18 (no MZ5), all pass. `run_01_nominal`: all but F's numeric part (my precision bug, A1).
  The first README said 14 checks; the list grew with ID, MVq, QD, MZ5, BT1odd (A1 and later).
- **F.** The four derived masters equal #316's identified closed forms coefficient by coefficient; against `masters_119.json`: 120.7, 119.4, 119.6, 117.9 digits (⟨lt⁴D₃⟩, ⟨lt⁴θC⟩, ⟨lt³θK₂⟩, ⟨lt²CK₂⟩); against my own quadrature (QD): 39.9, 44.3, 41.2, 44.3 (and ⟨lt⁴P₁₂⟩ 39.8).
- **Controls.** 17 mutations of record, 17 on target (`ctl_*.log`, `ctl_summary.py ctl declared_sets.json`).
- **Not done.** No independent review. ⟨lt²CK₂⟩ is the one master not from a generating function of its own: it follows from #316's exact relation and the other four; it is checked by MVq (my quadrature) and by F against #316's identified value. A second Euler-sum route to it (g = Li₂·S₁,₂) was not built.
- **Files.** `run_*`, `dev_*` (17 development mutation runs at 2138fbd; four of them crashed at the table output and were rerun as `dev2_*` at 2bacd42), `ctl_*`, `masters_derived_01.json`, `_02`, `_03`, `declared_sets.json`, `ctl_queue.sh`, `ctl_summary.py`, `assemble_output.py`, `dev_w8_rank_probe.{py,log}` (weight 8: 64 unknowns, rank 63, free ζ(6, 2)).
