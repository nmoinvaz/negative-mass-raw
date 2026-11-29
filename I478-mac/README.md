# I478-mac: #401's formation split scanned toward the onset, and the onset's h dependence (#478)

Machine: the coordinator's Mac (Apple M5, macOS, 32 GB, shared with one other runner), Mac runner `negative-mass-mac-i478-me`, 2026-11-29. Issue: https://github.com/nmoinvaz/negative-mass/issues/478
Code: negative-mass branch `wip/i478-split-scan` (from main 2d0bf14), `notes/wormhole_evolution/settled_mass_first_law_split.py`; it imports `settled_mass_first_law.py` (#401, unchanged) and sets its `CRIT["F_refs"]`.
Python `~/Source/negative-mass/.venv/bin/python`, `NUMBA_NUM_THREADS=1`, at most 2 processes, nice 10.
Inputs, read only (no run is evolved): `I267-mac`, `I387-mac`, `I400-mac` through #401's `load_members`; the departure states of #267/#266 are #401's own file (`inputs/states_records.json`, `inputs/states_h0.02.json`, copied from `I401-mac`);
the F = 2 reference for REPR is `I401-mac/runs/records/first_law_members.json`.
**This README was written before any run of record** (h = 0.01, 0.005 through this code). Before it were: #401's note and raw README, the development set at h = 0.02 (24 members: #387's grid, #400, #267; the same members as their own
twin h = 0.01 in the development runs, so every h agreement there is 0 by construction), the planted cases, and the *file listing* of the record directories. The first columns of three h = 0.02 members (`rm`, `F`, `r`, `xm`) were
printed to understand what the series hold. No array of a record at h = 0.01 or 0.005 was read, and no share, M_ref or shift was computed on one.

## What is tested

#401 split the settled mass of the stall members of G (D = 4, B = 0.1; #387's grid arm t_dep = 22 .. 38 and link, #400 t_dep = 36 .. 56, #267's e = 3 .. 12; h = 0.01, 0.005) as
M_end = M_label + I_after + closure, with the label the first trapped cell (M_start, I_flux) or the column where F = e^{-f} on the horizon reaches F_ref = 2 (M_ref, I_late). The first trapped column moves by 3 to 9 columns between the two h
(15 of 31 members, HX failed at 4.4e-4); F = 2 agreed to 5.5e-5, and the verdict on dM/dr_th was undetermined at the first trapped cell and formation at F = 2.

