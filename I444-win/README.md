# I444-win: G at D = 6 at h = 0.00125, B = 0.15 (p*ₕ to 1e-12) and B = 0.2 (a second h) (#444, #445)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285`. Code: `notes/wormhole_evolution/drift_b6_long.py` (#326) on main,
unchanged, worktree `C:\Users\nathan\Source\negative-mass-i444`. Issues: https://github.com/nmoinvaz/negative-mass/issues/445 (lane 0)
and /444 (lane 1).

## Method (coordinator, 2026-11-29, before the runs)

- Lane 0 (#445): `bisect --B=0.15 --hk=2 --resume=<#326's HC points.jsonl> --tol=1e-12 --capm=2.0,1.8`: #326's HC bisection (bracket
  1.94e-9 after 29 runs) continued by about 11 halvings to 1e-12, its stored points returned as `memo`, with #326's cap model for
  B = 0.15; then `pair --B=0.15 --hk=2 --delta=1e-10 --tcap=60`.
- Lane 1 (#444): `bisect --B=0.2 --hk=2 --tol=5e-10` (default cap model 2.5, 6), then `pair --delta=3e-9 --tcap=60` at hk = 2 (this
  bisection) and at hk = 1 (#326's bisection of record at h = 0.0025, `I326-dh610/runs/bisect`).
- Cost: on dh610 a run at h = 0.00125 took about 200 to 500 s (#326: 29 runs in 5867 s); the laptop is 2 to 3 times slower, so 3 to 5 h
  per lane, and lane 1's full bisection longer. Memory per run is not recorded in #326: measure it in the first run and report it on the
  issue after the first hour (report only; nothing is stopped over memory). The coordinator waives #326's 2 h stop: the stop is 10 h per
  lane.

## Criteria (declared now; the analysis is the coordinator's)

- #445: hi − lo ≤ 1e-12 with no stop; the pair's fates (−1, +1) with both events inside X = 60 (JOB6L); ṙ(8, 10, 12) within 1e-4 of the
  h = 0.0025 pair's (#326's HC); max |odd| ≤ 3e-4 over t ≤ 12.
- #444: hi − lo ≤ 5e-10 with no stop; the pairs' ṙ(8, 10, 12) at the two h within 1e-4; max |odd| ≤ 3e-4 over t ≤ 12 at both h; the
  center-offset effect reported (the pair at p*ₕ + w/2 against p*ₕ, w the final bracket, if the run budget allows).

## Run history

Code: `drift_b6_long.py` (#326) on main fabfb55 (worktree `C:\Users\nathan\Source\negative-mass-i444`, detached), unchanged; the venv of the earlier
runs (Python 3.14.10, numpy 2.5.4, numba 0.68.1). `run_lane.ps1` and `keepawake.ps1` are the coordinator's; `memsample.ps1` is mine (#393's
with the filter `drift_b6_long.py`: every 10 s the free memory and each such process's pid, parent pid, working set and peak into
`memlog.csv`; it only reports).

- **Launch** 2026-11-29 03:34:12 through WMI with `conhost.exe --headless` (`run_lane.ps1 -Lane 0` for #445 and `-Lane 1` for #444, conhost
  pids 17140 and 20696, their powershells 7920 and 17968; one keep-awake per lane, started 03:34:19; `memsample.ps1`), at below-normal
  priority; 21.77 GiB free.
- **Ends**: lane 0 finished 05:45:48 (`lane0_done` reads `done`; keep-awake end 05:45:52), 2 h 11 min 36 s after the launch; lane 1 finished
  06:15:49 (`lane1_done` reads `done`; keep-awake end 06:15:52), 2 h 41 min 37 s after the launch. Every step returned rc 0 and the five
  job `.err` files are empty. The README expected 3 to 5 h per lane; the stop was 10 h. Both `queue_lane<L>.log` are complete and `queue.log`
  holds the four keep-awake lines. Raw was pushed after hour 1 (b437fd86, with the report on #445) and hour 2 (1f039d70) and at the end.
- **Files**: the six stall npz files are 31.4 to 76.5 MB each (none over the 90 MB line; the largest is `pair_B0.15_hk2`'s side 1, 76534713
  bytes), `runs/` is 352500706 bytes in all; the logs are under 8 kB each and `memlog.csv` is 0.11 MB.

### Lane 0 (#445): B = 0.15 at h = 0.00125 (hk = 2), bisection resumed from #326's HC points to 1e-12, then the pair at delta = 1e-10

| Step | rc | start | end | wall (queue log) | peak working set (GiB) |
|---|---|---|---|---|---|
| `bisect_B0.15_hk2` | 0 | 03:34:12 | 05:19:44 | 6332 s | 0.20 |
| `pair_B0.15_hk2` | 0 | 05:19:44 | 05:45:48 | 1564 s | 0.46 |

The bisection's closing line (`logs\bisect_B0.15_hk2.log`; the log's bracket against the criteria's bar of 1e-12):

```
bisect D=6 B=0.15 h=0.00125: p* = 3.379532949516932e-02, bracket 9.46e-13, 40 runs, 6331 s, stopped None, error None, bracket moves []
```

Runs 1 to 29 are #326's stored points (`stored, not run`, 0 s; the `--resume` file held 27 amplitudes, and runs 3 and 4 repeat the amplitudes
of runs 1 and 2, as stored points). The 11 runs that ran (X is the run's cap in the log; seconds and T are the log's; sampled max WS is the
largest working set of the lane's worker in that run's time window, samples every 10 s):

| run | X | A | fate | T | seconds | sampled max WS (GiB) |
|---|---|---|---|---|---|---|
| 30 | 43.3 | 3.379532903984374e-02 | -1 | 24.60378045138592 | 341 | 0.18 |
| 31 | 44.7 | 3.379532952401133e-02 | 1 | 41.29238437086492 | 530 | 0.18 |
| 32 | 46.1 | 3.379532928192754e-02 | -1 | 25.87922430795115 | 386 | 0.18 |
| 33 | 47.5 | 3.379532940296943e-02 | -1 | 27.312883306806878 | 410 | 0.18 |
| 34 | 48.9 | 3.379532946349038e-02 | -1 | 29.23002656729891 | 456 | 0.18 |
| 35 | 50.2 | 3.379532949375086e-02 | -1 | 38.028202692212524 | 574 | 0.19 |
| 36 | 51.6 | 3.379532950888109e-02 | 1 | 42.8444837555694 | 683 | 0.19 |
| 37 | 53.0 | 3.379532950131597e-02 | 1 | 44.22334197888316 | 731 | 0.19 |
| 38 | 54.4 | 3.379532949753342e-02 | 1 | 45.46254661291259 | 773 | 0.19 |
| 39 | 55.8 | 3.379532949564214e-02 | 1 | 46.399463097984764 | 800 | 0.20 |
| 40 | 57.2 | 3.379532949469650e-02 | -1 | 36.641389517610406 | 649 | 0.20 |

The pair (`pair_B0.15_hk2`, X = 60, slices t = 2 ... 57): its log lines, and the per-side table (the npz is
`runs\pair_B0.15_hk2\stall_D6_B0.15_h0.00125_d1e-10_side<s>.npz`):

```
stall D=6 B=0.15 h=0.00125 delta=1e-10 side=-1: 716 s, slices 24402, cross {'e:2.0': 11853, 'e:3.0': 24401}
stall D=6 B=0.15 h=0.00125 delta=1e-10 side=1: 847 s, slices 24289, cross {'e:2.0': 11853, 'e:3.0': 24288}
1562.9 s
```

| Pair | side | stall (s) | slices | cross | npz (bytes) |
|---|---|---|---|---|---|
| `pair_B0.15_hk2` (B = 0.15, h = 0.00125, delta = 1e-10) | -1 | 716 | 24402 | `{'e:2.0': 11853, 'e:3.0': 24401}` | 71680712 |
| `pair_B0.15_hk2` (B = 0.15, h = 0.00125, delta = 1e-10) | 1 | 847 | 24289 | `{'e:2.0': 11853, 'e:3.0': 24288}` | 76534713 |

### Lane 1 (#444): B = 0.2 at h = 0.00125 (hk = 2), bisection to 5e-10, then the pairs at delta = 3e-9 at hk = 2 and hk = 1

| Step | rc | start | end | wall (queue log) | peak working set (GiB) |
|---|---|---|---|---|---|
| `bisect_B0.2_hk2` | 0 | 03:34:12 | 05:50:25 | 8173 s | 0.21 |
| `pair_B0.2_hk2` | 0 | 05:50:25 | 06:11:21 | 1256 s | 0.46 |
| `pair_B0.2_hk1` | 0 | 06:11:21 | 06:15:49 | 268 s | 0.29 |

The bisection's closing line (`logs\bisect_B0.2_hk2.log`; the log's bracket against the criteria's bar of 5e-10):

```
bisect D=6 B=0.2 h=0.00125: p* = 7.658660195953138e-02, bracket 4.30e-10, 32 runs, 8171 s, stopped None, error None, bracket moves []
```

All 32 runs ran (runs 3 and 4 repeat the amplitudes of runs 1 and 2 and ran again, with the same fates and T). The runs (columns as above):

| run | X | A | fate | T | seconds | sampled max WS (GiB) |
|---|---|---|---|---|---|---|
| 1 | 15.0 | 1.283632073954982e-02 | -1 | 5.441186681230483 | 21 | 0.16 |
| 2 | 15.0 | 1.283632073954982e-01 | 1 | 5.358985517917547 | 27 | 0.16 |
| 3 | 15.0 | 1.283632073954982e-02 | -1 | 5.441186681230483 | 17 | 0.16 |
| 4 | 15.0 | 1.283632073954982e-01 | 1 | 5.358985517917547 | 26 | 0.16 |
| 5 | 15.0 | 7.059976406752401e-02 | -1 | 4.922347080534854 | 21 | 0.16 |
| 6 | 15.3 | 9.948148573151111e-02 | 1 | 5.687790171169291 | 29 | 0.16 |
| 7 | 16.6 | 8.504062489951755e-02 | 1 | 6.082002201680791 | 33 | 0.16 |
| 8 | 18.3 | 7.782019448352079e-02 | 1 | 11.100692581152312 | 60 | 0.16 |
| 9 | 20.1 | 7.420997927552239e-02 | -1 | 5.914064341148986 | 34 | 0.16 |
| 10 | 21.8 | 7.601508687952159e-02 | -1 | 7.467931492806425 | 46 | 0.16 |
| 11 | 23.5 | 7.691764068152118e-02 | 1 | 13.980384947534528 | 95 | 0.17 |
| 12 | 25.3 | 7.646636378052138e-02 | -1 | 9.292266988267716 | 64 | 0.17 |
| 13 | 27.0 | 7.669200223102128e-02 | 1 | 16.428742177392948 | 127 | 0.17 |
| 14 | 28.7 | 7.657918300577132e-02 | -1 | 12.986016036490946 | 100 | 0.17 |
| 15 | 30.5 | 7.663559261839631e-02 | 1 | 18.065694375839808 | 169 | 0.17 |
| 16 | 32.2 | 7.660738781208382e-02 | 1 | 19.907707540830764 | 202 | 0.18 |
| 17 | 33.9 | 7.659328540892757e-02 | 1 | 22.379045741077743 | 233 | 0.18 |
| 18 | 35.7 | 7.658623420734945e-02 | -1 | 17.64761749146326 | 188 | 0.18 |
| 19 | 37.4 | 7.658975980813851e-02 | 1 | 24.04074667686613 | 288 | 0.18 |
| 20 | 39.1 | 7.658799700774398e-02 | 1 | 25.879224307951155 | 329 | 0.18 |
| 21 | 40.9 | 7.658711560754672e-02 | 1 | 28.170250278995567 | 377 | 0.19 |
| 22 | 42.6 | 7.658667490744808e-02 | 1 | 32.80533522967339 | 430 | 0.19 |
| 23 | 44.3 | 7.658645455739876e-02 | -1 | 19.198832992691244 | 266 | 0.19 |
| 24 | 46.1 | 7.658656473242342e-02 | -1 | 21.64807410602615 | 302 | 0.19 |
| 25 | 47.8 | 7.658661981993575e-02 | 1 | 36.2843005931112 | 559 | 0.19 |
| 26 | 49.5 | 7.658659227617959e-02 | -1 | 24.16890978095619 | 371 | 0.19 |
| 27 | 51.3 | 7.658660604805767e-02 | 1 | 40.08146400808296 | 640 | 0.20 |
| 28 | 53.0 | 7.658659916211863e-02 | -1 | 26.57130507003749 | 436 | 0.20 |
| 29 | 54.7 | 7.658660260508815e-02 | 1 | 45.26809224808628 | 752 | 0.20 |
| 30 | 56.5 | 7.658660088360339e-02 | -1 | 28.430995904558106 | 496 | 0.20 |
| 31 | 58.2 | 7.658660174434577e-02 | -1 | 31.328365940469986 | 569 | 0.20 |
| 32 | 59.9 | 7.658660217471697e-02 | 1 | 49.15894731156526 | 863 | 0.21 |

The pairs: `pair_B0.2_hk2` at h = 0.00125 (this bisection), and `pair_B0.2_hk1` at h = 0.0025 with `--bis` #326's bisection of record
(`I326-dh610/runs/bisect`). X = 60 (slices t = 2 ... 57) in both. The center-offset pair (p*_h + w/2) is not a step of `run_lane.ps1`; none was
run. The lines of each pair log, and the per-side table (the npz is `runs\<pair>\stall_D6_B0.2_h<h>_d3e-09_side<s>.npz`):

```
pair_B0.2_hk2:
stall D=6 B=0.2 h=0.00125 delta=3e-09 side=-1: 547 s, slices 19107, cross {'e:2.0': 9895, 'e:3.0': 19106}
stall D=6 B=0.2 h=0.00125 delta=3e-09 side=1: 709 s, slices 23141, cross {'e:2.0': 9895, 'e:3.0': 19089}
1255.4 s
pair_B0.2_hk1:
stall D=6 B=0.2 h=0.0025 delta=3e-09 side=-1: 117 s, slices 9558, cross {'e:2.0': 4950, 'e:3.0': 9557}
stall D=6 B=0.2 h=0.0025 delta=3e-09 side=1: 151 s, slices 11542, cross {'e:2.0': 4950, 'e:3.0': 9549}
268.0 s
```

| Pair | side | stall (s) | slices | cross | npz (bytes) |
|---|---|---|---|---|---|
| `pair_B0.2_hk2` (B = 0.2, h = 0.00125, delta = 3e-09) | -1 | 547 | 19107 | `{'e:2.0': 9895, 'e:3.0': 19106}` | 60492263 |
| `pair_B0.2_hk2` (B = 0.2, h = 0.00125, delta = 3e-09) | 1 | 709 | 23141 | `{'e:2.0': 9895, 'e:3.0': 19089}` | 74093342 |
| `pair_B0.2_hk1` (B = 0.2, h = 0.0025, delta = 3e-09) | -1 | 117 | 9558 | `{'e:2.0': 4950, 'e:3.0': 9557}` | 31364993 |
| `pair_B0.2_hk1` (B = 0.2, h = 0.0025, delta = 3e-09) | 1 | 151 | 11542 | `{'e:2.0': 4950, 'e:3.0': 9549}` | 38326242 |

### Memory (report only; nothing was stopped)

954 samples from 03:34:19 to 06:15:40, every 10 s (it can miss growth between samples). Each step is one worker process: its peak is the max
`PeakWorkingSet64` over samples (the step tables above). The two bisections' workers peaked at 0.20 GiB (lane 0) and 0.21 GiB (lane 1)
over 40 and 32 runs; the three pair steps at 0.46, 0.46 and 0.29 GiB. The sum of the two lanes' working sets reached 0.66 GiB at most, and
free memory stayed at or above 21.17 GiB (lowest at 05:37:05).
