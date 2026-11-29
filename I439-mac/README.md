# I439-mac: which masters carry ζ(5,3) into f₈'s coefficient −2¹²·101

Machine: the coordinator's Mac (Apple M5, macOS, 32 GB, shared and loaded; `~/Source/negative-mass/.venv`, Python 3.14, mpmath, sympy). At most 2 processes of mine, `nice -n 10`.
Runner `negative-mass-mac-i437-me` (Claude Code, account claude-me), started by the coordinator over hc.
Issue: https://github.com/nmoinvaz/negative-mass/issues/439 ("Tabulate which masters carry ζ(5,3) into f₈'s coefficient −2¹²·101"), a follow-up of https://github.com/nmoinvaz/negative-mass/issues/379. Depends on #379 and #378.
Worktree `~/Source/negative-mass-i437`, branch `wip/i437-g9-followups`.

## What this folder holds

Logs, the contribution tables (`contrib_*.json`, `.csv`) and their controls. Reruns are numbered (`dev_NN`, `run_NN`, `ctl_*`); nothing is overwritten.

## Task and layers

Quoted from the issue: list which of the 38 masters of I_final carry ζ(5,3) and their contributions to −413696; **a table of contributions summing to −413696 exactly; a changed master coefficient fires.**

Two layers, both tabulated:

