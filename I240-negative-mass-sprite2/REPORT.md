# #240 report: #217's lifetime slope with a decayed pulse and the analytic mode, c = −1.5

Worktree `~/w240` (base 229b849), nothing committed or pushed. Raw folder `~/out240/raw/I240-negative-mass-sprite2/` (README first). Design saved before the runs of record: `~/out240/DESIGN.md` (22:46:12 UTC; a copy is `DESIGN.md` in the raw folder).
Scope is c = −1.5 only (#232: at c = −1 the law is the horizon sector and #212 has no growing mode to build; #250 covers c = −1). This is stated in the design.

## Answer

At c = −1.5 the lifetime slope does not depend on the family at the level the issue asks.

- **Analytic mode** (#212's Y(ρ) on the whole static region, gauge transformation to ray data with δf = 0, sharing no code with the extracted δ̂): slope 2.02405 ± 0.00317 (h = 0.005) and 2.02343 ± 0.00096 (h = 0.0025) against the mode family's 2.02528 and 2.02338: −0.06 % and +0.0025 %. It equals 1/W = 2.02359 to 2.3e-4 and −7.8e-5. A\*ₕ is second order (orders 2.000, 1.996, 1.994).
- **Decayed pulse P1** (− ray, centre 1.5, width 0.3, read by the diagonal departure of Y from t = 5, no finder): slope 2.04851 ± 0.00442 (0.005) and 2.04821 ± 0.00258 (0.0025): **+1.15 % and +1.23 %** against the mode family's, inside the 5 % bar. A\*ₕ is second order (2.000, 1.998, 1.997). #217's 43 % deficit was the finder's delay, not the pulse.
- Two things do not close: P1's slope is 1.2 % above 1/W and above the mode family's, outside P1's own fit spread at h = 0.0025 and not shrinking with h, cause not found; and the other two placements scatter by about ±1.7 % (P2 −1.7 %, P3 +0.8 %). Neither breaks a bar.
- The √2 time-unit mutation fails both comparisons (+43 %, +41 %).

## Acceptance

| criterion | result | numbers |
|---|---|---|
| each family has A\*ₕ at second order | **met** (analytic, P1) | analytic −2.76048e-06, −6.90234e-07, −1.73017e-07, −4.34315e-08, orders 2.000, 1.996, 1.994; P1 3.29129e-05, 8.22858e-06, 2.06019e-06, 5.16229e-07, orders 2.000, 1.998, 1.997; band [1.75, 2.25] |
| pulse slope within 5 % of the mode family's at two h | **met** | P1 +1.15 % (h = 0.005), +1.23 % (0.0025); also +0.85 % (0.01) |
| analytic slope within 1 % at two h | **met** | −0.061 % (0.005), +0.0025 % (0.0025); −0.29 % (0.01) |
| √2 time-unit mutation fails the comparison | **met** | `analyze --mutate=time_unit`: FS[P1] +43.0 %, FS[AN] +41.3 %, exit 1 |
| pulse decayed when read (D1), not clipped (FC) | met for P1 at h = 0.01, 0.005, 0.0025 (0.035, 0.009, 0.002 Y₀); **D1 fails for P1 at h = 0.02 (0.138) and P2 at h = 0.01 (0.083, expected in the design)** | FC passes everywhere |
| gauge algebra (G1) | met, *checked symbolically* | residual 3.2e-50 (50 digits), 12 expressions |
| other controls G2, G3, G4, PP, PX, PS, PL, XI | all met | G2 4.0e-6; G3 1.3e-4; G4 9.2e-12 and 3.4e-12; PP 40 of 40, PX 40 of 40, PS 21 of 40 (bar 20) |
| mutations fire exactly their declared sets | met | `L_sign`, `N_coef`, `xi_sign`, `S0_sign`: G1, G2, G3; `W_off`: G3, G4; `time_unit`: PL, PP, PX; `pstar_off`: PL, PP |

## Mode family at the same h (stored #217 jobs, refitted)

| h | 0.02 | 0.01 | 0.005 | 0.0025 |
|---|---|---|---|---|
| mode | 2.07676 ± 0.03950 | 2.03377 ± 0.01579 | 2.02528 ± 0.00706 | 2.02338 ± 0.00291 |
| analytic | 2.06735 ± 0.03984 | 2.02783 ± 0.01068 | 2.02405 ± 0.00317 | 2.02343 ± 0.00096 |
| P1 | 2.09232 ± 0.04337 | 2.05097 ± 0.01227 | 2.04851 ± 0.00442 | 2.04821 ± 0.00258 |
| P2 (+ ray) | | 2.08168 ± 0.10950 | 1.99672 ± 0.03125 | 1.98863 ± 0.00971 |
| P3 (family O's placement) | | 2.04875 ± 0.02733 | 2.03997 ± 0.00849 | 2.03931 ± 0.00302 |

## Commands and exit codes

All from `~/w240/notes/black_universe`, `~/venv/bin/python`, `nice -n 10`, `OMP_NUM_THREADS=1`, `NUMBA_CACHE_DIR` outside the repo, at most 4 processes.

| command | rc | note |
|---|---|---|
| `evolve.py job --c=-1.5 --h=0.01 --out=repro/c-1.5_h0.01` (unchanged) | 0 | A\*ₕ and all 91 points bit-identical to I217-mac; 162 s |
| `evolve.py check` | 1 | 9 of 10; **E0 fails: max \|dG\| 2.5e-33, bar 0** |
| `evolve.py check --mutate=vterm_sign` | 1 | fires E0, E1, E4, E5, E7; declared E1, E4, E5, E7 (E0 fails unmutated here) |
| `evolve_families.py check` | 0 | 9 of 9 |
| `evolve_families.py check --mutate=` L_sign, N_coef, xi_sign, S0_sign, W_off, time_unit, pstar_off | 1 each | fired sets equal declared |
| `evolve_families.py xi` | 0 | the mode job at X = 16 equals the stored X = 50 job, bit for bit |
| `evolve_families.py job` AN_h0.02, 0.01, 0.005, 0.0025; P1_h0.01, 0.005, 0.0025 (X = 26), 0.02 (bracket 1e-4); P2_h0.01, 0.005, 0.0025; P3_h0.01, 0.005, 0.0025 | 0 each | 15 s to 22 min |
| `evolve_families.py job` P1_h0.02 (bracket 3e-5), P1_h0.0025 (X = 16) | 1 each | failed, kept in `failed/`; amendments A1, A2 |
| `evolve_families.py analyze` | 1 | 24 criteria, 22 met; not met: D1[P1, h = 0.02], D1[P2, h = 0.01] |
| `evolve_families.py analyze --mutate=time_unit` | 1 | adds FS[P1], FS[AN] |
| `evolve_families.py analyze --mutate=pstar_off` | 1 | adds FA8[AN] |

## What failed or disagrees

1. **E0 of `evolve.py check` fails on this machine** (x86 Linux, numba 0.68.1): 2.5e-33 against a bar of exactly 0; dead masks equal. The Mac's bit-identity is not portable. The reproduction and every other check pass. Not changed.
2. **P1's slope is 1.2 % above the mode family's and 1/W**, and the mode family's slope and 1/W are outside P1's fit spread at h = 0.0025 ([2.0280, 2.0736]); the bias does not shrink from h = 0.005 (+1.15 %). The joint fits run from 2.040 to 2.065 and rise as the window's lower edge rises. The planted pulse series shows a floor bias of −1.2 %, the other sign. Cause not found.
3. **Placement dependence of about ±2 %** (P2 −1.7 %, P3 +0.8 %, P1 +1.2 % at h = 0.0025), all within 5 %.
4. **D1 fails** for P1 at h = 0.02 (own response 0.138 Y₀ on [5, 7]) and for P2 at h = 0.01 (0.083; the design expected it). The slope gates use h ≤ 0.005.
5. **Design amendments** (A1 to A3 in the note): P1 h = 0.02 bracket ±1e-4 (A\*ₕ = 3.3e-5 outside ±3e-5); P1 h = 0.0025 needed X = 26 (X = 16 gave no departure at A = 5.127e-07 within t = 22.6; the design's "T up to 20.4" held for the analytic family only); `--bracket`, `--X` and a family filter in `load()` were added after the design (the first analysis had picked up the XI job and the failed jobs; rerun). No criterion, window or bar moved.
6. The planted control PS (own response six times slower) fails the slope rule in 21 of 40 seeds against a bar of 20: the decay rule can fail, narrowly.

## Files

- `notes/black_universe/evolve_families.md` (design first, then results), `evolve_families.py`, `evolve_families_output.txt`; one pointer line at the end of task 4 in `evolution.md`. `evolve.py`, `evolve_potential.py`, `dn.py`, `stability.py` unchanged.
- Nothing names an AI tool. No sentence calls a result new or first.

## Recommended follow-ups

1. Find P1's +1.2 %: rerun P1 at h = 0.00125 and with the pulse's own response subtracted (a run at A\*ₕ read at the same rows), and with a window moved to smaller |A − A\*| now that the pulse's floor at h = 0.0025 is "none".
2. Extend rule 2 to a generic family (not through the member), as #40's G: the families here all pass through the static member.
3. #239 (the c = −1.5 floor): the analytic family has the same floors as the mode family (1.0e-8 at h = 0.0025), so the floor is not an extraction artifact; the analytic data are a clean input for that study (no δ̂ extraction, W exact).
4. A c = −0.3 analytic mode (the throat arc) with the same gauge code, to close task 4's "arc at c = −0.3".
5. Decide whether `evolve.py`'s E0 should state a bar of 1e-30 instead of exactly 0 (a coordinator decision; not changed here).
