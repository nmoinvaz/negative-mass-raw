# I453-win: the A dependence of the D = 5 normal pulse's truncation seed (#453)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285`. Code: `notes/wormhole_evolution/ct_convergence.py` (#231) on main
fabfb55 (adds `--A=` to `job`; nothing else changes), worktree `C:\Users\nathan\Source\negative-mass-i453`. Issue:
https://github.com/nmoinvaz/negative-mass/issues/453.

## Method (coordinator, 2026-11-29, before the runs)

- `ct_convergence.py job --kind=normal --ms=0,1,2,3,4 --A=<A> --out=runs\A<A>`: #231's streamed runs of the normal pulse at h = H0/2^m,
  X = 12, at A = 0.025, 0.1, 0.2 (#231 has A = 0.05 and the static run in `I231-dh610`). Lanes (`run_lane.ps1 -Lane L -Set A`): 0 = A 0.025,
  1 = A 0.1, 2 = A 0.2. A smoke test on the Mac (m = 0 at A = 0.2 and 0.025) took under a second each; m = 4 is 256 times the cells
  of m = 0, so a few minutes per lane. #231's m = 6 took 0.24 GB.

## Criteria (declared now; the analysis is the coordinator's)

- RUNS: every job rc 0 with an event at tol 1e-2 at each m.
- #453's acceptance: t_∞(A), the interpolated event time's limit from #231's `limit4` over m = 1 … 4, is linear in ln A over
  A = 0.025, 0.05, 0.1, 0.2 (residual of a least-squares line below 1e-3); and #231's SEED shift (the static run's seed added to the
  pulse's) predicts the coarse-h shift within 30 % at each A.

## Run history

Code: `ct_convergence.py` (#231) on main fabfb55 (worktree `C:\Users\nathan\Source\negative-mass-i453`, detached), unchanged; the venv of the earlier
runs (Python 3.14.10, numpy 2.5.4, numba 0.68.1). `run_lane.ps1` and `keepawake.ps1` are the coordinator's; `memsample.ps1` is mine (#393's
with the filter `ct_convergence.py`: every 10 s the free memory and each such process's pid, parent pid, working set and peak into `memlog.csv`;
it only reports).

- **Launch** 2026-11-29 03:29:16 through WMI with `conhost.exe --headless` (`run_lane.ps1 -Lane 0, 1, 2 -Set A`, conhost pids 23896, 20024,
  2584, their powershells 26176, 3292, 4288; one keep-awake per lane, started 03:29:23; `memsample.ps1`), alone on the laptop at
  below-normal priority; 21.7 GiB free.
- **Ends**: lane 2 (A 0.2) finished 03:30:31, lane 1 (A 0.1) at 03:30:37, lane 0 (A 0.025) at 03:30:53 (the `queue_lane<L>_A.log` `rc=0` lines and
  the `lane<L>_A_done` files, each `done`); the keep-awakes ended 03:30:53, 03:30:53 and 03:31:23. 1 min 37 s from launch to the last lane
  (the README expected a few minutes per lane). All three `queue_lane<L>_A.log` are complete (a start and an `rc=0` line each), `queue.log`
  holds all six keep-awake lines, and the job `.err` files are empty. 22.2 GiB free afterwards.

Jobs (`ct_convergence.py job --kind=normal --ms=0,1,2,3,4 --A=<A>`, rc 0 each): A 0.025 on lane 0, 97 s; A 0.1 on lane 1, 81 s; A 0.2 on lane 2,
75 s (the queue logs' start to rc time). Per A and m, from the logs `logs\normal_A<A>.log` (run is the step's seconds, data its data
seconds; tol 1e-2 event):

| A | m | h | job rc | run (s) | data (s) | N | rows | first trapped cell (j, i) | t | interpolated t |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.025 | 0 | 0.0070710678 | 0 | 2.8 | 0.6 | 1697 | 439 | (433, 433) | 4.33500 | 4.325711 |
| 0.025 | 1 | 0.0035355339 | 0 | 1.4 | 0.1 | 3394 | 913 | (903, 903) | 4.51750 | 4.517442 |
| 0.025 | 2 | 0.0017677670 | 0 | 5.0 | 0.1 | 6788 | 1845 | (1827, 1827) | 4.56875 | 4.567370 |
| 0.025 | 3 | 0.0008838835 | 0 | 19.1 | 0.2 | 13576 | 3699 | (3664, 3664) | 4.58062 | 4.580251 |
| 0.025 | 4 | 0.0004419417 | 0 | 67.7 | 0.5 | 27153 | 7403 | (7334, 7334) | 4.58406 | 4.583503 |
| 0.1 | 0 | 0.0070710678 | 0 | 2.7 | 0.5 | 1697 | 355 | (349, 349) | 3.49500 | 3.485573 |
| 0.1 | 1 | 0.0035355339 | 0 | 1.1 | 0.1 | 3394 | 711 | (701, 701) | 3.50750 | 3.504334 |
| 0.1 | 2 | 0.0017677670 | 0 | 4.1 | 0.1 | 6788 | 1422 | (1404, 1404) | 3.51125 | 3.509019 |
| 0.1 | 3 | 0.0008838835 | 0 | 14.4 | 0.2 | 13576 | 2843 | (2808, 2808) | 3.51062 | 3.510187 |
| 0.1 | 4 | 0.0004419417 | 0 | 57.2 | 0.5 | 27153 | 5686 | (5617, 5617) | 3.51094 | 3.510480 |
| 0.2 | 0 | 0.0070710678 | 0 | 2.7 | 0.6 | 1697 | 334 | (328, 328) | 3.28500 | 3.275381 |
| 0.2 | 1 | 0.0035355339 | 0 | 1.1 | 0.1 | 3394 | 667 | (657, 657) | 3.28750 | 3.284748 |
| 0.2 | 2 | 0.0017677670 | 0 | 3.7 | 0.1 | 6788 | 1333 | (1315, 1315) | 3.28875 | 3.287068 |
| 0.2 | 3 | 0.0008838835 | 0 | 13.9 | 0.2 | 13576 | 2665 | (2630, 2630) | 3.28812 | 3.287645 |
| 0.2 | 4 | 0.0004419417 | 0 | 52.1 | 0.4 | 27153 | 5329 | (5260, 5260) | 3.28781 | 3.287790 |


The event lines (`logs\normal_A<A>.log`, one per m; tol 1e-2):

```
A = 0.025: normal m = 0 h = 0.0070710678: 2.8 s (0.6 s data), N = 1697, rows 439; tol 1e-2: first trapped cell (j, i) = (433, 433) t = 4.33500, interpolated t = 4.325711
A = 0.025: normal m = 1 h = 0.0035355339: 1.4 s (0.1 s data), N = 3394, rows 913; tol 1e-2: first trapped cell (j, i) = (903, 903) t = 4.51750, interpolated t = 4.517442
A = 0.025: normal m = 2 h = 0.0017677670: 5.0 s (0.1 s data), N = 6788, rows 1845; tol 1e-2: first trapped cell (j, i) = (1827, 1827) t = 4.56875, interpolated t = 4.567370
A = 0.025: normal m = 3 h = 0.0008838835: 19.1 s (0.2 s data), N = 13576, rows 3699; tol 1e-2: first trapped cell (j, i) = (3664, 3664) t = 4.58062, interpolated t = 4.580251
A = 0.025: normal m = 4 h = 0.0004419417: 67.7 s (0.5 s data), N = 27153, rows 7403; tol 1e-2: first trapped cell (j, i) = (7334, 7334) t = 4.58406, interpolated t = 4.583503
A = 0.1: normal m = 0 h = 0.0070710678: 2.7 s (0.5 s data), N = 1697, rows 355; tol 1e-2: first trapped cell (j, i) = (349, 349) t = 3.49500, interpolated t = 3.485573
A = 0.1: normal m = 1 h = 0.0035355339: 1.1 s (0.1 s data), N = 3394, rows 711; tol 1e-2: first trapped cell (j, i) = (701, 701) t = 3.50750, interpolated t = 3.504334
A = 0.1: normal m = 2 h = 0.0017677670: 4.1 s (0.1 s data), N = 6788, rows 1422; tol 1e-2: first trapped cell (j, i) = (1404, 1404) t = 3.51125, interpolated t = 3.509019
A = 0.1: normal m = 3 h = 0.0008838835: 14.4 s (0.2 s data), N = 13576, rows 2843; tol 1e-2: first trapped cell (j, i) = (2808, 2808) t = 3.51062, interpolated t = 3.510187
A = 0.1: normal m = 4 h = 0.0004419417: 57.2 s (0.5 s data), N = 27153, rows 5686; tol 1e-2: first trapped cell (j, i) = (5617, 5617) t = 3.51094, interpolated t = 3.510480
A = 0.2: normal m = 0 h = 0.0070710678: 2.7 s (0.6 s data), N = 1697, rows 334; tol 1e-2: first trapped cell (j, i) = (328, 328) t = 3.28500, interpolated t = 3.275381
A = 0.2: normal m = 1 h = 0.0035355339: 1.1 s (0.1 s data), N = 3394, rows 667; tol 1e-2: first trapped cell (j, i) = (657, 657) t = 3.28750, interpolated t = 3.284748
A = 0.2: normal m = 2 h = 0.0017677670: 3.7 s (0.1 s data), N = 6788, rows 1333; tol 1e-2: first trapped cell (j, i) = (1315, 1315) t = 3.28875, interpolated t = 3.287068
A = 0.2: normal m = 3 h = 0.0008838835: 13.9 s (0.2 s data), N = 13576, rows 2665; tol 1e-2: first trapped cell (j, i) = (2630, 2630) t = 3.28812, interpolated t = 3.287645
A = 0.2: normal m = 4 h = 0.0004419417: 52.1 s (0.4 s data), N = 27153, rows 5329; tol 1e-2: first trapped cell (j, i) = (5260, 5260) t = 3.28781, interpolated t = 3.287790
```

The npz files (`runs\A<A>\ct_normal_m<m>.npz`, 15 in all) are 7.6 kB to 84 kB each; `runs/` is 464 kB.

- **Memory** (report only; nothing was stopped): the sum of the run's working sets reached 0.49 GiB, each worker's peak was 0.16 GiB
  (the max `PeakWorkingSet64` over samples every 10 s; the jobs last 75 to 97 s, so 9 samples in all, 03:29:23 to 03:30:44; it may miss growth
  between samples), and free memory stayed at or above 21.56 GiB.
