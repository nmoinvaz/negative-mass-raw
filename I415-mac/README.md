# I415-mac: the two weight-7 masters the extended ring determines, traced by hand and checked by sympy

Machine: the coordinator's Mac (Apple M5, macOS, shared and loaded; `~/Source/negative-mass/.venv`, mpmath, sympy). At most 2 processes of mine, `nice -n 10`.
Runner `negative-mass-mac-i415-me` (Claude Code, account claude-me), started by the coordinator over hc.
Issue: https://github.com/nmoinvaz/negative-mass/issues/415 ("Trace the two weight-7 masters #378's extended ring determines"). Worktree `~/Source/negative-mass-i415`, branch `wip/i415-weight7-trace` (from main e7a9b55).
Script (not in this folder): `notes/wormhole_largeD/omega7_weight7_trace.py`, imports `order9_reduce_mv.py` read-only. Input data: `../I378-mac/masters_145.json` (143 digits, grid 80/145) and `masters_150.json` are read, not copied.
Reruns are numbered (`run_NN`, `ctl_NN_*`); no log is overwritten. Dev runs of every mutation were made before this README (their firing sets are below).

## What this folder holds

Logs, return codes and the output of the script that writes out, by hand, the relations of #378's extended ring that give ⟨lt³θK₂⟩ and ⟨lt⁴P₁₂⟩ from ⟨lt⁴D₃⟩ and ⟨lt⁴θC⟩, and checks each against the solver's output (sympy, exact) and against `masters_145.json` (numerics, 100+ digits).
Notation: ⟨F⟩ = ∫₀^{π/2} F dθ; lt = ln(2 cos θ); C = Cl₂(π − 2θ), D₃ = Cl₃(π − 2θ) + ¾ζ(3), K₂ = ∫₀^θ lt², P₁₂ = Re S₁,₂(−e^{2iθ}); the constants are π, ζ(3), ζ(5), ζ(7).

## The relations (written by hand in the script; the note gives the derivation)

With the typed names f0 = ⟨lt³θK₂⟩, f1 = ⟨lt⁴P₁₂⟩, f2 = ⟨lt⁴D₃⟩, f3 = ⟨lt⁴θC⟩ the solver (extended ring) has

- (A) f0 = f2/8 + f3/4 + π³ζ5/8 + 91π⁵ζ3/15360 − 9πζ7/2
- (B) f1 = f2/2 − f3 + 19π⁵ζ3/3840
- (C) f0 = f1/4 + f3/2 − 9πζ7/2 + π³ζ5/8 + 3π⁵ζ3/640 (A = B + C)

The planned derivation: the pointwise identity G = θC + P₁₂ − D₃/2 ≡ ζ(3)/8 on [0, π/2] (G′ = 0, G(0) = G(π/2) = ζ(3)/8) gives ⟨hG⟩ = (ζ(3)/8)⟨h⟩; with h = lt⁴ this is (B); with h = lt²θ² and the old ring's ten-row certificate for ⟨lt²θ²G⟩ it is (C); the extended ring reaches the identity through its primitives Q₁₄, Q₂₃ (the six rows F = (θC | P₁₂ | D₃)·(Q₁₄ | Q₂₃)).

## Checks and bars

Each check can fail; each has a mutation below that fires it. The exact checks have no bar (equal or not). Numeric bars are for the nominal run.

| id | check | bar |
|---|---|---|
| D1 | typed derivatives of θ, C, D₃, G₄, K₂, P₁₂, Q₁₄, Q₂₃ = the solver's table | exact |
| D2 | G′ = 0 from the typed table | exact |
| D3a | typed values at π/2 = the solver's | exact |
| D3b | G(π/2) = G(0) = ζ(3)/8 from the typed values | exact |
| D4 | |G − ζ(3)/8| at θ = 0.3, 0.7, 1.1, 1.4 from the definitions (Clausen functions; S₁,₂ by its Nielsen form, itself compared with its integral definition), 120 digits | 1e-100 |
| B1 | typed ⟨lt⁴⟩ = 19π⁵/480, ⟨lt²θ²⟩ = 11π⁵/1440, ⟨θ⁴⟩ = π⁵/160 = the solver's Beta table | exact |
| B2 | the same by `mp.quad`, 120 digits | 1e-100 |
| H1 | typed holomorphic blocks f, L₂, L₄, S₁₂ = the solver's | exact |
| R1 | the ten typed rows of the certificate (4 mean value, 6 IBP) = the solver's rows | exact |
| R2 | the ten rows with the typed multipliers sum to ⟨lt²θ²G⟩ + (2/3)f0 − (1/6)f1 − (1/3)f3 − c_E, c_E = −3πζ7 + π³ζ5/12 + 47π⁵ζ3/11520 | exact |
| R3 | solving ⟨lt⁴G⟩ = (ζ3/8)⟨lt⁴⟩ and ⟨lt²θ²G⟩ = (ζ3/8)⟨lt²θ²⟩ for f0, f1 gives the typed (A), (B), (C) | exact |
| R4 | the extended ring's `S.known` for lt³θK₂ and lt⁴P₁₂ = typed (A), (B); free there: lt⁴D₃, lt⁴θC | exact |
| R5 | #377's four closed forms (`omega6_masters.md`) make (A), (B), (C) identities | exact |
| R6a | the ten typed rows against `masters_145.json` | 1e-100 |
| R6b | (A), (B), (C) and ⟨lt²θ²G⟩ − (ζ3/8)⟨lt²θ²⟩ against `masters_145.json` | 1e-100 |
| R7 | (A), (B), (C) by direct quadrature of the definitions of the four masters (no solver, no JSON), 36 digits | 1e-28 |
| N1 | the six typed rows F = (θC \| P₁₂ \| D₃)·(Q₂₃ \| Q₁₄) = the solver's | exact |
| N2 | rows (1, 1, −1/2) of each family sum to Q′G with G′ = 0 | exact |
| N3 | N1 = ⟨(lt⁴ − 6lt²θ² + θ⁴)G⟩ = 0 and N2 = ⟨P₁₃G⟩ = 0 with the old ring's values give (A) and (C) | exact |
| N4 | the same two combinations against `masters_145.json` | 1e-100 |
| N6 | the six typed rows of the extended ring against `masters_145.json` (added by A1) | 1e-100 |
| N5 | (A), (B) independent: the old ring's four free masters reduce to the extended ring's two | exact rank 2 |

