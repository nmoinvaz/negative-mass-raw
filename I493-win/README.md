# I493-win: G at D = 6, the departure-slope pairs with p*_h bisected on this machine, and B = 0.2 to t = 75 (#493)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/493. Code: main bdbc02d or later,
unchanged (#326's `drift_b6_long.py bisect`, #324's `departure_lifetime.py pair --B --bis`), worktree `C:\Users\nathan\Source\negative-mass-i451`.
The analysis is the coordinator's: `python3 departure_slope_b.py --folder=I493-win --tcap=0.2:75` from `notes/wormhole_evolution` (main 4847837 or later).

## Why

#451's pairs used p*_h bisected on dh610 (#228, #326). At the finest h several did not separate on the laptop (fates (−1, −1) and (+1, +1)), and
B = 0.2's had no event by t = 28. `cross_machine_fate.py` (main 4847837) reran on the Mac #228's last points and p*_h ± 1e-11 at B = 0.04,
h = 0.00125: the Mac keeps dh610's fates and the triangle (X = 27, 28) does not change T, while the laptop's p*_h + 1e-11 collapsed. So the
offset is the machine's. Here each threshold whose pairs run on the laptop is bisected on the laptop.

## What runs

| lane | steps |
|---|---|
| 0 | bisect B = 0.04 hk 1, its pairs; bisect B = 0.04 hk 2, its pairs |
| 1 | bisect B = 0.07 hk 2, its pairs; bisect B = 0.2 hk 1, its pairs (t ≤ 75) |
| 2 | pairs B = 0.2 hk 2 (t ≤ 75) from #451's bisection on this machine (`I451-win/runs/bisect_B0.2_hk2`) |

- Bisection: `drift_b6_long.py bisect --B=B --hk=K --out=runs\bisect --resume=resume\D6_B<B>_h<h>.jsonl --tol=1e-12`, with `--capm=0,0` at
  B = 0.04 and 0.07, so each run's triangle is the job's own (14 + ln(1/(hi − lo))/W, as #228 ran them); B = 0.2 keeps #326's cap model.
- `resume\*.jsonl`: the points of #228's and #326's bisections farther than 1e-9 from their p*_h (`python3 make_resume493.py`, run on the Mac;
  22 to 27 points kept per bisection, nearest 1.1e-9 to 2.0e-9). The offsets seen are 1e-12 to 1e-11, so these fates cannot depend on the
  machine; every run within 1e-9 of p*_h is made here.
- Pairs: `departure_lifetime.py pair --D=6 --hk=K --delta=δ --tcap=X --B=B --bis=DIR --out=runs\pairs`, δ = 1e-11 and 1e-12, X = 28
  (B = 0.04, 0.07) and 75 (B = 0.2; #451's bisection ran to T = 66.35 at 4.2e-13 from p*_h).
- B = 0.07 at hk 1 is not rerun: #451's pairs there separated at both δ on #228's p*_h.
- Estimate: lane 0 about 1 h, lane 1 about 2 h, lane 2 about 1.5 h (from #451's step times). Cap 4 h per step.

## Criteria (declared by the coordinator before the runs, 2026-11-30)

- RUNS: every step rc 0; each bisection here reaches hi − lo ≤ 1e-12, not stopped, with its final lo and hi run on this machine (not taken
  from `resume`); every pair has fates (−1, +1) with both events inside its t ≤ X.
- XS (one machine is self-consistent): every #451 run (`I451-win/runs/pairs`) at a (B, h) bisected here has the fate the new bracket gives it,
  −1 at or below lo and +1 at or above hi (runs without an event are not compared). It predicts the laptop's p*_h at B = 0.04 hk 1 below
  #228's − 1e-12, at B = 0.04 hk 2 above #228's + 1e-11, and at B = 0.07 hk 2 between #228's + 1e-12 and + 1e-11.
- SLOPE (#451's): in each window of two decades of each (B, h), |slope / model − 1| ≤ 0.02 for r_th/(W − ṙ) (REL) and r_th/W (ABS), read with
  #324's reader unchanged.
- XM (reported): each p*_h here minus #228's or #326's.
Controls: `--mutate=memo_ends` fails RUNS for each bisection, `--mutate=xs_flip` fails XS, `--mutate=w_scale` fails SLOPE and #324's PLR
(each tested on the Mac on stored folders before the runs). The runner reports numbers only.

## Run history

Launched 2026-11-30 00:26:45 (local time, surface-laptop-4) through WMI, one `conhost.exe --headless powershell.exe -File run_lane.ps1 -Lane L`
per lane; below-normal priority, one thread per step.

| lane | conhost pid | lane powershell pid | keepawake pid |
|---|---|---|---|
| 0 | 21368 | 23176 | 9796 |
| 1 | 24604 | 8456 | 14924 |
| 2 | 23632 | 19812 | 22640 |

`memsample.ps1` pid 23256. The machine had no other python load at launch (19.5 GiB free). The numbers by step are in `tables.md`
(`table493.py`, run after the last lane ended).

All three lanes ended 2026-11-30 02:52:26 (lane 0 01:32:22, lane 1 02:43:13, lane 2 02:52:26); 14 steps, all rc 0; no `.err` file holds text; the keep-awake
processes logged their ends and `memsample.ps1` stopped on its own. Copied by `table493.py` into `tables.md`, which also holds the 10 pairs' (20 runs') event times and
localization crossings. Nothing below is interpreted.

#### Steps

| lane | step | start | end | rc | wall | peak working set (GiB) |
|---|---|---|---|---|---|---|
| 0 | bisect_B0.04_hk1 | 00:26:46 | 00:34:51 | 0 | 8 min 05 s | 0.14 |
| 0 | pair_B0.04_hk1_d1e-11 | 00:34:51 | 00:37:17 | 0 | 2 min 26 s | 0.15 |
| 0 | pair_B0.04_hk1_d1e-12 | 00:37:17 | 00:39:22 | 0 | 2 min 05 s | 0.15 |
| 0 | bisect_B0.04_hk2 | 00:39:22 | 01:13:19 | 0 | 33 min 57 s | 0.15 |
| 0 | pair_B0.04_hk2_d1e-11 | 01:13:19 | 01:23:24 | 0 | 10 min 05 s | 0.18 |
| 0 | pair_B0.04_hk2_d1e-12 | 01:23:24 | 01:32:22 | 0 | 8 min 58 s | 0.18 |
| 1 | bisect_B0.07_hk2 | 00:26:46 | 01:03:34 | 0 | 36 min 48 s | 0.15 |
| 1 | pair_B0.07_hk2_d1e-11 | 01:03:34 | 01:15:38 | 0 | 12 min 04 s | 0.17 |
| 1 | pair_B0.07_hk2_d1e-12 | 01:15:38 | 01:25:47 | 0 | 10 min 09 s | 0.18 |
| 1 | bisect_B0.2_hk1 | 01:25:47 | 02:13:26 | 0 | 47 min 39 s | 0.17 |
| 1 | pair_B0.2_hk1_d1e-11 | 02:13:26 | 02:28:06 | 0 | 14 min 40 s | 0.18 |
| 1 | pair_B0.2_hk1_d1e-12 | 02:28:06 | 02:43:13 | 0 | 15 min 07 s | 0.19 |
| 2 | pair_B0.2_hk2_d1e-11 | 00:26:46 | 01:48:46 | 0 | 1 h 22 min 00 s | 0.25 |
| 2 | pair_B0.2_hk2_d1e-12 | 01:48:46 | 02:52:26 | 0 | 1 h 03 min 40 s | 0.25 |

Minimum free physical memory in memlog.csv: 12.79 GiB (858 samples).

#### Bisections

| B | hk | h | lo | hi | hi - lo | p*_h | new runs | stored points replayed | resume lines | lo new | hi new | stopped | error | secs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 2 | 0.00125 | 0.0014614439113490025 | 0.0014614439118869665 | 5.380e-13 | 0.0014614439116179844 | 12 (summary runs 37) | 23 | 23 | True | True | None | None | 2035 |
| 0.04 | 1 | 0.0025 | 0.0018753606072821 | 0.0018753606078397301 | 5.576e-13 | 0.0018753606075609152 | 13 (summary runs 37) | 22 | 22 | True | True | None | None | 484 |
| 0.07 | 2 | 0.00125 | 0.004564392951443834 | 0.004564392952267592 | 8.238e-13 | 0.004564392951855713 | 12 (summary runs 38) | 24 | 24 | True | True | None | None | 2207 |
| 0.2 | 1 | 0.0025 | 0.07681202535108508 | 0.07681202535195637 | 8.713e-13 | 0.07681202535152074 | 12 (summary runs 41) | 27 | 27 | True | True | None | None | 2858 |

#### p*_h here and in #228's or #326's bisection (copied)

| B | hk | folder read by the pairs | p*_h here or read | earlier folder | earlier p*_h | difference |
|---|---|---|---|---|---|---|
| 0.04 | 1 | I493-win/runs/bisect/D6_B0.04_h0.0025/summary.json | 0.0018753606075609152 | I228-dh610/runs/bisect/D6_B0.04_h0.0025/summary.json | 0.0018753606086761754 | -1.115e-12 |
| 0.04 | 2 | I493-win/runs/bisect/D6_B0.04_h0.00125/summary.json | 0.0014614439116179844 | I228-dh610/runs/bisect/D6_B0.04_h0.00125/summary.json | 0.001461443898168885 | +1.345e-11 |
| 0.07 | 2 | I493-win/runs/bisect/D6_B0.07_h0.00125/summary.json | 0.004564392951855713 | I228-dh610/runs/bisect/D6_B0.07_h0.00125/summary.json | 0.004564392949384441 | +2.471e-12 |
| 0.2 | 1 | I493-win/runs/bisect/D6_B0.2_h0.0025/summary.json | 0.07681202535152074 | I326-dh610/runs/bisect/D6_B0.2_h0.0025/summary.json | 0.07681202535064943 | +8.713e-13 |
| 0.2 | 2 | I451-win/runs/bisect_B0.2_hk2/D6_B0.2_h0.00125/summary.json | 0.07658660203644341 | (not found) | | |

#### New runs at amplitudes the earlier bisection also ran

| B | hk | new runs also in the earlier points | same fate | different fate |
|---|---|---|---|---|
| 0.04 | 2 | 8 | 7 | 1 |
| 0.04 | 1 | 9 | 8 | 1 |
| 0.07 | 2 | 11 | 10 | 1 |
| 0.2 | 1 | 12 | 11 | 1 |

| B | hk | A | earlier fate (T) | here fate (T) | A minus the earlier p*_h |
|---|---|---|---|---|---|
| 0.04 | 2 | 0.0014614439048934347 | 1 (16.6921) | -1 (13.4925) | +6.725e-12 |
| 0.04 | 1 | 0.0018753606078397301 | -1 (14.7379) | 1 (18.2098) | -8.364e-13 |
| 0.07 | 2 | 0.004564392950620077 | 1 (22.1687) | -1 (17.5539) | +1.236e-12 |
| 0.2 | 1 | 0.07681202535108508 | 1 (66.7986) | -1 (45.8400) | +4.357e-13 |

#### Fates per pair

| B | hk | delta | tcap | fate40 (-, +) | T40 (-, +) | fate_loc (-, +) |
|---|---|---|---|---|---|---|
| 0.04 | 1 | 1e-11 | 28 | (-1, 1) | (13.2211, 16.3183) | (-1, 1) |
| 0.04 | 1 | 1e-12 | 28 | (-1, 1) | (14.2517, 17.4143) | (-1, 1) |
| 0.04 | 2 | 1e-11 | 28 | (-1, 1) | (13.2220, 16.3209) | (-1, 1) |
| 0.04 | 2 | 1e-12 | 28 | (-1, 1) | (14.2084, 17.1942) | (-1, 1) |
| 0.07 | 2 | 1e-11 | 28 | (-1, 1) | (16.0336, 20.4822) | (0, 1) |
| 0.07 | 2 | 1e-12 | 28 | (-1, 1) | (16.9670, 23.6236) | (0, 1) |
| 0.2 | 1 | 1e-11 | 75 | (-1, 1) | (39.0730, 56.6410) | (1, 1) |
| 0.2 | 1 | 1e-12 | 75 | (-1, 1) | (44.6679, 63.6697) | (1, 1) |
| 0.2 | 2 | 1e-11 | 75 | (-1, 1) | (39.0968, 56.6896) | (1, 1) |
| 0.2 | 2 | 1e-12 | 75 | (-1, 1) | (44.1509, 62.0955) | (1, 1) |

Bisection rows: `new runs` are the stored points without `memo`, `stored points replayed` those read from `resume`; the final `lo` and `hi` of each were run here.
B = 0.2, hk 2 is #451's bisection on this machine (`I451-win/runs/bisect_B0.2_hk2`), read by lane 2's pairs, not rerun.
