# I454-win: #231's collapse control at D = 4 and 6, the static run's t_dep per halving of h (#454)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/454. Code:
`notes/wormhole_evolution/ct_convergence.py` at main 9b847eb or later (`job --D= --X=`), worktree
`C:\Users\nathan\Source\negative-mass-i454`. Kit by the coordinator.

## What runs (one lane per D; h = H0/2^m, H0 = 0.01/√2)

| lane | D | X | steps |
|---|---|---|---|
| 0 | 4 | 20 | `job --kind=static --ms=0,1,2,3,4,5,6`, then `--kind=normal` and `--kind=ghost` at m = 0..4 |
| 1 | 6 | 12 | the same |

On the Mac a D = 6 static run at m = 1 took 0.5 s and D = 4 at m = 0 collapsed at t = 9.37; each halving costs about 4 times the last.
Cap: 4 h per step.

## Criteria (declared by the coordinator before the runs, 2026-11-29)

- RUNS: every step rc 0 and every static run with an interpolated event (tol 1e-2) inside the square.
- SLOPE (#454's acceptance): the static run's t_dep per halving of h, between the two finest h (m = 5, 6), within 1e-3 relative of
  ln 4 / W_exact at D = 4 (W = 1.18197) and D = 6 (W = 2.16486). The slopes of the coarser pairs are reported.
- The normal and ghost events are reported (their limits by #231's limit4), not gated.
The coordinator does the analysis; the runner reports the numbers only.

## Run history

### Launch (2026-11-29, runner negative-mass-win-i454-me)

- Launch 2026-11-29 11:00:28 through WMI (`Win32_Process Create`) with `conhost.exe --headless powershell.exe -NoProfile -ExecutionPolicy Bypass -File run_lane.ps1 -Lane L`.
- Lane 0 conhost pid 21784, powershell pid 24592, keepawake conhost pid 22080. Lane 1 conhost pid 15932, powershell pid 7252, keepawake conhost pid 13296. memsample conhost pid 20032.
- Worktree `negative-mass-i454` detached at main 9b847eb; venv python 3.14. One thread per process (`OMP_NUM_THREADS` = 1), below-normal priority.

### Result (2026-11-29, runner negative-mass-win-i454-me)

All six steps rc 0. Lane 0 ended `done` at 13:44:34, lane 1 at 11:46:57, so the fallback lane 2 was not run. The static D = 4 step ended 13:40:26, inside the kit's 4 h cap (15:00:28). Raw files are in `logs/` (step logs, `.err` files empty), `runs/D4` and `runs/D6` (`ct_<kind>_m<m>.npz`), `queue_lane<L>.log`, `queue.log`, `memlog.csv`.

Steps (peak GiB: largest peak working set of the step's python processes in `memlog.csv`, sampled every 10 s; free memory never below 20.12 GiB; script `steps_table.py`, output `steps_table.md`):

| lane | step | start | end | rc | wall | peak GiB |
|---|---|---|---|---|---|---|
| 0 | static_D4 | 11:00:28 | 13:40:26 | 0 | 159 min 58 s | 0.24 |
| 0 | normal_D4 | 13:40:26 | 13:42:57 | 0 | 2 min 31 s | 0.15 |
| 0 | ghost_D4 | 13:42:57 | 13:44:34 | 0 | 1 min 37 s | 0.15 |
| 1 | static_D6 | 11:00:28 | 11:44:24 | 0 | 43 min 56 s | 0.20 |
| 1 | normal_D6 | 11:44:24 | 11:45:52 | 0 | 1 min 28 s | 0.14 |
| 1 | ghost_D6 | 11:45:52 | 11:46:57 | 0 | 1 min 05 s | 0.14 |

Minimum free memory over all samples (GiB): 20.12

Interpolated event time at tol 1e-2 per run, copied from the step logs (wall is the run's own timing):

| kind | D | m | h | wall (s) | interpolated t at tol 1e-2 |
|---|---|---|---|---|---|
| static | 4 | 0 | 0.0070710678 | 3.2 | 9.372328 |
| static | 4 | 1 | 0.0035355339 | 4.8 | 10.545209 |
| static | 4 | 2 | 0.0017677670 | 20.8 | 11.718081 |
| static | 4 | 3 | 0.0008838835 | 83.0 | 12.890944 |
| static | 4 | 4 | 0.0004419417 | 442.5 | 14.063330 |
| static | 4 | 5 | 0.0002209709 | 1883.6 | 15.229302 |
| static | 4 | 6 | 0.0001104854 | 7158.8 | 16.538847 |
| normal | 4 | 0 | 0.0070710678 | 1.0 | 4.418040 |
| normal | 4 | 1 | 0.0035355339 | 1.5 | 4.419325 |
| normal | 4 | 2 | 0.0017677670 | 5.6 | 4.419647 |
| normal | 4 | 3 | 0.0008838835 | 24.4 | 4.419727 |
| normal | 4 | 4 | 0.0004419417 | 117.7 | 4.419748 |
| ghost | 4 | 0 | 0.0070710678 | 0.8 | 3.135708 |
| ghost | 4 | 1 | 0.0035355339 | 1.0 | 3.135835 |
| ghost | 4 | 2 | 0.0017677670 | 3.8 | 3.135876 |
| ghost | 4 | 3 | 0.0008838835 | 15.5 | 3.135885 |
| ghost | 4 | 4 | 0.0004419417 | 74.6 | 3.135887 |
| static | 6 | 0 | 0.0070710678 | 2.4 | 3.164855 |
| static | 6 | 1 | 0.0035355339 | 1.2 | 3.805524 |
| static | 6 | 2 | 0.0017677670 | 4.5 | 4.446009 |
| static | 6 | 3 | 0.0008838835 | 22.4 | 5.086412 |
| static | 6 | 4 | 0.0004419417 | 86.3 | 5.726788 |
| static | 6 | 5 | 0.0002209709 | 473.4 | 6.367124 |
| static | 6 | 6 | 0.0001104854 | 2044.2 | 7.004071 |
| normal | 6 | 0 | 0.0070710678 | 1.1 | 3.148359 |
| normal | 6 | 1 | 0.0035355339 | 1.1 | 3.529324 |
| normal | 6 | 2 | 0.0017677670 | 3.7 | 3.668869 |
| normal | 6 | 3 | 0.0008838835 | 14.7 | 3.714168 |
| normal | 6 | 4 | 0.0004419417 | 66.3 | 3.726809 |
| ghost | 6 | 0 | 0.0070710678 | 1.0 | 2.776593 |
| ghost | 6 | 1 | 0.0035355339 | 0.8 | 2.843621 |
| ghost | 6 | 2 | 0.0017677670 | 3.0 | 2.859593 |
| ghost | 6 | 3 | 0.0008838835 | 11.6 | 2.863536 |
| ghost | 6 | 4 | 0.0004419417 | 47.8 | 2.864519 |

The runner's arithmetic on the static rows (not the analysis; `slope_diffs.py`, output `slope_diffs.txt`): the difference of t between successive m against ln 4 / W_exact.

| D | m -> m+1 | difference | relative to ln 4 / W |
|---|---|---|---|
| 4 | 0 -> 1 | 1.172881 | +1.139e-05 |
| 4 | 1 -> 2 | 1.172872 | +3.720e-06 |
| 4 | 2 -> 3 | 1.172863 | -3.954e-06 |
| 4 | 3 -> 4 | 1.172386 | -4.106e-04 |
| 4 | 4 -> 5 | 1.165972 | -5.879e-03 |
| 4 | 5 -> 6 | 1.309545 | +1.165e-01 |
| 6 | 0 -> 1 | 0.640669 | +4.792e-04 |
| 6 | 1 -> 2 | 0.640485 | +1.919e-04 |
| 6 | 2 -> 3 | 0.640403 | +6.382e-05 |
| 6 | 3 -> 4 | 0.640376 | +2.166e-05 |
| 6 | 4 -> 5 | 0.640336 | -4.081e-05 |
| 6 | 5 -> 6 | 0.636947 | -5.333e-03 |

Keep-awake ended 11:47:04 (lane 1) and 13:44:36 (lane 0); memsample stopped itself when both done files existed. No process of this run remains.
