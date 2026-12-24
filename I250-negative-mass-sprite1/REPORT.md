# Report for #250: #217's lifetime law at c = −1 along class R and a tuned family

Worktree ~/w250 (negative-mass main at 0580c6f). New: `notes/black_universe/evolve_classr.md` (the design is its opening section, saved as `~/out250/DESIGN.md` at 02:29 UTC, before the first run of record at 02:32),
`evolve_classr.py`, `evolve_classr_output.txt`; one pointer line in `linear.md` under recommended task 3. Raw folder: `~/out250/raw/I250-negative-mass-sprite1/` (README first). Nothing committed or posted.

## Answer

1. **Class R meets both of its acceptance clauses, but its premise holds only for the linearization.** No divergent lifetime to t = 30 at h = 0.005 and 0.0025 (every fate +, longest T_L 14.46 and 16.63); the seed Y(12; 0, h) falls by 3.984 and 4.003 per halving;
   c₂ of class R from the linear solver (slice functional) is the truncation seed, 1.73e-06, 4.32e-07, 1.08e-07 per unit A at h = 0.01, 0.005, 0.0025, ratios 4.000 and 4.000, 7.3e-07 of class L's |c₂| = 0.147413.
2. **Found, not in the issue:** the nonlinear family `member + A × class R` has a growth term E = K A² with K = 4.33e3 (Y(12) per A²), independent of h to 0.1 %, of the seed's sign. It overtakes the seed at A_x = 6.3e-4, 3.1e-4, 1.6e-4 (h = 0.01, 0.005, 0.0025),
   so the seed falls by 4 only for |A| ≪ A_x, and A = 1e-3 (#232's amplitude) is above A_x at every h. No threshold exists because K A² and the seed have the same sign, not because the horizon sector is unexcited. I read K A² as second-order c₂ (flux through the horizon); that is not tested.
3. **Tuned family** (pulse on the − ray, #232's class L; c₂ = −0.147413 A): A\*ₕ at second order (orders 2.001, 2.000, 2.000), and the primary joint slope is 1/κ = 1.57080 within its fit error at both h: 1.61955 ± 0.07831 (+3.1 %) and 1.61296 ± 0.07797 (+2.7 %),
   inside 2 SE and the fit spreads. **The error is 5 % and does not shrink with h**, and the two sides disagree: 1.948 / 1.291 (h = 0.005), 1.941 / 1.285 (h = 0.0025). #217's mode family has 0.14 % at h = 0.0025. See "What disagrees".

## Acceptance criteria

| criterion | result | numbers |
|---|---|---|
| G0 class R: c₂ = 0 to the seed, falling by 4 per halving, before any lifetime | met | seed 1.73e-06, 4.32e-07, 1.08e-07; ratios 4.000, 4.000 |
| G1 class R: no divergent lifetime to t = 30 at h = 0.005 and 0.0025 | met | none; T_L max 14.46, 16.63; extras −3e-3, +2e-3, +3e-3, +1e-2 at h = 0.005 also none |
| G2 class R: seed falls by 4 per halving | met at A = 0, ±1e-5; not for \|A\| ≳ A_x | 3.984, 4.003 (A = 0); 3.95 to 4.04 (±1e-5); K A² h-independent |
| G4 tuned: A\*ₕ at second order | met | 5.85541e-05, 1.46257e-05, 3.65521e-06, 9.13695e-07; Richardson −1.4e-10 |
| G5 tuned: slope 1/κ within a stated fit error at two h | met, error 5 % | 1.61955 ± 0.07831, 1.61296 ± 0.07797; spreads [1.0793, 2.1750], [1.0744, 2.1493]; the two differ by 0.0066 |
| G6 own response decayed, nothing clipped | met | 0.008, 0.002 Y₀ on [7, 9]; earliest primary T 10.77, 12.93 (reported: 0.149, 0.034 at h = 0.02, 0.01) |
| K1 to K7 (reproduction, c₂ functional, planted cases) | 7 of 7 | see below |
| every check fires under its mutation | 9 of 10 declared fired sets equal (8 for `check`, 2 for `analyze`) | `pstar_off` fires K4 and K5, declared K4; `seed_pair` (G2) was added after the design |

c₂ is measured on each member as c₂ᴸ A (linear solver, exact for the linearized data); family R's members have c₂ = A c₂ᴿ = the seed above. The nonlinear growth is read from Y.

## Commands and exit codes

All from `~/w250/notes/black_universe`, `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 ~/venv/bin/python`.

| command | rc |
|---|---|
| `evolve.py job --c=-1 --h=0.02 --out=…/repro/c-1_h0.02` (A\*ₕ = −3.398727631e-06, stored −3.398727620e-06) | 0 |
| `evolve.py job --c=-1 --h=0.01 --out=…/repro/c-1_h0.01` (bit for bit with the stored summary) | 0 |
| `evolve_classr.py check` (K1 to K7; final run after the last edit of the script) | 0 |
| `evolve_classr.py check --mutate=` `vterm_sign` / `fn_aT` / `fn_dirU` / `fn_b` / `pstar_off` / `time_unit` / `cls_fate_flip` / `cls_blind` | 1 each (fired K1; K2 K3; K2 K3; K3; K4 K5; K4 K5; K6; K7) |
| `evolve_classr.py c2 --out=runs/c2.jsonl` | 0 |
| `evolve_classr.py scanR --h=0.01` / `--h=0.005 --extras` / `--h=0.0025` | 0, 0, 0 |
| `evolve_classr.py tuned --h=0.005` / `0.01` / `0.02` | 0, 0, 0 |
| `evolve_classr.py tuned --h=0.0025` (bisection only, then stopped: see below), `tuned_part --part=0/3,1/3,2/3`, `tuned_finish` | killed after `summary.json`; 0, 0, 0; 0 |
| `evolve_classr.py analyze --raw=…` | 0 (6 of 6 met) |
| `evolve_classr.py analyze --raw=… --mutate=` `time_unit` / `cls_fate_flip` / `seed_pair` / `pstar_off` / `cls_blind` | 1 (G5), 1 (G1), 1 (G2), 1 (G5), 0 (as it only touches K7) |

## What failed or disagrees

- **The two sides of the tuned family disagree** (+24 % and −18 % of 1/κ, alone), at both h. A diagnostic fit with the zero shifted by δ gives δ = −1.85e-3 |A\*ₕ| and slope 1.5286 ± 0.0357, 1.5227 ± 0.0360 (−2.7 %, −3.1 %), residual rms 0.21 (not an exact model; not gated). The offset is a fixed fraction of A\*ₕ at every h,
  and my windows are relative to A\*ₕ (set from the h = 0.01 pilot), so the error does not fall with h as #217's does. This is a weakness of the design's windows; I did not change them. Cause of the offset not found.
- **The class R premise** (item 2 above): c₂ = 0 holds for the linearized data; the nonlinear family has K A². The acceptance as worded is met, and "above the seed" holds only for |A| < A_x(h).
- **Mutation sets:** `pstar_off` fires K4 and K5 (declared K4). In `analyze`, `pstar_off` fires G5 (undeclared); `cls_blind` fires nothing there, as designed. `seed_pair` was added with the code and was not in the design table (A1).
- **Process changes after the design** (disclosed in the note, A1 to A3): `analyze` got three printed diagnostics and the `seed_pair` mutation after the runs; the h = 0.0025 series of the tuned family ran on three processes after its bisection (37 runs) to save time.
- **Reproduction:** the h = 0.02 job differs from the stored A\*ₕ by 1.1e-07 (six digits; 3.4e-09 against the raw summary), h = 0.01 is bit for bit. `evolve.py check` (E0) was not run.
- Not compared: `README.md` and `critical_ghost.md` were not touched.

## Recommended follow-ups

1. Second-order c₂ of the class R pulse (nonlinear kernel in the Kruskal chart, or the second-order linear problem); check K = 4.33e3 and its sign against the seed's.
2. The class R scan at other pulse placements; a placement where K A² and the seed have opposite signs would have a root near |A| ≈ A_x(h) ∝ h, and the classifier (K7's rule) would then find a divergent lifetime.
3. Tuned family with absolute windows that move away from the floor as h falls (a longer series at h = 0.0025, T ≥ 8), or a series about the zero of the mode amplitude; target: sides within 5 %, standard error below 1 %.
