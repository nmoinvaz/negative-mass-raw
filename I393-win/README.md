# I393-win: the D = 5 small-B throat speed at a third h, h = 0.000884 (#393)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing). Code: `notes/wormhole_evolution/throat_drift_h3.py`
on `wip/i393-h3` 713cdf7 (coordinator; #255's `throat_drift.py` unchanged), worktree `C:\Users\nathan\Source\negative-mass-i393`. Issue:
https://github.com/nmoinvaz/negative-mass/issues/393.

## Method (coordinator, 2026-11-29, before the runs)

- `throat_drift_h3.py bisect_stall --D=5 --B=<B> --hk=3 --delta=1e-12`: #255's bisection and pair at h = 0.000884 (h(hk=2)/2,
  appended to threshold.CRIT['H']). The bracket is p*(hk=2) ∓ 4 |p*(hk=1) − p*(hk=2)| from `I273-win` and `I392-win`, as #300 did:
  - B = 0: (−3.97e-4, 4.69e-4);
  - B = 0.01: (−3.03e-4, 5.62e-4);
  - B = 0.014: (−2.14e-4, 6.51e-4).
  If an end lacks its fate, #255's bisection stops with "bracket does not straddle"; the lane then stops (rc ≠ 0), which is the
  stop condition.
- Lanes: `run_lane.ps1 -Lane L -Set A`, L = 0 (B = 0), 1 (B = 0.01), 2 (B = 0.014), one process each. Expect about 2 to 3 h per job
  (#273 and #392 scaled by 4 per halving).
- Smoke test on the Mac (B = 0.01, hk = 3, stopped after 5 bisection points by a 400 s timeout): the ends have their fates (collapse at
  the lower, expansion at the upper), about 60 s per point. No full pilot at this h. At the coarser h, B = 0.01's p*ₕ sits 9.3e-5 above B = 0's at both hk = 1 and 2, and B = 0's p*ₕ falls by
  4.0 per halving, so the brackets hold p*ₕ(hk = 3) by a wide margin.

## Criteria (declared now; the analysis is the coordinator's)

- RUNS: every bisection hi − lo ≤ 1e-12 with no stop; both pairs stored.
- #393's acceptance, read with `throat_drift_b0_sub.py`'s subtraction at the three h:
  - the observed order of the subtracted speed over t = 8 to 14 at B = 0.01 and 0.014;
  - the Richardson exponent between B = 0.01 and 0.014, with error below 0.1. The error is the difference between the Richardson
    values from the hk = 1, 2 and the hk = 2, 3 pairs of h.

## Run history

Code: `throat_drift_h3.py` of `wip/i393-h3` 713cdf7 (detached worktree `C:\Users\nathan\Source\negative-mass-i393`), unchanged, with #255's
`throat_drift.py` as it is there; Python 3.14.10, numba 0.68.1, numpy 2.5.4. `run_lane.ps1` and `keepawake.ps1` are the coordinator's;
`memsample.ps1` is mine (every 10 s the free memory and each `throat_drift_h3.py` process's pid, parent pid, working set and peak into
`memlog.csv`; it only reports).

- **Launch** 2026-11-28 23:18:28 through WMI with `conhost.exe --headless` (`run_lane.ps1 -Lane 0, 1, 2 -Set A`, conhost pids 16172, 5524,
  22628, their powershells 8428, 22132, 19788; one keep-awake per lane, started 23:18:35; `memsample.ps1`), at below-normal priority;
  22.5 GiB free. Another job shared the laptop in the second half (see Memory).
- **Ends**: lane 0 finished 01:55:42, lane 1 at 01:55:41, lane 2 at 01:55:01 (the `queue_lane<L>_A.log` `rc=0` lines and the
  `lane<L>_A_done` files, each `done`). 2 h 37 min 14 s from launch to the last lane (the README's estimate was about 2 to 3 h per job). All
  three `queue_lane<L>_A.log` are complete (a start and an `rc=0` line each); the job `.err` files are empty. 22.3 GiB free afterwards.
- **`queue.log` is incomplete**: it holds the three keep-awake starts (23:18:35) and two ends (01:55:09, queue pid 19788, and 01:56:10, queue
  pid 8428). The end line of lane 1's keep-awake (queue pid 22132) was not written, as in #273 (concurrent appenders to one file).
- **Progress pushes** at 00:18 and 01:18 (raw `515c7566`, which holds my commit `5a4e9de2`, and `a854736a`); the 01:18 push was made with the three
  lanes at bisection run 32. No hourly push after that (see Memory).

  | job | lane | rc | wall | bisection runs | hi − lo | stopped | pair: side −1 / side +1 (fate40, T40) | stall npz (MB) | peak working set |
  |---|---|---|---|---|---|---|---|---|---|
  | B = 0, hk 3 (h = 0.000884) | 0 | 0 | 9432.3 s (157.2 min) | 34 | 8.06e-13 | None | −1, 16.1931 / +1, 19.9256 | 30.8, 36.4 | 0.32 GiB |
  | B = 0.01, hk 3 | 1 | 0 | 9431.5 s (157.2 min) | 34 | 8.05e-13 | None | −1, 17.4831 / +1, 20.1806 | 47.1, 53.0 | 0.32 GiB |
  | B = 0.014, hk 3 | 2 | 0 | 9391.8 s (156.5 min) | 34 | 8.05e-13 | None | −1, 16.0750 / +1, 20.7119 | 44.8, 53.7 | 0.32 GiB |

  Wall is each log's last line (the job's total seconds); the bisections took 8021, 7986 and 7959 s (brackets from I273-win and I392-win,
  34 runs each, no bracket move), the pair sides 627 and 784 s, 655 and 790 s, 631 and 802 s. The peak is the largest `PeakWorkingSet64` of
  the job's python process over the samples every 10 s (it may miss growth in the last 10 s). The largest `stall/*.npz` is 53.7 MB (under the
  90 MB bar, so nothing was reported before a push); `runs/` is 254 MB.
- **Memory** (report only; nothing was stopped): the sum of the run's working sets reached 0.95 GiB. Free memory was 22.02 GiB at most and
  21.8 to 22.0 GiB until 01:10; then a `rustc` process outside this run (not mine, not touched) grew to about 16 GiB. Free memory fell to
  12.9 GiB by 01:18:16, was below 12 GiB in 45 samples between 01:18:57 and 01:30:30, below 5 GiB in 10 samples from 01:21:50, and 3.83 GiB at the lowest (01:22:52); from
  01:30:41 it was 21.06 GiB or more (926 samples, 23:18:35 to 01:55:38). Claude Code reaped my two background wait shells (the lane-done loop
  and the hourly timer) at about 01:22 under that pressure; the lanes are detached and kept running. After the coordinator's word the
  lane-done loop was started again (no hourly timer). Reported on #393 (comment 7253715682) and to the coordinator at 01:22.