| layer | items | what a contribution is |
|---|---|---|
| A | the 38 monomials of I_final left after the 102 odd relations (`red` of #379's stage C) | a_m = α_m/4, where [ζ(5,3)](c_m⟨m⟩) = α_m π + β_m q at w7 = 0 |
| B | the even masters of the table (#378's `table_270.json`) that the translation of those monomials uses | b_n = Σ_m α_mn/4, α_mn from [ζ(5,3)](c_m t_mn tab[n]) |

Here c_m is the coefficient of m in `red` (a polynomial in q, π, ζ(3), ζ(5), ζ(7), w's), t_mn the coefficient of master n in the translation `mv_terms(m)` (N2, N3 as the translations with c₀ = c₃ = 0, which cancel in the total, C0c of #379), ⟨m⟩ = Σ_n t_mn tab[n] (odd monomials by their elementary values) and Jn symbols at the closed forms of #438. ΣB and the constant `const` of the relations are polynomials in the ring PR, which has no ζ(5,3) generator: they carry none.
f₈'s ζ(5,3) coefficient is that of Ω₇ (Ω₇ = total(w7 = 0)/4π; Ω₀..Ω₆ have weight ≤ 7 and carry none). The α/4 normalization is the 1/(4π) with the π divided out.
The integrand has weight 9 and ζ(5,3) weight 8, so the ζ(5,3) part of every item is (α π + β q)·ζ(5,3) with rational α, β (no other symbol has weight 1); the script asserts that form for every item. The q-terms must cancel in the total (LN2).

## Checks and bars (declared before the first reading of a contribution)

Script `notes/wormhole_largeD/omega7_g9_followups_439.py`, run from that directory; imports #379's and #438's modules read-only. Exit status 1 when a check fails.

| id | check | bar |
|---|---|---|
| PL1 | planted aggregation: the routine that sums contributions applied to a synthetic `red` of three monomials and a synthetic translation with hand-computed ζ(5,3) content, per item and in total | exact (sympy Rational) |
| PL2 | planted through the real path: the table's ζ(5,3) coefficients replaced by distinct primes on a fixed subset, all other entries unchanged; Σ of the layer-A and layer-B contributions equals the ζ(5,3) coefficient of the assembled total (#438's route) | exact, both layers |
| T0 | the table: ζ(5,3) occurs in 98 of the 124 weight-8 entries and in none of weight ≤ 7 (#378's count), at first power only, with a rational coefficient | counts equal, exact |
| T1 | layer A: Σ_m a_m = −413696 = −2¹²·101 | exact Rational |
| T2 | layer B: Σ_n b_n = −413696 | exact Rational |
| T3 | the assembled route: [ζ(5,3)] of Ω₇ from the full total (ΣB + const + Σ c_m⟨m⟩, constants at their closed forms) = −413696, and = −2¹²·101 | exact |
| T4 | the q-terms and every other symbol in the ζ(5,3) part cancel in the total (Σ over items of the coefficient of q·ζ(5,3) = 0; the ζ(5,3) part of the total is −413696·4π·ζ(5,3) and nothing else) | exact |
| T5 | no master is missing from the table, and every master with a contribution is of weight 8 | exact |
| T6 | the tables are complete: every item with a nonzero contribution is printed with its exact contribution, its prime factorization and its share of −413696 | listing equals the sum (T1, T2) |

Not claimed: any explanation of the factor 101. The factorizations and shares are reported; whether 101 arises from one master or only from the sum is read off the table and stated as such.

## Controls (`--mutate=NAME`)

Each is run in development before its declared set of firing checks is written (A1).

| name | what it breaks |
|---|---|
| tab_z53 | the table's ζ(5,3) coefficient of the master with the largest \|b_n\| changed by +1 (the master is chosen by the script from the unmutated pass) |
| red_coef | the `red` coefficient of the monomial with the largest \|a_m\| multiplied by 2 |
| drop_master | that master left out of layer B |
| norm | the division by 4 replaced by a division by 2 |
| item_dup | that monomial listed twice in layer A |

Rule of this task: a failed check is reported, not repaired; no bar is changed after seeing data.

## A0. Amendment after the first development run (`dev_01_base`, before any contribution was read)

`dev_01_base` passed PL1 and stopped in the table survey (T0) on an assertion of the script: the coefficient of ζ(5,3) of the master `C*D3*K2` is −11π/40, not rational. The declaration of T0 above says "with a rational coefficient"; that clause was a slip in the bookkeeping of weights (the integrand of a weight-8 master has weight 8 and its value weight 9, so its ζ(5,3) coefficient carries one factor π; the same bookkeeping is what gives every item the form απ + βq). Nothing in the table of contributions had been read.
T0 is kept as declared: the script now evaluates the clause and T0 fails by the number of carriers whose coefficient is not rational, reported as failed. The shape actually expected is declared here as a new check, **T0b**: the coefficient of ζ(5,3) in each carrier is απ with α rational and nonzero (no q). The counts clause of T0 (98 of 124, none below weight 8, first power) is unchanged. No other bar changed. `dev_01_base.*` stay as they are; the next development run is `dev_02_base`.

Second slip, same cause (`dev_02_base`, stopped in PL2 before any contribution was reported): the planted coefficients of PL2 were rational primes; the coefficient of ζ(5,3) in a carrier is απ, so PL2 now plants prime·π on every second carrier (0 on the others) and keeps the shape of the table. The rest of PL2 is as declared. `dev_02_base.*` stay; the next development run is `dev_03_base`.

## A0b. Amendment after the development runs `dev_04_*` (control `tab_z53`, before the declared firing sets A1)

`tab_z53` as declared (+1 on the ζ(5,3) coefficient of the master) leaves the shape απ of the table, so `split_pq` stops the run with an AssertionError (`dev_04_tab_z53`, exit 1, no check printed after T0b). A crash is not a firing check. The control is redefined as **+π on that coefficient** (the shape α·π is kept: α changes by 1). The run with +1 stays as `dev_04_tab_z53.*`; the development run of the redefined control is `dev_05_tab_z53`. No check or bar changes. The other four controls ran as declared (`dev_04_red_coef`, `dev_04_norm`, `dev_04_item_dup`, `dev_04_drop_master`).

## A0c. Amendment: six further controls and the position of T5 (after `dev_06_*`, before the declared firing sets A1)

`dev_05` and `dev_06` showed that PL1, PL2, T0b, T4, T5 and T6 had no control that fires them. Six controls are added (the script, not a bar, changes; no declared bar is touched):

| name | what it breaks |
|---|---|
| shape_q | the table's ζ(5,3) coefficient of the largest carrier + q (a ln 2 term in the coefficient) |
| shape_rat | that coefficient + 1 (a rational, not a multiple of π) |
| w7_master | π·ζ(5,3) added to a weight-7 master used by the translation (`lt*th*C*D3`) |
| tab_missing | the entry of the largest carrier deleted from the table |
| agg_dup | the aggregation routine counts the first master of layer B twice |
| list_drop | the first row of the layer-A listing dropped before it is printed |

Two script changes, both found by these controls (`dev_06_w7_master` crashed in `split_pq`, `dev_07_tab_missing` crashed with a KeyError after T5 had fired):
- T5 (declared: no master missing from the table, every master with a contribution of weight 8) is evaluated before any contribution is formed. A missing master stops the run after T5 is printed. A contribution whose ζ(5,3) part is not απ + βq is reported as a failed T4 and stops the run (it was an AssertionError).
- `dev_07_*` is the run with the first of these changes; `dev_08_*` is the run with both, over the base and all twelve controls. The firing sets of A1 are those of `dev_08_*`.

T0 fails as declared in every run, base included (the coefficients are απ, not rational; A0). Every firing set below therefore contains T0.

## A1. Declared firing sets (written after `dev_08_*`, before any run of record)

`dev_08_*`: the script as it stands (one fresh process each, chain weights from `I379-mac/chain_weights_cache.pkl`), the base and the eleven controls (the five declared and the six of A0c). Every run exits 1 because T0 fails as declared (A0). The "checks" count is smaller where the run stops early (the stop is part of the declared behavior).

| control | checks that fire | run stops after |
|---|---|---|
| (none) | T0 | no: 10 checks |
| tab_z53 | T0, T1, T2, T3 | no |
| red_coef | T0, T1, T2, T3 | no |
| drop_master | T0, T2, T3 | no |
| norm | T0, T1, T2, T3 | no |
| item_dup | T0, T1, T3 | no |
| shape_q | T0, T0b, T4 | no |
| shape_rat | T0, T0b | T0b (3 checks) |
| w7_master | T0, T4, T5 | T4 (5 checks) |
| tab_missing | T0, T5 | T5 (4 checks) |
| agg_dup | T0, PL1, PL2, T2, T3 | no |
| list_drop | T0, T6 | no |

Each check fires under at least one control: PL1 and PL2 (agg_dup), T0b (shape_q, shape_rat), T1 (tab_z53, red_coef, norm, item_dup), T2 (tab_z53, red_coef, drop_master, norm, agg_dup), T3 (tab_z53, red_coef, drop_master, norm, item_dup, agg_dup), T4 (shape_q, w7_master), T5 (w7_master, tab_missing), T6 (list_drop). T0 fires in every run and so separates nothing: its counts clause (98 of 124, none below weight 8, first power) is not broken by any control. That is a blind spot, kept as declared.

Other blind spots: `red_coef` is seen by T3 only because it changes the layers and not the assembled total (T3 compares the layers to the total); `item_dup` is not seen by T2 (it duplicates a layer-A item) and `drop_master` is not seen by T1 (it removes a layer-B master). PL2 and PL1 do not fire under any table-side control (they run on planted inputs).

The numbers of the base run (`dev_08_base`), before the runs of record: layer A (10 nonzero monomials of the 38), layer B (17 masters with a nonzero contribution of the 18 carriers used by the translation, all of weight 8) and the assembled total each give −413696 exactly; the q-parts are 0; the coefficients of ζ(5,3) in the table are α·π with α from −81/10 to 81/5.

The runs of record: `run_01_nominal` (fresh chain, `--out=` this folder: `contrib.json`, `contrib_A.csv`, `contrib_B.csv`) and `ctl_<name>` with `--chain-cache=I379-mac/chain_weights_cache.pkl`. A control of record that fires a different set is a failure of this task.

## A2. Runs of record (script commit 01296ba, unchanged since A1)

- `run_01_nominal` (fresh chain, 144 s, finished 03:40 on 2026-11-29): exit 1, **10 checks, 1 failed: T0**. T0 fails by its declared counts clause, as in every run since A0: the table has ζ(5,3) in 98 of its 124 weight-8 entries, none below weight 8, but the coefficients are α·π with α rational (−81/10 … 81/5), not rational. T0b states the corrected form and passes 98 of 98. The bar was not changed.
- The three routes agree exactly: layer A (38 monomials of I_final, 10 nonzero) −413696, layer B (18 even masters carrying ζ(5,3), 17 with a nonzero net) −413696, assembled total −413696 = −2¹²·101, q-parts 0 in all three (T1, T2, T3, T4). The listings in `contrib_A.csv` (10 rows) and `contrib_B.csv` (17 rows) sum to the same (T6).
- Controls of record, eleven, one fresh process each with the chain cache: every one exits 1 and fires exactly the set of A1, including where the run stops early (`ctl_summary_01.txt` lists record against `dev_08`; all eleven equal).
- Blind spots of A1 stand: T0 separates no control; `red_coef` is seen only by T3; `item_dup` is not seen by T2; `drop_master` is not seen by T1. No single row of either table carries the factor 101; it appears only in the sum.
