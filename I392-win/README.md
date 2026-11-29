# I392-win: the D = 5 static throat's drift at B = 0, the baseline for #273's small-B speeds (#392)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing). Code: `notes/wormhole_evolution/throat_drift_b0.py`
on `wip/i392-b0` 79f322e (coordinator; #255's `throat_drift.py` unchanged), worktree `C:\Users\nathan\Source\negative-mass-i392`. Issue:
https://github.com/nmoinvaz/negative-mass/issues/392.

## Method (coordinator, 2026-11-29, before the runs)

- `throat_drift_b0.py bisect_stall --D=5 --hk=<k> --delta=1e-12`: #255's bisection and pair at B = 0, with the bracket (0, 2e-3). At
  B = 0 the grid's threshold is truncation-sized, not 0.
- Jobs: hk = 1 (h = 0.00354, lane 0) and hk = 2 (h = 0.00177, lane 1), launched as `run_lane.ps1 -Lane L -Set A`.
- Mac pilot at hk = 0: p*ₕ(0) = 5.770e-4 (B = 0.01: 6.699e-4 at the same h), 35 runs, 144 s, hi − lo 9.3e-13; the pair 13 s and 18 s.

## Criteria (declared now; the analysis follows these runs and is the coordinator's)

- RUNS: both bisections hi − lo ≤ 1e-12 with no stop; both pairs stored.
- The issue's acceptance, read from #273's runs minus these, the pair's mean r(t) at the same h:
  - SUB: the subtracted mean speed over t = 8 to 14 at h = 0.00354 and 0.00177 within 2 % at each B (0.01, 0.014, 0.03);
  - EXP: the exponent of the subtracted speed between B = 0.01 and 0.014, with its error (half the difference between the h) below
    0.1, against 2 (linear) and 3;
  - PL: a planted linear drift 1e-5 t added to the B = 0 series is recovered, to 1e-9, by the subtraction from a copy of itself.

## Run history

Code: `throat_drift_b0.py` of `wip/i392-b0` 79f322e (detached worktree `C:\Users\nathan\Source\negative-mass-i392`), unchanged, with #255's
`throat_drift.py` as it is there; Python 3.14.10, numba 0.68.1, numpy 2.5.4. `run_lane.ps1` and `keepawake.ps1` are the coordinator's;
`memsample.ps1` is mine (every 10 s the free memory and each `throat_drift_b0.py` process's pid, parent pid, working set and peak into
`memlog.csv`; it only reports).

- **Launch** 2026-11-28 22:36:05 through WMI with `conhost.exe --headless` (`run_lane.ps1 -Lane 0 -Set A` and `-Lane 1 -Set A`, conhost
  pids 5076 and 18208, their powershells 13036 and 18956; one keep-awake per lane, started 22:36:12; `memsample.ps1`), alone on the laptop at
  below-normal priority; 22.7 GiB free.
- **Ends**: lane 0 finished 22:44:53, lane 1 at 23:05:51 (the `lane<L>_A_done` files, each `done`); the keep-awakes ended 22:45:12 and 23:06:13.
  29 min 46 s from launch to the last lane (the coordinator's estimate was about 35 min for hk 2). Both `queue_lane<L>_A.log` are
  complete (a start and an `rc=0` line each); the job `.err` files are empty. 22.6 GiB free afterwards.

  | job | lane | rc | wall | bisection runs | hi − lo | stopped | pair: side −1 / side +1 (fate40, T40) | stall npz (MB) | peak working set |
  |---|---|---|---|---|---|---|---|---|---|
  | B = 0, hk 1 (h = 0.00354) | 0 | 0 | 526.5 s (8.8 min) | 35 | 9.31e-13 | None | −1, 16.0825 / +1, 21.1825 | 8.0, 9.7 | 0.19 GiB |
  | B = 0, hk 2 (h = 0.00177) | 1 | 0 | 1784.6 s (29.7 min) | 35 | 9.31e-13 | None | −1, 16.0962 / +1, 20.4712 | 15.7, 18.7 | 0.23 GiB |

  Wall is each log's last line (the job's total seconds); the bisections took 444 and 1547 s (bracket (0, 2e-3), 35 runs each), the pair sides
  35 and 47 s (hk 1) and 104 and 131 s (hk 2). The peak is the largest `PeakWorkingSet64` of the job's python process over the samples every
  10 s (it may miss growth in the last 10 s); the sum of the run's working sets reached 0.36 GiB and free memory stayed at or above
  22.08 GiB (176 samples, 22:36:12 to 23:05:48). The largest `stall/*.npz` is 18.7 MB; `runs/` is 50 MB.
