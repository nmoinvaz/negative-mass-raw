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

## Amendments

### A1 (after the development runs, before the controls of record)

Development runs: `dev_01` .. `dev_07` (stages, one at a time), `devm_*` (40 jobs, the 38 mutations then declared, the two bases), `devn_*` (cf_Y3, cf_L3, rel_row after the repairs below), `devp_*` (the six mutations added below). All logs are kept, none overwritten.
Code of the controls of record: branch `wip/i379-g9` at b452727. The controls of record are `ctl_*` (`ctl_queue.sh`, `ctl_jobs_record.txt`, no chain cache), grid `--cgrid`.

**What differs from the plan above.**
- File names: `omega7_g9_masters.py` and `omega7_g9_mv.py` were not written. Stage B is `omega7_g9_red.py`, the exact relations are `omega7_g9_rel.py`, stage C (translation, table, C0, MA, RD3, RD7, LN2, REL, MQ) is `omega7_g9_mast.py`.
- NL and MX have no primitive in the ring: the relations <F'> = B[F] for the odd lt-free F eliminate them (and N3 and most of N2, 102 relations, 60 independent monomials). TR therefore covers K3, D4, N2, N3 only, and `tr_NL`, `tr_MX` are replaced by `tr_N2`, `tr_K3`.
- **SB fails as declared** (12 terms, six carry Jmx) and **C0 fails as declared** (the coefficients of Jn2 and Jmx are nonzero numbers: Jn2 = pi^4/240 - c0 and Jmx = 2<C^2> - <lt^4> = -49 pi^5/1440 are known values, not free symbols). Both fail on the base run, so the base exit code is 1 with the failing set {SB, C0}. A control fires when it adds a failing check; the declared sets below are the full sets. SB and C0 cannot have a control of their own (they fail anyway) and are reported as failed. The check that replaces them is C0c plus RD3 (exact slope -4 pi with Jn2, Jn3, Jmx at their values) and REL, RD7.
- Added after the first development runs: C0c (the translations N2_tr, N3_tr are primitives up to a constant, because the Nielsen generators do not vanish at 0; the true primitives are N2 = N2_tr - c0, N3 = N3_tr - c3 with c0 = N2_tr(0), c3 = N3_tr(0), and the coefficients of c0 and c3 in the total must vanish exactly); NS (the Nielsen routine against zeta(3,1), zeta(2,1,1), zeta(3,1,1) at x = 1); RD3n (the slope of the quadrature); REL (the relations numerically). The first MQ runs (`dev_05`, `dev_06`) used N2_tr, N3_tr as if they were the primitives and failed at 0.9 and 1.6 digits for Jn3 and Jn2; the cause is c0, c3. These logs stay.
- REL0 (the count of relations) could not fail and is no longer a check: it prints an INFO line.
- PQ_i is vacuous: every master of I_final is in `table_270.json`, none is free, no PSLQ is used.
- Mutations added after the first dev runs: `rel_row` (a relation's right-hand side), `c0_wrong` (c0 from a wrong integral), `cmg_sign`, `e0_hk` (E0_9 and CMG had no control), `ns_sign`, `rd_w7` (RD3n), `ma_drop`, `c0c_shift`. `cf_Y3` and `cf_L3` crashed in `devm_*` (stage C on a ring-violating or Jnl-carrying integrand); the driver now skips stage C when I_final keeps u or 1/u (RD2 fails) and reports RD7 failed when free symbols are left. `rel_row` fired nothing in `devm_*` because its row did not feed I_final's constant; it now perturbs the row of F = C^3 (54 of 102 rows feed it). The three old logs stay.
- Masters of record: grid N 80, w 1/4, V 34, 145 digits (`run_02_masters`, parts `reduce nonum mq`), second grid N 76 (`--mgrid2`, `run_03_masters2`), MQ bar 100 on each; the two grids agree through the same closed forms. The nominal run `run_01_nominal` is `sym rules stageA cf rd4 reduce` on EGRID (bar 30, RD7 bar 40 as declared). If the hierarchy does not reach 40 digits at Omega_7, RD7 fails as declared and is reported.
- Step F is made after the controls and the nominal runs, from #315's `omega7.md` and `order9.py` (not opened before).

**Declared firing sets** (full sets of failing checks, from the development runs; base `baseA` exit 0, everything else exit 1). In `declared_fired.json`.

Stage A, parts `sym rules stageA` (e1_sign, l8_alpha, cS_drop, c9_sign) or `rules stageA`:

```
P4_const   BND R_L4 S_L4 S_Y4
P4_drop    R_L4 R_Y4 S_L4 S_Y4 XS
P5_const   BND R_L5 S_L4 S_L5 S_Y4 S_Y5
P5_drop    BND R_L5 R_Y4 S_L4 S_L5 S_Y4 S_Y5 XS
P6_const   BND R_L6 S_L4 S_L5 S_L6 S_Y4 S_Y5 S_Y6
P6_drop    R_L6 R_Y4 R_Y5 R_Y6 S_L4 S_L5 S_L6 S_Y4 S_Y5 S_Y6 XS
P7_const   BND R_L7 S_L4 S_L5 S_L6 S_L7 S_Y4 S_Y5 S_Y6 S_Y7
P7_drop    BND R_L7 S_L4 S_L5 S_L6 S_L7 S_Y4 S_Y5 S_Y6 S_Y7 XS
P8_const   BND R_L8 S_L4 S_L5 S_L6 S_L7 S_L8 S_Y4 S_Y5 S_Y6 S_Y7 S_Y8
P8_drop    BND R_L4 R_L8 R_Y4 S_L4 S_L5 S_L6 S_L7 S_L8 S_Y4 S_Y5 S_Y6 S_Y7 S_Y8 XS
W4_const   BND R_Y4 S_Y4
W4_drop    R_Y4 S_Y4 XS
W5_const   BND R_L4 R_Y4 R_Y5 S_L4 S_Y4 S_Y5
W5_drop    BND R_L4 R_Y4 R_Y5 S_L4 S_Y4 S_Y5 XS
W6_const   BND R_L4 R_L5 R_Y4 R_Y5 R_Y6 S_L4 S_L5 S_Y4 S_Y5 S_Y6
W6_drop    R_Y4 R_Y6 S_L4 S_L5 S_Y4 S_Y5 S_Y6 XS
W7_const   BND R_L4 R_L5 R_L6 R_Y4 R_Y5 R_Y6 R_Y7 S_L4 S_L5 S_L6 S_Y4 S_Y5 S_Y6 S_Y7
W7_drop    R_Y4 R_Y7 S_L4 S_L5 S_L6 S_Y4 S_Y5 S_Y6 S_Y7 XS
W8_const   BND R_L4 R_L5 R_L6 R_L7 R_Y4 R_Y5 R_Y6 R_Y7 R_Y8 S_L4 S_L5 S_L6 S_L7 S_Y4 S_Y5 S_Y6 S_Y7 S_Y8
W8_drop    R_Y4 R_Y8 S_L4 S_L5 S_L6 S_L7 S_Y4 S_Y5 S_Y6 S_Y7 S_Y8 XS
c9_sign    E1_9 S_L4 S_L5 S_L6 S_L7 S_L8 S_Y4 S_Y5 S_Y6 S_Y7 S_Y8 TB
cS_drop    E1_9 R_L4 R_L5 R_L6 R_L7 R_L8 R_Y4 S_L4 S_L5 S_L6 S_L7 S_L8 S_Y4 S_Y5 S_Y6 S_Y7 S_Y8 TB XS
e1_sign    E1_9 R_Y4 S_L4 S_L5 S_L6 S_L7 S_L8 S_Y4 S_Y5 S_Y6 S_Y7 S_Y8 XS
l8_alpha   E1_9 R_L4 R_Y4 S_L4 S_L5 S_L6 S_L7 S_L8 S_Y4 S_Y5 S_Y6 S_Y7 S_Y8 XS
```

Stage B and C, parts `cf rd4 reduce mq` (`sym` for cmg_sign, e0_hk); the base `baseC` fires SB and C0:

```
baseA      (none)
baseC      C0 SB
c0_N2      C0 MQ RD7 SB
c0_wrong   C0 MQ SB
c0c_shift  C0 C0c MQ SB
cf_L3      C0 C0c CF LN2 RD3 RD6 RD7 SB
cf_Y3      CF RD2 SB
cmg_sign   CMG
e0_hk      E0_9
ln2_leak   C0 LN2 RD7 SB
ma_drop    C0 MA RD7 SB
ns_sign    C0 MQ NS SB
rd_B       C0 LN2 RD6 RD7 SB
rd_Om6     C0 LN2 RD1 RD7 SB
rd_kit     C0 RD4 SB
rd_master  C0 MQ SB
rd_step    C0 LN2 RD2 RD6 RD7 SB
rd_w7      C0 RD1 RD3 RD3n SB
rel_row    C0 LN2 RD7 REL SB
tab_entry  C0 MQ RD7 SB
tr_K3      C0 LN2 MQ RD7 SB TR
tr_N2      C0 MQ RD7 SB TR
```

### A2 (after the runs of record, before step F)

Written before #315's `omega7.md` and `order9.py` were opened.

**Runs of record** (code b452727 for the runs; the diagnostics below are `omega7_g9_diag.py`, `omega7_g9_diag_sb.py`, added after, at the commit named in the closing comment).
- `ctl_*`: 46 runs on `--cgrid` (24 stage A, 22 stage B/C, the 2 bases, `sym` only for cmg_sign and e0_hk). All 46 fired exactly the declared sets of A1, with the declared exit codes and empty stderr (baseA exit 0; the others exit 1).
- `run_01_nominal` (EGRID, `sym rules stageA cf rd4 reduce`): 41 checks, 3 failed: SB, C0 (as declared in A1) and **RD6** (28.5 digits, bar 30). Everything else passed, among them RD1 49.5, RD3n 48.3, REL 48.7, RD7 48.7 (bar 40).
- `run_02_masters` (N 80, 145 digits, `reduce nonum mq`) and `run_03_masters2` (N 76): the same three checks failed (SB, C0, RD6; RD6 runs on EGRID in both); MQ passed on both grids: 116.3 and 110.7 digits at lt*th*C^3 (bar 100), the constants Jn2, Jn3, Jmx at 118.9 to 119.9 and 113.3 to 114.3.

**RD6 failed as declared.** It is not repaired and its bar is not changed. Post hoc diagnostics, kept as logs `diag_01` .. `diag_04`, not declared checks:
- The constants Jn2, Jn3, Jmx that RD6 takes from the grid's own quadrature agree with their closed forms to 49.5, 47.6, 49.1 digits on EGRID; RD6 with the closed forms gives the same 28.5. They are not the cause.
- RD6 at N 40, w 1/2, dps 140, by V: 5.8 (V 8), 12.0 (10), 20.3 (12), 30.5 (14), 41.5 (16), 28.4 (18), 11.7 (20), 0.0 (24). Raising the working precision to 200 and 300 digits changes nothing at V 18, 20, 24; N 60 gives 29.4 at V 18; N 80, w 1/4, V 34 gives 0.0. From V 16 the discrepancy grows in proportion to u = tan(theta) at the cutoff, with a coefficient near 1e-90 that does not depend on dps. The cause is not established. The checks that compare the reduction with the hierarchy on the same grid (RD7 48.7, REL 48.7, RD3n 48.3) do not show it.

**SB, post hoc.** The 12 terms of the sum of the boundary terms (diag_05) are in q, pi, zeta(3) and Jmx. With Jmx replaced by its value -49 pi^5/1440 (the table's 2<C^2> - <lt^4>, MQ 119.9 digits) the sum is 0 exactly (sympy). SB as declared (Jmx a free symbol) still fails and is reported as failed.

**Step F** is made from `omega7.md` and `order9.py` of `wip/i315-omega7` (a04a7a3): Omega_7 and f_8 coefficient by coefficient (rational coefficients in ln 2, pi, zeta(3), zeta(5), zeta(7), zeta(5,3)) and numerically at the digits the reduction reaches; the coefficient of zeta(5,3) in f_8 against -2^12 * 101. A difference is reported, not reconciled.

### A3 (after step F)

Written after the comparison was made. `omega7_g9_stepF.py` and `omega7_g9_stepF_num.py` were written after `omega7.md` of `wip/i315-omega7` (a04a7a3) was read for its closed forms of f_8 and Omega_7, and after the `Omega7 =` lines of its `order9_output.txt` were located; `order9.py` was not used. The comparison is the one A2 declared: monomial by monomial in sympy, the zeta(5,3) coefficient against -2^12 * 101, and numerically at the reduction's digits. No criterion was changed.

- Logs: `stepF_01.log` (symbolic, 0 differing monomials), `stepF_02_mutations.log` (3 mutations, each fires), `stepF_03_numeric.log` (200 digits: 215.7), `stepF_04_numeric570.log` (570 digits: 585.2, limited by #315's 576 printed decimals).
- Two logs were **overwritten by my own reruns** (a `tee` to the same name): the first `stepF_01.log` held a traceback of the parser (the character class of the superscripts missed the two and the three; `ValueError: String "²2" does not denote a Number`), the first `stepF_02_mutations.log` held three tracebacks from a shell loop that passed no arguments (zsh does not split `$m`). Neither held a result.
- `stepF_02_mutations.log`: the header of the mutation `md_drop` says the term was removed from the f_8 display; the first occurrence of the term in the copy of `omega7.md` is in the Omega_7 display, and the output shows exactly that (Omega_7 differs in one monomial, f_8 in none). The header is wrong, the output is right; the log is not edited.
- `ctl_summary_01.log` is a mistaken invocation (it compared the controls with `declared_fired.json`, whose entries are objects, and so reports 0 of 46). `ctl_declared_lists.json` is `jq 'map_values(.fired)' declared_fired.json`; `ctl_summary_02.log` is the comparison: 46 of 46 on target, `baseA` exit 0, `baseC` failing {C0, SB}.
- `graph_rd6.py` draws `rd6_by_V.svg` from `diag_01` .. `diag_04` (`graph_01.log`); `data_graphs.py` is the canonical copy of the arriba graph-data skill, unchanged.
- **Runnable mutations and exit codes.** The mutations of `stepF_02_mutations.log` were made by editing copies of the inputs, which is not runnable from the repository. `omega7_g9_stepF.py` then got `--mutate=md_coeff|md_drop|log_coeff` (the same three, in memory), and `stepF_05_*` are the runs of that version; it still exited 0 when the comparison differed (the first of them reports differences with exit 0). The script was then changed to exit 1 on any differing monomial or a zeta(5,3) coefficient other than -2^12 * 101, and `stepF_06_*` are the runs of record: `base` exit 0 (`RESULT: equal ...`), `md_coeff`, `md_drop`, `log_coeff` exit 1, each reporting the differing monomials, stderr empty. `stepF_01` .. `stepF_05` are kept; `stepF_01` .. `stepF_04` (the numeric ones included) are not repeated, the numeric scripts being unchanged.
- **Numeric comparison, bar and mutations.** `omega7_g9_stepF_num.py` first printed the agreement without a pass criterion (`stepF_03`, `stepF_04`). It now exits 1 below min(dps, printed decimals) - 5 digits, and has `--mutate=shift` (value moved by 10^-(dps-60)) and `--mutate=z53conv` (zeta(5,3) evaluated as zeta(3,5)). Runs of record `stepF_07_*`: base at 200 digits 215.7 (bar 195, exit 0) and at 570 digits 585.2 (bar 565, exit 0); `shift` 147.4 and `z53conv` 2.6, both exit 1, stderr empty. The bar was set after the first two runs had printed 215.7 and 585.2; it is a bar on the evaluation's own digits, not tuned to them.
- `ctl_summary_02.log` has one extra row, `summary_01 ... CRASH`: the prefix `ctl` also matches `ctl_summary_01.rc`, my own file. It is not a control. The 46 control rows are all on target (45 exit 1, `baseA` exit 0).
