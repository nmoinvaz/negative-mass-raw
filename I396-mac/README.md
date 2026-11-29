# I396-mac: the trapped region's radius and mass below the ET edge of family G, B = 0.155, 0.175, 0.2

Machine: the coordinator's Mac (`negative-mass-mac-i396-me`). Issue: https://github.com/nmoinvaz/negative-mass/issues/396
Code: branch `wip/i396-edge-mass` of nmoinvaz/negative-mass, `notes/wormhole_evolution/settled_mass_prompt_gap.py` at 052db9a (imports #382's
`settled_mass_prompt_fate.py` and #381's `settled_mass_prompt_late.py`, read only). Written before any record of record of this folder is read.
Development (planted, synthetic, one stand-in at h = 0.02, B = 0.2, edge bisected there to 5e-12) is read; it carries no result.

## Question

#382: below the ET edge of family G (D = 4) come an RC window and LTd. In an RC point the trapped region of the first collapse (x+ about 3.6 to 6) is followed by a
second stretch that starts at x+ = c + s ln(dist), s about -0.93 to -1.04, and ends at dead cells (#381). #394: the edge is unchanged on X = 60; the law fails below
1e-13 in A and the ET and RC labels interleave within about 1e-14. #396: what are the apparent horizon's areal radius r_AH and the Misner-Sharp mass M = r_AH / 2
(D = 4, on r_+ = 0) of the *last* trapped stretch, as a function of the distance to the edge? Does M tend to a limit M_gap > 0 (a mass gap), or fall as a power?

## Definitions (fixed here)

- **Member and labels**: #382's (`member_at`, `evaluate`, `label_of`: ET, RC, LTd, LT, U), family G, a = 1, B in {0.155, 0.175, 0.2}, `dn.evolve` on [0, X]^2, h = 0.01 and
  0.005, X = 30 (X = 60 at h = 0.01 only, #394's points). Unchanged. Every point of the series is **re-evolved** (the stored RC points carry no crossing tables); its label,
  stretch list and, where a stored table exists, its crossings are compared with the stored ones (check G1).
- **Distance** d = edge - A. Edge = the midpoint of the finest stored bracket of the ET | not-ET edge: `I394-mac/bisect/X<X>_B<B>_h0.01_fine.json` (h = 0.01, B = 0.175 and 0.2,
  both X; width 5.6e-17 and 8.3e-17), `I382-mac/bisect/B<B>_h0.005_dn_et.json` (h = 0.005, width 6e-11 and 8e-11), `I395-mac/edge/B0.155_h<h>.json` (B = 0.155, width 7.8e-11).
  The distance to p*_h (mutation `dist_ps`) is not used.
- **Last trapped stretch** (#381's `stretches`, unchanged: x+ > 2, r_- < -1e-3 at a crossing of r_+ = 0, gaps <= 0.5 merged, length >= 0.1): the last one in x+. An RC point has
  two or more, an LTd point one. **r_AH(x+)** on it: per column of x+ the crossing of r_+ = 0 along x- with r_- < -1e-3 and the largest r (the outermost trapped boundary;
  `nmulti` counts the columns with more than one). **M = r_AH / 2** (D = 4, r_+ = 0).
- **Quantities**: r_start, r_max, r_end = r_AH at the first column, the maximum over the columns, and at the last column of that stretch; M_start, M_max, M_end = half of them;
  x_start, x_end, x_max. The **verdict quantity is M_max**. M_start and M_end are tested in the same way and reported, they do not decide.
- **Inclusion** in a series: label RC or LTd; the last stretch ends at dead cells (`end` = `dead`); d >= 2 bracket widths; **d >= d_floor = 1e-13**; d <= 1e-2; at least 5 columns on
  the stretch. d_floor is #394's: below 1e-13 the stretch-start law fails and the labels interleave, so the distance has no meaning. Points below the floor are read and
  reported in a separate table, they do not enter the verdict.
- **d_lo** = the smallest included d of the series. **Last three decades**: d <= 1e3 d_lo. **Last six decades**: d <= 1e6 d_lo.

## The test (declared before any record of record is read)

For each series (B, h, X) on M_max against d:

- **S1** = (max - min) / mean of M_max over the last three decades. **M_gap** = that mean.
- **LIMIT**: S1 <= 0.05 and M_gap >= 0.05. Reported: M_gap, S1.
- **POWER** (not LIMIT): the fit ln M = ln a + gam ln d over the last six decades has rms <= 0.05 and gam >= 0.007 (0.007 = ln 1.05 / ln 1e3: the smallest exponent the
  three-decade window can tell from a plateau). Reported: gam, a, rms.
- **LOG** (neither of the two): M = c + kappa ln d over the last six decades with rms / mean <= 0.03. kappa < 0 means M rises toward the edge. A form, not asked for.
- **NEITHER** otherwise.
- **Coverage** (check G3): the series reaches d_lo, spans >= 6 decades (d_hi / d_lo >= 1e6) and has >= 2 included points in each of the six decades [d_lo 10^k, d_lo 10^(k+1)),
  k = 0..5. A series without coverage gets no verdict; the **fill step** (`read --fill`) adds, per under-covered decade, points at d = d_lo 10^(k + f) for f = 0.3, 0.55, 0.8,
  0.15, 0.4, 0.65, 0.9, 0.7, 0.2, 0.45 (first not already read), then the check is run again.
- **Error bars**: (i) S1, the spread of M over the window, which is not a statistical error; (ii) the h difference at B (G5), which is a spread over two grids; (iii) the reader's own
  discretization bias, measured on planted Schwarzschild (PG1, PG2): |r_AH / r_h - 1| <= 0.5 (h x+ / r_h^2)^2 + 2e-4, 1.4e-2 at h = 0.01 and 4.5e-3 at h = 0.005 for r_h = 1 over
  x+ <= 22 and <= 30; it grows with x+ and is O(h^2) (three h: 0.02, 0.01, 0.005). A series is not read finer than that bias, an M-gap below it is not claimed. No
  rigorous enclosure is involved.
- The verdict is the outcome at each (B, h, X). The answer reported is the outcome common to B = 0.175 and 0.2 at both h (G5, G7); where they differ, the table says so.

## Checks (each has a mutation that fires it; effects measured in development, files below)

| id | check | bar | mutation |
| --- | --- | --- | --- |
| PG1, PG2 | planted exact Schwarzschild (`schw_data`), r_h = 4 and 1, h = 0.01 and 0.005, through `evolve_read` and `profile`: r_start, r_max, r_end, M = r_h / 2, every column | within 0.5 (h x+ / r_h^2)^2 + 2e-4 | m_full, se_swap, rm_sign, cls_sign |
| PT1 | synthetic crossing table (two stretches, an inner crossing r = 0.3 in every column of the second, a gap of 0.3, a one-column blip): last stretch start/max/end (0.9, 1.3, 0.7), M = r / 2 | 1e-9 | first_stretch, mult_min, max_mean, m_full, se_swap, cls_sign |
| PS1 | planted plateau M = 0.45 (noise 2e-3) over 13 decades: LIMIT | M_gap within 1 % | frac_loose (blind here) |
| PS2 | planted power M = 2 d^0.1: POWER | gam within 0.005, a within 3 % | fit_lin |
| PS3 | planted plateau plus power 0.3 + 0.5 d^0.25: LIMIT with M_gap = 0.3 | within 1 % | win_first |
| PS4 | planted M = 0.05 + 0.04 ln(d / 1e-15): LOG | kappa within 1e-3, c within 3e-3 | log_off |
| PS5 | planted growth M = 0.45 (d / 1e-15)^-0.1: not LIMIT, not POWER | gam < 0 | |
| PS6 | planted exponent below the resolution M = 2 d^0.004: LIMIT | | |
| PS7 | planted weak power 2 d^0.03 (S1 = 0.18): POWER | gam within 0.005 | fit_lin, frac_loose |
| PS8 | planted log rise 0.5 - 0.02 ln(d / 1e-9): LOG, M_min at the largest d | kappa within 5e-4 | log_off, frac_loose |
| PS9 | planted oscillation 0.45 (1 + 0.3 sin(2 pi log10 d / 1.5)): NEITHER | | |
| PA1, PA2 | planted rows through `assemble` (law in the true d; junk rows inside 2 widths, end `top`, label ET, beyond 1e-2, 2 columns, below the floor): the junk is excluded | exponent within 1e-6 | es_off, end_any, dist_ps, floor_off, fit_lin |
| G0 | PG, PT, PS, PA all pass at h = 0.01 and 0.005 (rerun at analysis) | | all above |
| G1 | each rerun point has its stored label (and stretch list; crossings bit equal where a stored table exists) | all | lab_flip (analysis), rm_sign (read) |
| G3 | coverage, per series | as above | drop_dec |
| G5 | the two h at one B agree: same outcome; M_gap within 0.05 (relative to their mean), or exponents within 0.02 | | h_shift |
| G6 | X = 30 and X = 60 at h = 0.01: x_start and M_start equal to 1e-12 at the common A (where the X = 30 stretch ends before x+ = 29) | | x60_shift |
| G7 | X = 30 and X = 60 give the same outcome on M_max | | x60_flip |

A failed check is a result. No bar is changed after a record of record is read. Mutations that need no data are `--mutate=NAME` on `planted`; analysis mutations are
`--mutate=NAME` on `analyze` (development: `--synth`, a synthetic root with a planted plateau on all eight series); `rm_sign` and `cls_sign` are #381's reader mutations,
on `planted` and on `read` (a mutated read is written with `mutation` set, apart, and its profile under `_<NAME>`).

### Development effects of the mutations (copied from the files; planted at h = 0.01, analysis on the synthetic root)

```
m_full: 11 of 15 checks pass, mutation m_full; fails: PG1 PG2 PT1 PT1 
first_stretch: 13 of 15 checks pass, mutation first_stretch; fails: PT1 PT1 
mult_min: 13 of 15 checks pass, mutation mult_min; fails: PT1 PT1 
se_swap: 12 of 15 checks pass, mutation se_swap; fails: PG2 PT1 PT1 
max_mean: 13 of 15 checks pass, mutation max_mean; fails: PT1 PT1 
win_first: 14 of 15 checks pass, mutation win_first; fails: PS3 
fit_lin: 11 of 15 checks pass, mutation fit_lin; fails: PS2 PS7 PA1 PA2 
frac_loose: 13 of 15 checks pass, mutation frac_loose; fails: PS8 PS7 
log_off: 13 of 15 checks pass, mutation log_off; fails: PS4 PS8 
floor_off: 14 of 15 checks pass, mutation floor_off; fails: PA2 
dist_ps: 13 of 15 checks pass, mutation dist_ps; fails: PA1 PA2 
es_off: 14 of 15 checks pass, mutation es_off; fails: PA1 
end_any: 14 of 15 checks pass, mutation end_any; fails: PA1 
rm_sign: 13 of 15 checks pass, mutation rm_sign; fails: PG1 PG2 
cls_sign: 11 of 15 checks pass, mutation cls_sign; fails: PG1 PG2 PT1 PT1
```

```
lab_flip: 23 checks, 8 fail, mutation lab_flip; fails: G1.X30_B0.175_h0.01 G1.X30_B0.175_h0.005 G1.X30_B0.2_h0.01 G1.X30_B0.2_h0.005 G1.X60_B0.175_h0.01 G1.X60_B0.2_h0.01 G1.X30_B0.155_h0.01 G1.X30_B0.155_h0.005 
drop_dec: 23 checks, 8 fail, mutation drop_dec; fails: G3.X30_B0.175_h0.01 G3.X30_B0.175_h0.005 G3.X30_B0.2_h0.01 G3.X30_B0.2_h0.005 G3.X60_B0.175_h0.01 G3.X60_B0.2_h0.01 G3.X30_B0.155_h0.01 G3.X30_B0.155_h0.005 
h_shift: 23 checks, 3 fail, mutation h_shift; fails: G5.B0.175 G5.B0.2 G5.B0.155 
x60_shift: 23 checks, 2 fail, mutation x60_shift; fails: G6.B0.175 G6.B0.2 
x60_flip: 23 checks, 2 fail, mutation x60_flip; fails: G7.B0.175 G7.B0.2 
win_first: 23 checks, 0 fail, mutation win_first; fails: 
frac_loose: 23 checks, 0 fail, mutation frac_loose; fails: 
log_off: 23 checks, 0 fail, mutation log_off; fails: 
fit_lin: 23 checks, 0 fail, mutation fit_lin; fails: 
floor_off: 23 checks, 0 fail, mutation floor_off; fails: 
es_off: 23 checks, 0 fail, mutation es_off; fails: 
end_any: 23 checks, 0 fail, mutation end_any; fails: 
dist_ps: 23 checks, 10 fail, mutation dist_ps; fails: G3.X30_B0.175_h0.01 G3.X30_B0.175_h0.005 G3.X30_B0.2_h0.01 G3.X30_B0.2_h0.005 G3.X60_B0.175_h0.01 G3.X60_B0.2_h0.01 G3.X30_B0.155_h0.01 G3.X30_B0.155_h0.005 G5.B0.175 G5.B0.2
```

`frac_loose`, `win_first`, `log_off`, `fit_lin`, `floor_off`, `es_off`, `end_any` are blind in the synthetic analysis (a clean plateau, nothing to exclude): they fire on the
planted series checks above. The reader units mutation `m_full` (M = r) is seen by PG and PT only. `floor_off` and `dist_ps` are the two that change the
series of record (PA2 and PA1).

## Development stand-in (no result)

B = 0.2, h = 0.02, X = 30, edge 0.06768428220796632 (bracket 5.1e-12): M_max at d = 1e-10, 1e-8, 1e-6, 1e-5 (RC) and 1e-3 (LTd) = 0.629, 0.590, 0.554, 0.542, 0.554.
r_AH is largest at the start of the stretch in these. It sets the sizes (about 0.5 to 1.2 s per point at h = 0.02). It is not part of any verdict.

## Runs

- **Rows** to read: the stored RC and LTd points with 2 widths <= d <= 1e-2, i.e. (B, h, X): 0.175/0.01/30 61, 0.175/0.005/30 50, 0.2/0.01/30 43, 0.2/0.005/30 38, 0.175/0.01/60 69,
  0.2/0.01/60 66, 0.155/0.01/30 19, 0.155/0.005/30 19 (counts before the floor; from `inv4.py`, stored labels only), then the fill step.
- **Order**: the points of the verdict first (d >= d_floor, ascending d), then those below the floor. Resumable: a point already read is skipped.
- **Lanes** (detached, `nice 10`, `NUMBA_NUM_THREADS=1`): L1 h = 0.005 X = 30, B = 0.175, 0.2, 0.155 in turn (about 5-6.3 GB); L2 X = 60 h = 0.01, B = 0.175 then 0.2 (one at a time, about
  7-8 GB); L3 h = 0.01 X = 30, B = 0.175, 0.2, 0.155 in turn (about 1.5 GB). At most two h = 0.005 processes at once. Memory is reported on the issue, nothing stops or kills a process because
  of it.
- **Pilot**: the hardest case, X = 60 B = 0.175 h = 0.01, d = 3.2e-16 (`--order=asc --limit=1`), 30 minutes of wall as the stop condition.
- **Contents**: `series/X<X>_B<B>_h<h>.jsonl` (one row per point: label, stretches, M_start/M_max/M_end, r_*, x_*, ncol, nmulti, `same_label`, `bit_equal`, secs, RSS), `prof/<series>/<src>_<tag>.npz`
  (the profile i, x+, r, r_-, multiplicity of the last stretch), `planted/` (development logs, mutation effects), `logs/` (lane logs, never overwritten), `analysis_*.json`.

## Real G1 mutation (rm_sign on the read, run after the reads)

`read --raw=I396-mac/mut_rm_sign --B=0.2 --h=0.01 --X=30 --mutate=rm_sign --limit=60` re-reads the 43 stored points of the series with #381's reader mutation `rm_sign` (the sign of
r_- flipped). Rows are in `mut_rm_sign/series/`, the log is `logs/mut_rm_sign_real_read.log`; the real series and profiles are untouched. Result over 44 rows (43 points; the first was read in an
earlier call as well): 18 labels equal the stored (RC to RC), 17 LTd become U and 9 RC become U; 0 of 44 stretch lists equal the stored. G1 as gated (labels) fails on the mutated rows: it can fail on real data.

## Result

`analyze`: 25 checks, 0 fail (`logs/analyze_real.log`, `analysis_real.json`). Declared test on M_max: B = 0.175 and 0.2, both h, both X: LOG (M rises toward the edge, S1 0.054 to 0.095 above the
LIMIT bar 0.05); B = 0.155: LIMIT (S1 0.029, M_gap 0.529, window 6.15 decades, local slope still negative). M_max >= 0.517 at all included points. A logarithm and a small negative power fit
equally (0.1 % rms). Graphs: `M_vs_d.svg`, `M_start_max_end_vs_d.svg` (`graph_gap.py`, table in `logs/graph_gap.log`). Note and tables:
`notes/wormhole_evolution/settled_mass_prompt_gap.md`, `..._output.txt`, `..._table_output.txt` on branch `wip/i396-edge-mass` (2056178). Post hoc and not gated: tables E and F of the table script
(rise against the flat part, the two rise forms, M against the start x+).