**Part 1 (the split).** F_ref = 1.01, 1.05, 1.1, 1.2, 1.5, 2, 3, 5, 10 (`F_refs` in `CRIT`, #401's `ref_split`, linear interpolation in ln F between the two columns). Per label: the h agreement of M_ref and I_late of each member (HXF),
the closure, and the shares of the fall of ln (M_end / r_th) (slope in t_dep, pool = #387 + #400, t_dep = 30 .. 54) and of the fall of dM_end / dr_th (windows 30 .. 38 and 46 .. 54) carried by the formation part M_ref and the flux part I_late,
with #401's bootstrap (1000 resamples, seed 12345 / 12346, 5 - 95 %) and verdict rule (formation / flux if the 5th percentile of its share >= 0.6 and the 95th of the other <= 0.4; both if both 5th percentiles >= 0.2; none if the
total slope is within 3 sigma; else undetermined). A label is **defined** for a member iff the first stored column has F <= F_ref (below it `ref_split` silently clamps to the first column); an undefined member is left out of that label.
The answer of part 1 is the table of verdicts with intervals per label and h, the smallest label from which HXF passes at every larger one (F_min), and the label at which the dM/dr_th verdict changes.

**Part 2 (the onset).** The issue asks for r_+(x+) near the onset and its crossing slope. r_+ is 0 on the horizon by construction and the grid is not stored (the stored series are the horizon columns: `xp`, `xm`, `r`, `F`, `rm`,
`phip`, `Mcell`), so r_+ near the onset **cannot be read**; this is reported, not worked around. The stored field that crosses zero there is r_- on the horizon (`rm`; the first trapped cell has r_+ and r_- below -1e-2 in the first
row that has one). The level model LV: *both h start at the same level of the field, so the shift of the first column between the two h is the shift of that level's crossing*. With C the series at h = 0.01 and F at h = 0.005,
S = x+_0(C) - x+_0(F) (the first stored columns) is measured; the later start (x_l, y_l) is the reference level; Delta = (earlier series)(x_l) - y_l, the difference of the field between the two h at x_l; s the slope of the
earlier series at the middle of the crossing interval (a cubic spline of the first 1.0 of x+, one fixed-point step from the slope at x_l); S_LV = Delta / s. S - S_LV is the level term (the part of the shift that is not the field
difference over the slope). The same is computed for `F`, `r`, `phip`, `Mcell` (post hoc, reports).

## Choices, each made before the runs of record

- **Members.** As HX: every member with both h (#267 e = 7 .. 12 gating, as #401; #387 grid and link; #400 t_dep = 36 .. 56): 31 pairs. The named members of the issue: #400 t_dep = 46, 50 and #387 t_dep = 32 (#401: 0.0025, 0.0575 and 0.033 shifts).
- **Resolution.** The shift S is read from grid columns: S has an uncertainty of one column of the coarser h (0.01) against any continuous model (PP1b: planted equal-level pairs miss by up to 0.0061). A 20 % test is therefore
  meaningful only for |S| >= 0.05 (5 columns): ONSET is gated on those pairs. The issue's literal 20 % is reported for the named three whatever their size, with the band max(20 %, 0.01) beside it.
- **HXF gating.** HXF (bar 3e-4, the issue's) gates for F_ref >= 2 (F = 2 agreed to 5.5e-5 in #401; the test is the larger labels and the reproduction); for F_ref < 2 it is reported, and the smallest passing label is the answer.
- **Bars from the development set.** CLSH 0.2 (the development set reads up to 0.156 at F_ref = 1.5, second order in h; #401's 0.15 came from its own development reading at F = 2); planted share bars scale with the interpolation error of M_ref,
  second order in h (bar 2e-3, 5e-4, 1.5e-4 at h = 0.02, 0.01, 0.005; development max 9.7e-4, 2.5e-4, 6.2e-5).
- **Own code.** The new code is the label scan, the planted families and the level model. #401's `bookkeep`, `ref_split`, `ratio_shares`, `dMdr_shares`, `fill`, `planted_series` and `schw_base` are imported and not changed;
  what is shared with #401's checks: the interpolation, the flux density formula, the bootstrap and the verdict rule. The independent content of part 1's planted checks is the exact ODE solution with the root of a cubic spline of ln F
  for x_ref (not the linear interpolation in ln F); of REPR, #401's output of record.

## Checks (all gating unless marked; ids carry [h] or [F_ref] in the output; bars from the development set at h = 0.02 where a number is given)

| id | what | bar | development value |
|---|---|---|---|
| PX1 | planted narrow pulse (w = 0.15, dM = -0.01) at x_true(F_ref) on #41's exact Schwarzschild chain with a planted broad flux; M_ref equals the exact M(x_true), x_true the root of the cubic spline of ln F = ln F_ref; every F_ref, h = 0.02, 0.01, 0.005 | 1e-5 (the issue's) | 2.1e-6 |
| PX2 | the same: I_late equals the exact M_end - M(x_true) | 1e-5 | 2.6e-6 |
| PX3 | x_ref (linear in ln F) equals x_true | 5e-5 | 2.4e-6 |
| PX4 | x_ref is the same point at the three h (not a grid column) | spread 5e-4 | 1.9e-4 |
| PX5 | a planted series trimmed to start at F = 1.2336: the labels below it are flagged undefined, the others exact | as stated | pass (2.1e-6) |
| PX6[h] | planted shares of ln (M_end / r_th) recovered at every F_ref, four planted families (A formation, B flux, C both as #401's PLS; D: the fall sits in a narrow pulse at x = 3.4, after the labels <= 1.2, before those >= 5): the pipeline's shares equal numpy polyfit of the planted ln (M_ref / r_th), ln (M_end / M_ref) over the total | 2e-3, 5e-4, 1.5e-4 | 9.7e-4, 2.5e-4, 6.2e-5 |
| PX7[h] | planted verdicts equal the rule applied to the planted shares (labels >= 0.1 from every threshold) | exact | pass |
| PX9[h] | planted D: verdict flux for F_ref <= 1.2, formation for F_ref >= 5 | exact | pass |
| PX8 | planted fall of dM/dr_th carried by the flux: the pipeline's shares equal the planted ones at every F_ref | 1e-4 | 2.2e-5 |
| PP1 | planted horizon field (level -0.025 at slope 0.041, curvature, both h), equal start level, field difference 2e-3: S_LV equals the planted level-crossing shift (five grid offsets) | 1e-3 | 3.3e-4 |
| PP1b | the measured S is within one column of the coarser h of S_LV | 0.01 | 6.1e-3 |
| PP1c | S_LV equals the root-finding shift S_root (identity LVID) | 0.02 S + 1e-4 | 6.9e-5 |
| PP2 | a planted level difference 2e-3 between the h: S_LV recovers the field part (2e-3), S - S_LV the level part (5e-3), and the 20 % gate reports a miss | as stated | pass |
| PP3 | no field difference, equal level: S_LV = 0 | 1e-3 | 0 |
| PP4 | halving the slope doubles S_LV | 2 +- 0.1 | 2.000 |
| PP5 | planted difference on the real rm(x+) of the 24 development members (coarse = every second column): S_LV equals the planted shift (dense linear interpolation) | 8e-3 | 6.2e-3 |
| REPR | M_start, I_flux, plateau, F = 2 split equal #401's output of record (development: the unmutated run's file) | 1e-12 | 0 |
| HXF[F] | M_ref and I_late of the same member at the two h; F >= 2 gating, others post hoc | 3e-4 | (twin: 0) |
| CLOSF[h,F] | |plateau - M_ref - I_late|, every member | 1.5e-4 | 1.34e-4 (h = 0.02, F = 1.5) |
| CLSH[h,F] | the closure's share of the slopes | 0.2 | 0.156 (F = 1.5), others <= 0.137 |
| VERDH[F] | the two h give no opposite determined verdicts, the shares of ln (M/r_th) agree within 0.1 | as stated | (twin: 0) |
| ONSET | level model on rm: |S_LV - S| <= 0.2 |S| for every pair with |S| >= 0.05 | 20 % | (no pair in development) |
| LVID | S_LV equals S_root, every pair | 0.02 |S| + 1e-4 | 0 |

**Not gating, reported:** the verdict table per label and h; the h agreement of M_ref, I_late and x_ref per label; the named three at the literal 20 %; the level model on `F`, `r`, `phip`, `Mcell`; the scaling of Delta(rm) over h = 0.02, 0.01, 0.005
(second order in h would give a ratio 4; the 0.02 members are #401's development set, `--rich`).
**The answer** is read from the output of record, not from pass or fail: the table of verdicts and F_min (part 1) and the level-model table with its failures (part 2).

## Mutations (`--mutate=NAME`; each computed in the development set (h = 0.02 with the twin h = 0.01, `--ref` the unmutated run's file) before it was declared)

Computed with `scripts/verify_muts.py` on the committed code (8d5c61a) in `dev/mut2/` (baseline: 79 checks, none failing); `dev/mut1/` is the same run before PP6 and the cell shares were added (every set there is a subset of
this one's except PP6) and is kept; `dev/base`, `dev/ref` are the earlier unmutated runs (PP5's bar was 2e-3 and then 8e-3). Ids drop [h] and [F]; `scripts/declared_i478.json` holds the full sets. A mutation is declared only with an effect that was computed.
`ref_off`, `flux_sign`, `flux_scale`, `share_swap`, `pair_off` are #401's (`settled_mass_first_law.py`), the others are this file's.

| mutation | what it breaks | checks that fail (the declared set) |
|---|---|---|
| `ref_off` | the split at the column below F_ref, no interpolation (#401) | PX1, PX2, PX3, PX4, PX6, PX8, REPR |
| `flux_sign` | the flux density has the wrong sign (#401) | CLOSF, CLSH, PX2, PX6, PX7, PX8, PX9, REPR |
| `flux_scale` | the flux density scaled by 1.03 (#401) | CLOSF, PX2, PX6, PX8, REPR |
| `share_swap` | the formation and flux shares exchanged (#401) | PX7, PX9 |
| `pair_off` | the flux of the neighbouring member paired with each M_ref (#401) | CLSH, PX6, PX7, PX9 |
| `label_shift` | every label reads the table of the next label | PX6, PX8 |
| `late_tail` | I_late without the part after F = 20 | CLOSF, CLSH, PX6, PX8 |
| `undef_clamp` | a label below the first stored F is not flagged undefined | PX5 |
| `hxf_scale` | the second h's M_ref scaled by 1.001, I_late by the opposite amount (development: the twin) | HXF (F_ref <= 5) |
| `slope_x2` | the crossing slope doubled in S_LV | PP1, PP1b, PP1c, PP2, PP5, PP6 |
| `delta_sign` | the field difference Delta with the wrong sign | PP1, PP1b, PP1c, PP2, PP5, PP6 |
| `onset_second` | the onset read at the second stored column of the coarser h | PP1, PP2, PP3, PP4, PP5 |
| `level_swap` | the reference level taken from the earlier series' own start (the model cannot fail) | PP1, PP2, PP3, PP5, PP6 |

Blind spots, kept: no mutation fires ONSET, LVID or VERDH (one h, or no pair with |S| >= 0.05, in development; the gate is exercised by PP2 and PP6 on planted pairs, the identity by PP1c, the verdict rule by PX7 and PX9);
`hxf_scale` leaves HXF[10] (the scaled change 2.5e-4 is under 3e-4); `label_shift` leaves PX7 and PX9 (the verdicts of the planted families do not change from one label to the next); `flux_scale` leaves CLSH and PX7, PX9
(the 3 % scale moves the closure, not the shares' classes); PX1 is not fired by the flux mutations (it reads M_ref, which is the planted exact M, not the flux integral).

## Development findings (h = 0.02, not runs of record)

The h = 0.02 stored runs (24 members, t_dep up to 42), each also as its own twin h = 0.01 (so every h agreement is 0 and every VERDH trivially passes), and the planted cases.
- All 79 checks pass. Planted: M_ref and I_late recovered to 2.1e-6 and 2.6e-6 at every F_ref and h (bar 1e-5), x_ref to 2.4e-6 of the spline root, the same point at the three h to 1.9e-4; the shares to 9.7e-4 (h = 0.02), 2.5e-4 (0.01), 6.2e-5 (0.005);
  level model: S_LV recovers the planted shift to 3.3e-4 (5 grid offsets), S differs from S_LV by up to 6.1e-3 (one column of 0.01 is the band), a planted level difference of 2e-3 is reported as a miss (0.42 of S).
- The planted families A, B, C (#401's) read as formation at every label once the broad flux accreted before the label is part of M_ref (shares +1.9 / -0.9 at F_ref <= 1.5); they were built for the first-trapped-cell split. Family D (the fall in a narrow pulse
  at x = 3.4) reads flux at F_ref <= 1.5 and formation at F_ref >= 3, which is what PX9 asserts at <= 1.2 and >= 5.
- At h = 0.02 the stall pool is 7 members (t_dep 30 .. 42); the ln (M_end / r_th) verdict is flux at F_ref <= 3 and undetermined at 5 and 10; the dM/dr_th windows are empty (no t_dep > 42). The closure share is 0.088 .. 0.156 (the bar 0.2 is set from this).
- The first stored column has F = 0.9935 .. 0.9961 at h = 0.02 (the first column of #400 t_dep 36 and 42), r_- = -0.0249 .. -0.0268 there, slope d r_-/d x+ = -0.041 .. -0.043 per unit x+, growing by 3 % per column of 0.02:
  the onset is not at r_- = -1e-2 on the horizon (the cell test needs both r_+ and r_- below -1e-2 in the first row that has such a cell).

## Runs of record

From `notes/wormhole_evolution`, `~/Source/negative-mass/.venv/bin/python`, `NUMBA_NUM_THREADS=1`, `nice -n 10`:

    settled_mass_first_law_split.py analyze --states=<raw>/I478-mac/inputs/states_records.json --hs=0.01,0.005 --out=<raw>/I478-mac/runs/records \
        --rich=<raw>/I478-mac/inputs/states_h0.02.json,<raw>/I478-mac/inputs/states_records.json        (exit 1 if a gating check fails; the output is `settled_mass_first_law_split_output.txt`)
    plot_settled_mass_first_law_split.py runs/records/split_scan.json settled_mass_first_law_split.svg                                      (this folder, with the vendored data_graphs.py)

The records are read after this README's first commit; nothing in `K` (the criteria) or the checks changes after it.

## Results (runs of record, 2026-11-29)

| step | command (from `notes/wormhole_evolution`) | exit | output |
|---|---|---|---|
| analyze | `settled_mass_first_law_split.py analyze --states=inputs/states_records.json --hs=0.01,0.005 --out=runs/records --rich=inputs/states_h0.02.json,inputs/states_records.json` | **1** (CLSH[0.01,3], ONSET) | `logs/analyze_records.log` = `settled_mass_first_law_split_output.txt` in the code repo; 79 checks, 77 pass, 2 fail, 173 s |
| post hoc | `settled_mass_first_law_split_onset.py --states=inputs/states_records.json --dev-states=inputs/states_h0.02.json --split-members=runs/records/split_members.json` | 0 | `logs/onset_posthoc.log` (first form), `logs/onset_posthoc_v2.log` (with the aggregates) = `settled_mass_first_law_split_onset_output.txt` |
| figure | `plot_settled_mass_first_law_split.py runs/records/split_scan.json settled_mass_first_law_split.svg` | 0 | `settled_mass_first_law_split.svg`, `logs/plot_records.log` (the table) |

Code: negative-mass `wip/i478-split-scan` 8d5c61a (driver, unchanged since the criteria were committed), 53701d8 (post hoc), fb90a69 (note, output, figure). The records were read after this README's first commit (e992f640); nothing in `K` or the checks changed after it.

- **Part 1:** M_ref and I_late agree between h = 0.01 and 0.005 to 7.4e-5 and 5.2e-5 at F_ref = 1.01 (the smallest label), 5.5e-5, 3.7e-5 at 2, 4.8e-5, 8.2e-6 at 10 (bar 3e-4); the first trapped cell 4.4e-4, 4.3e-4. HXF passes at all nine labels. Shares of the fall of
  ln (M_end / r_th) (h = 0.005; formation / flux): -0.40 / +1.41 (1.01), +0.04 / +0.96 (2), +0.25 / +0.76 (3), +0.46 / +0.54 (5), +0.69 / +0.32 (10); verdicts flux up to 3, both at 5, formation at 10, the same at both h. The fall of dM/dr_th is formation at every
  label (share +2.69 at 1.01, +2.29 at 2, +1.36 at 10; the later flux opposes).
- **Part 2:** r_+ near the onset is not stored. The level model on r_- fails: ONSET 1 of 5 pairs with |S| >= 0.05 within 20 % (worst 0.84); #400 t_dep = 46 S = +0.0025, S_LV = -0.0022; t_dep = 50 S = +0.0575, S_LV = +0.0093; #387 t_dep = 32 S = +0.0325, S_LV = -0.0151.
  Post hoc: r_- converges at second order (Delta median 2.2e-5; ratio 3.95 .. 4.25 on 15 readings); eight pairs have the horizon translated in x+ (S_LV = the shift of x_ref(F) to 5e-4 at F = 1.01 and 10); the rest of S is the first column at a different point of the same curve (start level of r_-
  -0.0228 +- 0.0006 / -0.0222 +- 0.0003).
- **Fails (reported, nothing changed):** ONSET; CLSH[0.01,3]: the closure's share of the fall of dM/dr_th is 0.325 against 0.2 (0.001 at h = 0.005; the closure itself is below 1.5e-4 everywhere, CLOSF passes).
- **Corrections to this README:** the development values of PX6 quoted above (9.7e-4, 2.5e-4, 6.2e-5) were from the first form of the planted family D; with the final D they are 1.6e-3, 4.3e-4, 1.0e-4 (`dev/ref2/baseline.out`), inside the bars; at the records 1.6e-3, 4.3e-4, 1.0e-4.
  The development table quoted "the same members as their own twin" for REPR: the reference is the unmutated run's `split_members.json` (`dev/ref2`). The post hoc script's distance of the first column from the marginal point is not used (the cubic extrapolation is not trustworthy).
- **Mistakes:** the post hoc commit title (53701d8) is 74 characters (limit 72) and is pushed, not amended. A first mutation run (`dev/mut1`, moved to the Trash once, rerun) used the code before PP6 and the cell shares; its sets are a subset of `dev/mut2`'s except PP6.
  PP5's bar was first 2e-3 and became 8e-3 in development after reading its error (6.2e-3); the bar was set from the development set before any record was read.
