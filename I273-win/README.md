# I273-win: D = 5 stall pairs of family G at B = 0.01, 0.014, 0.03 (and B = 0.04 at a third h) for the |B|³ throat speed (#273)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing). Code: `notes/wormhole_evolution/throat_drift.py`
(#255), unchanged, on main 8d848fa, worktree `C:\Users\nathan\Source\negative-mass-i273`. Issue:
https://github.com/nmoinvaz/negative-mass/issues/273. This folder holds the runs only; the fit is a separate step (below).

## Method (coordinator, 2026-11-29, before the runs)

- `throat_drift.py bisect_stall --D=5 --B=<B> --hk=<k> --delta=1e-12`, per job. #255's bisection of #40's events goes to hi − lo ≤
  1e-12 (its CRIT), then the pair p*ₕ ∓ 1e-12 is kept whole (`stall/*.npz`).
- Jobs: B = 0.01, 0.014, 0.03 at hk = 1 (h = 0.00354, #255's middle h), and B = 0.04 at hk = 0 (h = 0.00707), the third h for
  #255's B = 0.04 point. `run_lane.ps1 -Lane 0, 1, 2` runs three lanes, one process each.
- Mac pilot, B = 0.01 at hk = 0: the bisection 36 runs, 242 s, hi − lo 5.96e-13, no stop; the pair 12 s and 20 s, the − side
  collapsing and the + side expanding. At hk = 1 expect about 4 times that per run, so 20 to 30 min per job.

## Criteria (declared now)

- RUNS: every bisection hi − lo ≤ 1e-12 with no stop or error; both sides of every pair stored.
- The issue's prediction band, declared before any of these runs is read. #255 measured ṙ∞ ∝ B^3.16 above B = 0.04. Read with
  #255's ṙ∞ fit (`throat_drift.py`), its window's upper end moved to t = 16, the exponent between B = 0.01 and 0.04:
  - "|B|³" if it lies in [2.7, 3.5];
  - "second order" if it lies in [1.7, 2.3];
  - otherwise "neither", reported.
  The fit code is written and planted before these runs are read; that is a separate task.
- B = 0.04 at h = 0.00707 against #255's h = 0.00354 and 0.00177: the observed order of ṙ∞ from the three h, reported.

## Amendment A1 (coordinator, before lanes 0 and 1 rerun)

`run_lane.ps1` had a bug, the coordinator's: in PowerShell `@(@("0.01", "1"))` flattens to the pair itself, so the one-job lanes 0
and 1 ran `--B=0 --hk=.` and failed at once (rc 1, nothing written to `runs/`; logs `D5_B0_hk..log` kept as the failed record). The
runner found it and proposed the fix, now applied: `,@(...)`. Lane 2 was unaffected and was not stopped. Lanes 0 and 1 relaunch with the
fixed script after their `lane<L>_done` files are moved aside. Nothing in the method or criteria changes.

## Run history

Code: `throat_drift.py` (#255) unchanged, on main 8d848fa (detached worktree `C:\Users\nathan\Source\negative-mass-i273`); Python 3.14.10,
numba 0.68.1, numpy 2.5.4. `run_lane.ps1` and `keepawake.ps1` are the coordinator's; `memsample.ps1` is mine (every 10 s the free memory and
each `throat_drift.py` process's pid, parent pid, working set and peak into `memlog.csv`; it only reports).

- **First launch** 2026-11-28 21:26:59 through WMI with `conhost.exe --headless` (`run_lane.ps1 -Lane 0, 1, 2`, conhost pids 25852, 25064,
  25276; one keep-awake per lane; `memsample.ps1`), 23.1 GiB free. Lanes 0 and 1 failed at once (rc 1, 1 s) on the bug of amendment A1:
  `--B=0 --hk=.`, `ValueError` in `throat_drift.py` line 1011 (logs `D5_B0_hk..log` and `D5_B0_hk..2.log` with their `.err` are kept as the
  record; `lane0_done` and `lane1_done` held `failed`). Lane 2 was not affected and was not stopped.
- **Relaunch** 2026-11-28 21:28:25, after the fix 267c419c was in my clone: `lane0_done` and `lane1_done` moved with `Move-Item` to
  `logs\failed_lane0_done` and `logs\failed_lane1_done`, then lanes 0 and 1 started through WMI as before (conhost pids 25136 and 10400, their
  powershells 12588 and 23764), each with its keep-awake. Lane 2 kept running.
- **Ends**: lane 0 finished 21:37:04, lane 1 at 21:37:19, lane 2 at 21:38:07 (the `lane<L>_done` files, each `done`, which the script writes
  only if every step's rc was 0). 11 min 8 s from the first launch to the last lane. All `.err` files of the four jobs are empty. 23.1 GiB
  free afterwards.
- **`queue.log` is incomplete**: it holds 11 lines and nothing after 21:28:25. The later lines (the relaunched lane 1's start, every
  `rc=` line, the relaunched keep-awakes' start and end) were not written. From 21:28:30 my reads of `queue.log` failed with "being used by
  another process" until some time before 21:38:19, and `Add-Content` in `run_lane.ps1` and `keepawake.ps1` does not stop on such an error.
  So the rc of each job is read from `lane<L>_done` (`done`), from each log's last line (the job's total seconds) and from the complete
  output; the holder of the lock was not identified.

  | job | lane | rc | wall | bisection runs | hi − lo | stopped | pair: side −1 / side +1 (fate40, T40) | stall npz (MB) | peak working set |
  |---|---|---|---|---|---|---|---|---|---|
  | B = 0.01, hk 1 (h = 0.00354) | 0 | 0 | 518.5 s (8.6 min) | 33 | 5.44e-13 | None | −1, 16.2700 / +1, 20.3275 | 11.6, 13.7 | 0.17 GiB |
  | B = 0.014, hk 1 | 1 | 0 | 532.7 s (8.9 min) | 34 | 5.33e-13 | None | −1, 16.1575 / +1, 20.5925 | 11.6, 13.8 | 0.17 GiB |
  | B = 0.03, hk 1 | 2 | 0 | 536.3 s (8.9 min) | 36 | 6.12e-13 | None | −1, 16.6600 / +1, 20.2875 | 11.9, 13.8 | 0.19 GiB |
  | B = 0.04, hk 0 (h = 0.00707) | 2 | 0 | 129.5 s (2.2 min) | 37 | 5.65e-13 | None | −1, 16.6200 / +1, 20.4950 | 6.0, 7.0 | 0.15 GiB |

  Wall is each log's last line (the job's total seconds); the bisections took 437, 451, 454 and 112 s, and the pair sides 34 and 46 s (the
  hk 1 jobs) or 7 and 10 s (hk 0). The peak is the largest `PeakWorkingSet64` of the job's python process over the samples every 10 s (it may
  miss growth in the last 10 s); the sum of the run's working sets reached 0.5 GiB and free memory stayed at or above 22.49 GiB
  (66 samples, 21:27:03 to 21:38:04). The README's expectation of 20 to 30 min per job at hk = 1 was about 9 min here. The largest
  `stall/*.npz` is 13.8 MB (90 MB bar not reached); `runs/` is 86 MB in all.

## Amendment A2 (coordinator, after the A1 runs and before any is read)

The same three B at hk = 2 (h = 0.00177), so the fit has two h for each new B, as #255 had for B = 0.04: `run_lane.ps1 -Lane L -Set A2`
(L = 0, 1, 2: B = 0.01, 0.014, 0.03). The A1 jobs took 9 min each, so expect about 35 min per job. Each lane now appends to its own
`queue_lane<L>_<set>.log` and writes `lane<L>_<set>_done`. Under A1, `queue.log` was locked against writes from 21:28:30 with six
concurrent appenders, and its rc lines were lost (the Run history says so). The criteria are unchanged; RUNS covers these jobs too.
The prediction band is read at hk = 1 and hk = 2 separately, both reported.

## A2 run history

Code: `throat_drift.py` (#255) unchanged, on main 8d848fa (the same detached worktree); `run_lane.ps1 -Lane L -Set A2` of raw c3ec2425
(each lane has its own `queue_lane<L>_A2.log`); Python 3.14.10, numba 0.68.1, numpy 2.5.4. `memsample.ps1` now takes `-Set` (my edit: for A2
it writes `memlog_A2.csv` and stops when `lane<L>_A2_done` all exist; for A1 it behaves as before, the A1 record's sampler being the older version).

- **Launch** 2026-11-28 21:48:14 through WMI with `conhost.exe --headless` (`run_lane.ps1 -Lane 0, 1, 2 -Set A2`, conhost pids 23928, 11976,
  18848, their powershells 22296, 7184, 21492; one keep-awake per lane, started 21:48:20 and 21:48:21; `memsample.ps1 -Set A2`), alone on
  the laptop at below-normal priority; 23.0 GiB free.
- **Ends**: lane 0 finished 22:22:08, lane 1 at 22:23:16, lane 2 at 22:23:45 (the `lane<L>_A2_done` files, each `done`); the keep-awakes ended
  22:22:22, 22:23:22 and 22:23:51. 35 min 31 s from launch to the last lane. All `queue_lane<L>_A2.log` lines are present (a start and an `rc=0`
  line, two per lane); the `.err` files of the three jobs are empty. 22.7 GiB free afterwards.

  | job | lane | rc | wall | bisection runs | hi − lo | stopped | pair: side −1 / side +1 (fate40, T40) | stall npz (MB) | peak working set |
  |---|---|---|---|---|---|---|---|---|---|
  | B = 0.01, hk 2 (h = 0.00177) | 0 | 0 | 2033.0 s (33.9 min) | 33 | 5.39e-13 | None | −1, 16.3262 / +1, 21.0637 | 22.9, 27.4 | 0.22 GiB |
  | B = 0.014, hk 2 | 1 | 0 | 2101.4 s (35.0 min) | 34 | 5.28e-13 | None | −1, 16.1162 / +1, 20.7537 | 22.8, 27.3 | 0.22 GiB |
  | B = 0.03, hk 2 | 2 | 0 | 2129.8 s (35.5 min) | 36 | 6.06e-13 | None | −1, 17.0137 / +1, 20.0187 | 23.7, 27.1 | 0.21 GiB |

  Wall is each log's last line (the job's total seconds); the bisections took 1720, 1789 and 1820 s, the pair sides 134 and 176 s, 132 and
  178 s, 142 and 166 s. The peak is the largest `PeakWorkingSet64` of the job's python process over the samples every 10 s (it may miss growth in
  the last 10 s); the sum of the run's working sets reached 0.65 GiB and free memory stayed at or above 21.98 GiB (209 samples, 21:48:21 to
  22:23:38). The largest `stall/*.npz` is 27.4 MB (under 90 MB); `runs/` is 230 MB with the A1 jobs.
