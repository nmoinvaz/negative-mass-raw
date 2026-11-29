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