What the numeric bars mean: the two stored grids agree to 1e-118 on the masters used (checked on θ⁵C, θ⁴P₁₂, θ⁴D₃: 1e-118), so 1e-100 is a bound on roundoff of the stored quadrature, not on a fit. R7 is an independent 36-digit quadrature; its bar 1e-28 is a bound on that quadrature's error.

## Mutations (each changes one typed coefficient) and the checks each must fire

Firing sets computed in development (before this README, with A1 applied); a mutation firing a different set, or none, is reported.

| mutation | what is changed | fires |
|---|---|---|
| `der_C` | C′ = 3 lt instead of 2 lt | D1, D2, R1, R2, R6a, N1, N2, N6 |
| `G_coef` | D₃/3 in G instead of D₃/2 | D2, D3b, D4, R2, R6b, N2, N3, N4 |
| `end_P12_0` | P₁₂(0) = ζ(3)/4 | D3b |
| `beta_lt4` | ⟨lt⁴⟩ = 17π⁵/480 | B1, B2, R3 |
| `beta_lt2th2` | ⟨lt²θ²⟩ = 13π⁵/1440 | B1, B2, R3, R6b |
| `row_scale` | the θ⁵D₃ IBP row doubled | R1, R2, R6a |
| `lam` | multiplier 1/15 → 1/16 of the θ⁵P₁₂ row | R2 |
| `cE` | 47 → 46 in c_E | R2, R3 |
| `holo_L4` | π²θ²/6 → π²θ²/5 in L₄ | H1, R1, R2, R6a |
| `target_const` | 91 → 90 in (A) | R3, R4, R5, R6b, N3, R7 |
| `closed377` | 837 → 838 in #377's ⟨lt³θK₂⟩ | R5 |
| `N1_coef` | −1/2 → −1/3 for the D₃Q₁₄ row in the combination | N2 |
| `der_Q23` | Q₂₃′ = 3 P₁₃ | D1, N1, N6 |

The base run fires nothing (22 of 22 PASS in development, rc 0).

## Run commands (from `~/Source/negative-mass-i415/notes/wormhole_largeD`)

    nice -n 10 ~/Source/negative-mass/.venv/bin/python omega7_weight7_trace.py [--mutate=NAME] > <log> 2>&1

The script exits 1 when a check fails. Status words used in the note: *proved* (the pointwise identity, by hand), *checked symbolically* (relations against the solver), *numerical evidence* (the quadrature checks). No novelty claim; the rows used are #316's and #378's.

## Amendments (made before the run of record, stated here)

- **A1 (2026-11-29).** The first queue (`run_01`, `ctl_01_*`, script at cc7cddc, 21 checks) ran every mutation on its declared set. Afterwards I saw that the six rows of the extended ring (the Q₁₄ and Q₂₃ rows) had an exact check (N1) but no numeric one, and that the note needs the typed rows printed. Changes: check N6 added (the six rows against `masters_145.json`, bar 1e-100: 1.4e-118 in development); `TRACE` lines added to the output; the sets of `der_C` and `der_Q23` gain N6 (computed in development), all other sets unchanged. The logs of the first queue stay as they are; the runs of record are `run_02` and `ctl_02_*` from the committed script of the final commit.

## Runs of record

Script at `wip/i415-weight7-trace` commit b658ffb (the note and output are the later commit 80bed55; the script is unchanged between them).

| file | what | rc |
|---|---|---|
| `run_02.log` | base run, 22 checks, all PASS | 0 |
| `ctl_02_<mutation>.log` | the 13 mutations, each on its declared set (table above) | 1 each |
| `run_01.log`, `ctl_01_*` | the first queue, script at cc7cddc (21 checks, before A1); every mutation was on its declared set; kept, not of record | 0; 1 each |
| `ctl_queue_01.sh`, `ctl_queue_02.sh` | the queues that made them | |

`omega7_weight7_trace_output.txt` in the code repository is a byte copy of `run_02.log`.
