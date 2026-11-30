# I329-rpi5: the roundoff floor of p*ₕ at the finest h of D = 5 and 6 (h = 0.0025/√2 and 0.00125), family S

Machine: rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores, 8 GB, shared with choptuik-large-d; `np.longdouble` is IEEE binary128, nmant 112).
Issue: https://github.com/nmoinvaz/negative-mass/issues/329 (follows #227, #226, #40). Coordinator: t2x. At most 2 processes, nice 10, one thread each.
Code: negative-mass `notes/wormhole_evolution/extended_bisect_fine.py` on `wip/i329-floor-fine`; it imports #227's `extended_bisect.py` unchanged.
Status words as in AGENTS.md: every result is *numerical evidence*.

This README is extended before each part is read: the pilot (cost only, no check) first, then the declared criteria, planted cases and mutations before any real reading.

## Pilot (cost only; no check is read from it)

Commit of the script: the first commit of `extended_bisect_fine.py` on `wip/i329-floor-fine` (the `point`, `f64point` commands). Started 2026-11-30 03:56 (rpi5-ubuntu local time), `nice 10`, one thread, `/usr/bin/time -v`, stop condition 4 h.

| run | A | fate, T, event row | wall | peak RSS | per cell |
|---|---|---|---|---|---|
| binary128, variant F, D = 6, h = 0.00125, row cap 13028 (tmax0 = 19) | 6.93955343786e-05 (#40's lo + 4.5e-15) | +1 (expansion), 17.0015, 9617 | 882 s (data 6.8 s, sweep 875.5 s) | 150 MB | 5.32 µs (1.64e8 cells) |
| float64 (numba `threshold.point`), D = 6, h = 0.00125 | 6.93955343786e-05 | -1 (collapse), 13.148, 7437 | 35 s | 200 MB | |
| float64, D = 5, h = 0.0017677669529663686 | 1.8020931233877496e-05 (#226's p*) | +1, 20.09, 8036 | 32 s | 180 MB | |

The binary128 run lies on the expansion side at an amplitude where float64 collapses: the binary128 p* is below float64's at this amplitude (float64 minus binary128 > 0, as at #227's h).
The cost of a binary128 run is rows to the event times the column cap Nc (the sweep stops when the event row is complete, diagonal `best + Nc + 1`); Nc follows the longest lifetime seen. Raw: `pilot/`.

## Declaration, part 1 (written 2026-11-30 04:31 PST; no result of a run of record has been read)

**Order.** The two runs of record (`fbD6`, `fbD5`, binary128 bisections) were launched at 04:18 from the lane lists in `lists/`, before this part was
written; their output files, and every later job's, are not read until the declaration (this part and part 2) is complete. Part 2 adds the effects of the
mutations of the controls that run at D = 5 and 6 (the development runs, queued ahead of the stall and float64 runs of record). The dev material is in `dev/`.

**Coordinator's correction (2026-11-30).** The brief's `point` command and PL4 do not exist in `extended_bisect.py`: it has no `point` in `main()`, and its docstring
names PL1 to PL4 but defines PL1 to PL3. We use PL1 to PL3 (as `extended_bisect_fine.py` runs them at the fine h) and #227's noise model, and the pilot above is the cost
run (`extended_bisect_fine.py point`). Other facts about `extended_bisect.py`, reported not changed (it stays unchanged): its runner caps (jmax 5000, tmax0 8) fail at the fine h;
`--f64tol` defaults to 1e-14 (we pass 1e-16); #227's K4 at e = 7, 8 is not usable at the fine h, because the floor moves T by about one row there, so FK4 uses e <= 6.

**Runs of record** (queue `scripts/launch_I329.sh`, two lanes, `nice 10`, one thread each; code at `12cc4fb`, `commit.txt`):

| job | what | D = 6 | D = 5 |
|---|---|---|---|
| `fbisect` variant F | binary128 bisection to hi - lo <= 1e-16, row cap `--jmax=40000`, `--tmax0` | h = 0.00125, [6.9395434378600135e-5, 6.9395634378600135e-5], tmax0 16 | h = 0.0017677669529663686, [1.8020831233877497e-5, 1.8021031233877497e-5], tmax0 19 |
| `f64` (`extended_bisect.py`) | K = 8 float64 bisections, `bracket_k(k)`, `--f64tol=1e-16` | X = 16 | X = 20 |
| `fstall` | 8 pairs p_c -/+ delta_k (delta_k = 1e-10 (1 + 0.0731 k)), `--noise=1`, window W t in [10, 17] | p_c = 6.939553437860014e-05 (#226), tmax 8.5 | p_c = 1.8020931233877496e-05 (#226), tmax 11 |
| coarse `fstall --noise=1` | the same noise model at #227's h | h = 0.005, p_c = 0.0011155147989984474, tmax 8.5 | h = 0.0070710678118654745, p_c = 0.0002884790369034818, tmax 11 |

The binary128 brackets are #40's midpoint -/+ 1e-10 (`scripts/bracket.py`; #40's own width is 9e-15). X: `threshold.py` needs sqrt(2) X above the longest lifetime; the lifetime at width 1e-16 is
about 25.4 (D5) and 21.1 (D6) by the log law with W = 1.72770, 2.16486 and c_+ = 4.05, against sqrt(2) X = 28.3 and 22.6. The finest-h row cap and tmax0 are the ones in the table (the coordinator
approved a cap set in the fine script, declared here before the runs finished). FX tests that X does not matter at #40's bracket ends.

**Disclosure.** The pilot (above) showed T = 17.0015 at D = 6 for one amplitude, which by the log law means |A - p*_binary128| is about 6.6e-13 there. That was read before the bars below were
declared. It is one amplitude, not an rms; the bars are the acceptance's (factor 3) and #227's, none chosen from it.

**Pre-declared reporting.** A failed check is reported as failed and not changed; no bar is changed after any real result is read. The exponent is a = ln(rms_fine / rms_coarse) / ln(h_coarse / h_fine);
its error bar is a bootstrap over the K = 8 brackets at each h (a spread over bracket choices, not a rigorous bound). The rms is over the K = 8 float64 offsets p*_float64 - p*_binary128
(binary128 p* = midpoint of its final bracket, within 5e-17).

### Checks, bars, mutations (dev effects so far)

Controls at the fine h (`extended_bisect_fine.py fcontrols --Ds 5|6`, commit `782af5c`, worktree `~/Source/negative-mass-i329-ctl`):

| id | check | bar | `--mutate=` | dev-run effect |
|---|---|---|---|---|
| FK1-D | float64 numpy sweep = numba kernel (fate, event cell, T) at 6 amplitudes | all equal | `quad_h` (h x 1.01 in the sweep) | part 2 |
| FK3-D | variant F binary128 data against float64 data, first 3000 nodes | r within 1e-13, phi within 1e-14, rays mirror exactly | `amp_scale` (A x (1 + 1e-8)) | part 2 |
| FK4-D | binary128 sweep on the float64 data = the float64 event at e = 3, 4, 5, 6 | all equal | `quad_h` | part 2 |
| FX-D | float64 fate and event cell at #40's bracket ends unchanged for X in {X40, 20/16, 24/20} | both ends equal | `x_small` (X40 = 8) | part 2 |
| FPL1-D | PL1 planted threshold at q = sqrt(2) h_f: recovered to 1e-24, every point on its side, T monotone, slope within 3e-3 | as stated | `float_cast` (#227's) | D6, `dev/planted_runs/fpl_float_cast.txt`: FAIL, \|p* - p0\| = 2.1e-21 |
| FPL3-D-f | PL3 planted floor f = 3e-12 and 3e-11: first wrong-side point at e in [e_f - 1, e_f + 2] over 8 draws | as stated | `floor_off` (f = 0) | D6 mutated FPL3 not yet computed: part 2 |
| PS1-D | planted p-shift (5e-12 at D6, 1e-12 at D5) through the stall projection returns eps = shift | within 0.05 | `ps_shift2` (shift x 2) | D4 (`dev/d4/ps1*.log`): pass 1.0000 / 1.0000; mutated FAIL 2.0000 / 2.0000 |

Analysis (`extended_bisect_fine.py fanalyze --raw=$RAW`; commit `ac5a55a` plus the next commit (mutated summaries to their own file), see `commit.txt`). S0 to S3 are `analyze_stall` of #227 at the fine h with its bars
(rate within 2e-2, floor factor 3, nmin 4); the others are new. Planted dataset: #227's raw files with the fine offsets scaled by exactly 4^1.3 (a_true = 1.3) and the noise offsets 1.5 times the stall
(`dev/make_planted.py`, `dev/planted/`, results `dev/planted_runs/`). Unmutated: 21 of 21 checks pass, a recovered at 1.300.

| id | check | bar | `--mutate=` | planted-set effect (checks that fail) |
|---|---|---|---|---|
| S0, S1 | pair profile and \|r_f64 - r_b128\| grow as W over the window | rate within 2e-2 of W | `t_unit` | S0, S1, H1 at D5 and D6 |
| S2 | seed-predicted rms floor within a factor 3 of the measured rms, at the finest h | factor 3 | `seed_scale` | S2, S3 at D5 and D6 |
| S3 | seed-predicted mean offset has the measured sign and is within a factor 3 | factor 3, sign | `offsets_scaled` (offsets x 1e-4) | S2, S3, H1, N1, N2 at D5 and D6, and X1 |
| KF-D | K >= 8 float64 bisections each ended at hi - lo <= 1e-16 with no run static through X | as stated | `drop_k` (first 4 only) | KF-D5, KF-D6, H1-D5 (on #227's own D5 record KF fails: its k = 3 stopped static through X at width 2.7e-13) |
| H1-D | #227's coarse ratio predicted/measured rms (0.82 at D5, 0.77 at D6) reproduced from its raw files | within 0.005 | `coarse_off` (coarse offsets x 1.1) | H1-D5, H1-D6 |
| H2-D | exponent a of the seed-predicted offset agrees with the measured exponent | within 0.25 | `rms_swap` (measured fine and coarse swapped) | H2, H3 at D5 and D6 |
| H3-D | exponent of the planted-noise offset agrees with the measured exponent | within 0.25 | `rms_swap` | as H2 |
| N1-D, N2-D | planted 2^-52 noise per node (`fstall --noise=1`, 8 pairs, 16 draws) reproduces the measured rms at the finest (N1) and the coarsest (N2) h | factor 3 | `nrows_x10` (noise offsets x 10) | N1, N2 at D5 and D6 (ratios 12.3 and 11.5) |
| X1 | the one-machine rms at D6, h = 0.00125 accounts for #451/#493's cross-machine offset 1.3e-11 (family G, D = 6, B = 0.04, same h) | offset <= 3 rms | `xm_scale` (offset x 10) | X1 (offset/rms 22.1; 2.2 unmutated) |

The noise run at D = 4, h = 0.02 (dev, 8 pairs, `dev/d4/noise_baseline.txt`): noise rms 1.33e-14 against #227's measured 1.85e-14 (ratio 0.72); `--mutate=noise_x10`: 1.13e-13 (6.3 times the measured, so N1
would fail); `--mutate=noise_off`: 8.0e-22 (4e-8 times, fails). Each is a dev run on 2 pairs (4 draws), the mutation switches the noise inside `fstall`.

**Not tested here (caveat declared now).** X1 compares family S one-machine offsets with family G cross-machine offsets: the rms of S at (D = 6, h = 0.00125) is not the rms of G at the same (D, h, B), and X1
passing or failing says only whether the S floor is of the size of the G offsets. Offsets at the other (B, h) of #451/#493 (1e-12 to 2.5e-12) are reported next to the S rms, not checked.

## Declaration, part 2 (written 2026-11-30 10:36 PST; `fbD5` and `fbD6` have finished and are unread; `stD5`, `stD6`, the float64 and the coarse noisy runs are still to run or running)

The development runs of the controls at the fine h finished (`runs/ctl/`, `runs/ps1/`; exit 0 unmutated, exit 1 mutated). Each unmutated control passes and each mutation fires on its target:

| id | unmutated (D5 / D6) | mutation | mutated (D5 / D6) |
|---|---|---|---|
| FK1 | 6 of 6 equal / 6 of 6 equal | `quad_h` | FAIL 0 of 6 / FAIL 0 of 6 |
| FK3 | r 6.6e-15, phi 1.1e-16 / r 6.1e-15, phi 1.1e-16 (bars 1e-13, 1e-14), mirror 0 | `amp_scale` | FAIL r 6.4e-14, phi 1.8e-13 / FAIL r 5.1e-14, phi 6.9e-13 |
| FK4 | 8 of 8 equal / 8 of 8 | `quad_h` | FAIL 0 of 8 / FAIL 0 of 8 |
| FX | 2 of 2 ends equal for X = 18, 20, 24 (latest event column 8101) / X = 15, 16, 20 (7506) | `x_small` | FAIL 0 of 2 / FAIL 0 of 2 |
| FPL1 | \|p* - p0\| 5.9e-26, slope 0.84605 / 5.9e-26, 0.84604 | `float_cast` (#227's) | D6 FAIL 2.1e-21 (`dev/planted_runs/fpl_float_cast.txt`) |
| FPL3 3e-12 | first wrong e 12.0 in all 8 draws, window [10.5, 13.5] / the same | `floor_off` | FAIL, no wrong-side point in any draw / FAIL |
| FPL3 3e-11 | first wrong e 11.0 to 12.0, window [9.5, 12.5] / the same | `floor_off` | FAIL, none / FAIL |
| PS1 | eps/shift 1.0000 both sides (shift 1e-12; 16 diagonals) / 1.0000 (shift 5e-12; 13 diagonals) | `ps_shift2` | FAIL 2.0000 / FAIL 2.0000 |

`FPL1` also passes unmutated under `floor_off` (the floor is not part of PL1), which is expected: `floor_off` targets FPL3 only.

All checks declared in part 1 and part 2 are the checks of this task. No other check is added; plots and the closing table report their values.

**Reading order from here.** `stD5`/`stD6` and the float64 runs feed `fanalyze`; I read their outputs only through `fanalyze` and `plot_floor.py`, after the coarse noisy stalls (`csD5`, `csD6`) have run. The binary128 bisection results (`runs/D5F`, `runs/D6F`) enter `fanalyze` through the same path.

## Result (written after the analysis was read; nothing above was changed)

`analysis/fanalyze.txt` (21 checks, 15 pass, 6 fail, exit 1), `analysis/plot_table.txt`, `analysis/per_bracket.txt` (`scripts/per_bracket.py`), `fine_summary.json`,
`floor_vs_h.svg` (`scripts/plot_floor.py`). The six failures are H2 and H3 at D = 5 and 6 (exponent of the seed-predicted and planted-noise offsets against the measured one,
bar 0.25), N1-D6 (planted noise 5.45 times the measured rms at h = 0.00125, bar 3) and X1 (#451/#493's 1.3e-11 is 12.0 times the one-machine rms, bar 3). No criterion was
changed after the data were read. `runs/` holds the runs of record, `runs/ctl/` and `runs/ps1*/` the controls and their mutations, `coarse/` the noisy stalls at #227's h.
Code of record: `commit.txt`. The SVG was not opened (this machine is not the coordinator's).
