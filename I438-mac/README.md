# I438-mac: SB and C0 of #379 restated with Jn2, Jn3, Jmx at their closed forms

Machine: the coordinator's Mac (Apple M5, macOS, 32 GB, shared and loaded; `~/Source/negative-mass/.venv`, Python 3.14, mpmath, sympy). At most 2 processes of mine, `nice -n 10`.
Runner `negative-mass-mac-i437-me` (Claude Code, account claude-me), started by the coordinator over hc.
Issue: https://github.com/nmoinvaz/negative-mass/issues/438 ("Restate #379's SB and C0 with the constants at their closed forms"), a follow-up of https://github.com/nmoinvaz/negative-mass/issues/379.
Worktree `~/Source/negative-mass-i437`, branch `wip/i437-g9-followups` (from origin/main e56e5c7, which carries #379).

## What this folder holds

Logs (`*.log`, `*.err`, `*.rc`) of the restated checks and their controls. Reruns are numbered (`dev_NN`, `run_NN`, `ctl_*`); nothing is overwritten.

## Task and inputs

Quoted from the issue: declare Jn2, Jn3, Jmx at their closed forms (table, MQ 119.9 digits) and rerun the reduction; **ΣB = 0 exactly in sympy with no free symbol; a perturbed Jmx fires.**
Inputs, all from #379 and #378: the reduction's scripts `omega7_g9*.py` (imported, read-only; the chain, the 190 integrations by parts and the boundary terms are rebuilt in each run, nothing cached in a run of record),
`table_270.json` of `I378-mac`, and the true values of the constants at the upper end:

| constant | meaning | closed form declared here |
|---|---|---|
| Jmx | MX(π/2) = ∫₀^{π/2}(2C² − lt⁴) dθ = 2⟨C²⟩ − ⟨lt⁴⟩ | −49π⁵/1440 (from the table: 2·π⁵/360 − 19π⁵/480) |
| Jn2 | N2(π/2) = ∫₀^{π/2} K₂ dθ | π⁴/240 − c₀, c₀ = N2_tr(0) = −S₂,₂(−1)/4 − S₁,₃(−1)/2 |
| Jn3 | N3(π/2) = ∫₀^{π/2} K₃ dθ | −c₃ − π²ζ(3)/16 + 105ζ(5)/128, c₃ = (3/2)S₂,₃(−1) |
| Jnl | NL(π/2) = ∫₀^{π/2} lt K₂ dθ | none declared: it must not occur (JNL0) |

Known beforehand, from #379's post hoc diagnostic (`diag_05_sb`): the 12 terms of ΣB sum to 0 with Jmx = −49π⁵/1440, and the six terms carrying Jmx are the only ones with a constant. This task states that check **before** it is run here, with bars and controls.
No number of #315 is used.

## Checks and bars (declared before the first run of this task)

Script `notes/wormhole_largeD/omega7_g9_followups_438.py`, run from that directory. Exit status 1 when a check fails. Controls: `--mutate=NAME`, one fresh process each. Every check prints PASS or FAIL with its numbers.

| id | check | bar |
|---|---|---|
| JT | Jmx from the table, 2·tab[C²] − tab[lt⁴], equals −49π⁵/1440 | sympy difference 0 |
| K1 | the three closed forms against `mp.quad` of their defining integrals at 60 digits: Jmx = ∫(2C² − lt⁴), Jn2 = ∫K₂ (closed form of K₂), Jn3 = ∫(π/2 − φ) lt³ dφ (exchange of the order of integration); c₀, c₃ from the Nielsen routine of #379 (NS planted there) | each ≥ 45 digits |
| PL1 | planted: the substitution routine of this script applied to p₁ = (Jmx + 49π⁵/1440)(q + 1) gives 0, and to p₂ = p₁ + (q + 1)π⁵/1000 gives (q + 1)π⁵/1000 | exact, both |
| SB1 | ΣB (the 190 boundary terms B[F], 12 terms before substitution) with Jn2, Jn3, Jnl, Jmx at the declared forms: **0 exactly in sympy, no free symbol** | expand = 0 and free_symbols = ∅ |
| SBS | ΣB = (Jmx − Jmx*)·P exactly, with P ≠ 0 a polynomial in q, π, ζ(3) and Jmx* the declared form (so ΣB = 0 holds for that value of Jmx and for no other) | sympy difference 0, P ≠ 0, ∂ΣB/∂Jmx = P |
| JNL0 | the coefficient of Jnl is 0 in ΣB and in the total ΣB + const + Σ red⟨·⟩ of #379's stage C | exact |
| C0r | C0 restated: in that total with the declared forms of Jn2, Jn3, Jmx, **no Jn symbol is left, the coefficients of c₀ and c₃ are 0, and the only free symbols are q, π, ζ(3), ζ(5), ζ(7), ζ(5,3), w7** | exact |
| LN2r | f₈ from that total (Ω₇ = total(w7 = 0)/4π, f₈ as in #379) is free of ln 2 | ∂f₈/∂q = 0 |

The failed forms of #379 stay failed in #379's record: SB (ΣB = 0 with the constants free) and C0 (the coefficients of Jn2, Jmx in the total vanish) are not rerun as such; their restated forms are SB1, SBS, C0r. The coefficients of Jn2 and Jmx that C0 reported are printed as INFO.

## Controls (`--mutate=NAME`), each run in development before its declared set of firing checks is written (A1)

| name | what it breaks |
|---|---|
| jmx_pert | Jmx* + π⁵/1000 |
| jmx_sign | Jmx* = +49π⁵/1440 |
| jmx_tab | the table's lt⁴ entry + π⁵/480 (before JT) |
| jn2_pert | Jn2* + π⁴/480 |
| jn3_pert | Jn3* + π²ζ(3)/16 |
| c0_shift | Jn2* = π⁴/240 − 2c₀ |
| sb_drop | one term of ΣB dropped (12544π⁷q/135) |
| sub_skip | the substitution routine leaves Jmx free (the declared form of #379) |
| jnl_leak | Jnl added to the total with coefficient 1 |

Rule of this task: a failed check is reported, not repaired; no bar is changed after seeing data.

## A1. Declared firing sets (written after the development runs `dev_02_*`, before any run of record)

Development runs (`dev_01_base` and `dev_02_<name>`, chain weights from `I379-mac/chain_weights_cache.pkl`, one fresh process each) gave, for the script as it stands:

| control | checks that fire |
|---|---|
| (none) | none: 9 of 9 PASS |
| jmx_pert | JT, PL1, K1, SB1, SBS, LN2r |
| jmx_sign | JT, PL1, K1, SB1, SBS, LN2r |
| jmx_tab | JT, C0r, LN2r |
| jn2_pert | JT2, K1 |
| jn3_pert | JT2, K1 |
| c0_shift | JT2, K1, C0r |
| sb_drop | SB1, SBS, LN2r |
| sub_skip | PL1, SB1, C0r, LN2r |
| jnl_leak | JNL0, C0r |

These sets are what the runs of record must reproduce: a control of record that fires a different set is a failure of this task, reported as such. Each check fires under at least one control: JT (jmx_pert, jmx_sign, jmx_tab), JT2 (jn2_pert, jn3_pert, c0_shift), PL1 (jmx_pert, jmx_sign, sub_skip), K1 (jmx_pert, jmx_sign, jn2_pert, jn3_pert, c0_shift), SB1 and SBS (jmx_pert, jmx_sign, sb_drop; SB1 also sub_skip), JNL0 (jnl_leak), C0r (jmx_tab, c0_shift, sub_skip, jnl_leak), LN2r (jmx_pert, jmx_sign, jmx_tab, sb_drop, sub_skip).

Blind spots, found in development and kept as declared: C0r and LN2r do not fire under jn2_pert or jn3_pert. A shift of Jn2 by π⁴/480 moves only the π⁹ coefficient of f₈, so f₈ stays free of ln 2; Jn3 does not enter the total (coefficient 0). The values of Jn2 and Jn3 are guarded by JT2 (translation of N2, N3) and K1 (quadrature), not by C0r or LN2r. C0r does not fire under jmx_pert or jmx_sign: it tests which symbols are left, not their values; the value of Jmx is guarded by JT, K1, SB1, SBS. The table-side control jmx_tab does not reach SB1 (the declared Jmx* is not read from the table), only JT, C0r, LN2r.

Run of record: `python omega7_g9_followups_438.py` without `--chain-cache` (fresh chain, `run_01_nominal.log`). Controls of record: each `--mutate=` with `--chain-cache=<I379-mac pickle>` (no mutation of this script touches the chain; the cache holds only the chain's weights), `ctl_<name>.log`.

## A2. Runs of record (script commit b64d8e9, unchanged since A1)

- `run_01_nominal` (fresh chain, 3 min 44 s, 03:14:10 to 03:17:54 on 2026-11-29): exit 0, **9 checks, 0 failed**: JT, JT2, PL1, K1 (Jmx 53.7, Jn2 61.0, Jn3 59.9 digits), SB1, SBS, JNL0, C0r, LN2r.
- SB1: ΣB, 190 boundary terms, 12 before the substitution, is 0 exactly in sympy with the declared closed forms; free symbols none. SBS: ΣB = (Jmx − Jmx*)·P, P = −512 q(−16π²q − 16π² − 121q³ − 288q² − 384q + 480ζ(3))/3, remainder 0.
- INFO, the coefficients of #379's C0 (declared 0 there, not 0): Jn2 −100352π⁵/45, Jn3 0, Jnl 0, Jmx a nonzero polynomial in q, π, ζ(3). After the closed forms are substituted c₀ and c₃ drop out (C0r), the slope in w7 is −4π, the coefficient of ζ(5,3) in f₈ is −413696.
- Controls of record, nine, one fresh process each with the chain cache: every one exits 1 and fires exactly its declared set (A1); `ctl_summary_01.txt` lists record against development.
- Nothing failed; no bar was changed. The blind spots of A1 stand: C0r and LN2r do not see Jn2, Jn3 value shifts, C0r does not see a Jmx value shift.
