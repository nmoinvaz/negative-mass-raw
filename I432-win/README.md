# I432-win: the D = 5 small-B pairs at δ = 1e-10, to test #393's roundoff-offset reading (#432)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285`. Code: `notes/wormhole_evolution/throat_drift_h3.py` on `wip/i393-h3`
713cdf7 (the worktree `C:\Users\nathan\Source\negative-mass-i393` of #393, unchanged; #255's `throat_drift.py`). Issue:
https://github.com/nmoinvaz/negative-mass/issues/432.

## Method (coordinator, 2026-11-29, before the runs)

- `throat_drift_h3.py bisect_stall --D=5 --B=<B> --hk=2 --delta=1e-10`: #255's bisection at h = 0.00177 (hk = 2) with #273's and #392's
  brackets (B = 0: (0, 2e-3); B > 0: #255's rule), then the pair p*ₕ ∓ 1e-10. The bisection is the same code on the same machine as
  #273 and #392 (both ran on this laptop), so its p*ₕ should equal theirs bit for bit; only the pair's δ changes.
- Lanes (`run_lane.ps1 -Lane L -Set A`): 0 = B 0, 1 = B 0.01, 2 = B 0.014; one process each, below-normal priority. About 40 to 60 min
  per job (#393's hk = 3 took 2.6 h; hk = 2 is a quarter of the work). A failed step stops its lane (rc ≠ 0).

## Criteria (declared now; the analysis is the coordinator's)

- RUNS: hi − lo ≤ 1e-12, no stop, both pairs stored; p*ₕ equal to #273's (B = 0.01, 0.014) and #392's (B = 0) stored hk = 2 value.
- #432's acceptance, read with `throat_drift_h3_analyze.py`'s fit r = a + bτ + cτ² + α·odd on t = 8 to 14: |α| < 0.01 at B = 0.01
  (and reported at B = 0 and 0.014), against #393's α = −0.70 (B = 0.01, hk = 2, δ = 1e-12). The mode-removed subtracted speed at
  B = 0.01 within 1e-8 of #393's (4.29226e-5).

## Run history

Code: `throat_drift_h3.py` of `wip/i393-h3` 713cdf7 (the #393 worktree `C:\Users\nathan\Source\negative-mass-i393`, detached, unchanged), with
#255's `throat_drift.py` as it is there; Python 3.14.10, numba 0.68.1, numpy 2.5.4. `run_lane.ps1` and `keepawake.ps1` are the coordinator's;
`memsample.ps1` is mine (#393's: every 10 s the free memory and each `throat_drift_h3.py` process's pid, parent pid, working set and peak into
`memlog.csv`; it only reports).

- **Launch** 2026-11-29 02:45:19 through WMI with `conhost.exe --headless` (`run_lane.ps1 -Lane 0, 1, 2 -Set A`, conhost pids 11572, 22716,
  21252, their powershells 24720, 24228, 22832; one keep-awake per lane, started 02:45:26; `memsample.ps1`), alone on the laptop at
  below-normal priority; 21.8 GiB free.
- **Ends**: lane 1 finished 03:17:31, lane 2 at 03:18:28, lane 0 at 03:18:46 (the `queue_lane<L>_A.log` `rc=0` lines and the
  `lane<L>_A_done` files, each `done`); the keep-awakes ended 03:17:57, 03:18:57 and 03:18:57. 33 min 27 s from launch to the last lane (the
  README's estimate was 40 to 60 min per job). All three `queue_lane<L>_A.log` are complete (a start and an `rc=0` line each), `queue.log`
  holds all six keep-awake lines, and the job `.err` files are empty. 21.9 GiB free afterwards.

  | job | lane | rc | wall | bisection runs | hi − lo | stopped | p*ₕ | pair: side −1 / side +1 (fate40, T40) | stall npz (MB) | peak working set |
  |---|---|---|---|---|---|---|---|---|---|---|
  | B = 0, hk 2 (h = 0.00177), δ = 1e-10 | 0 | 0 | 2005.6 s (33.4 min) | 35 | 9.31e-13 | None | 3.604197921231389e-05 | −1, 13.6937 / +1, 17.6237 | 14.1, 17.6 | 0.21 GiB |
  | B = 0.01, hk 2, δ = 1e-10 | 1 | 0 | 1930.4 s (32.2 min) | 33 | 5.39e-13 | None | 1.291556523473181e-04 | −1, 13.7050 / +1, 17.6263 | 20.4, 25.4 | 0.21 GiB |
  | B = 0.014, hk 2, δ = 1e-10 | 2 | 0 | 1987.4 s (33.1 min) | 34 | 5.28e-13 | None | 2.187677560047320e-04 | −1, 13.7513 / +1, 17.6388 | 20.4, 25.5 | 0.21 GiB |

  Wall is each log's last line (the job's total seconds); the bisections took 1740, 1655 and 1718 s (35, 33 and 34 runs, no bracket move), the
  pair sides 115 and 151 s, 116 and 159 s, 114 and 155 s. The peak is the largest `PeakWorkingSet64` of the job's python process over the
  samples every 10 s (it may miss growth in the last 10 s). The largest `stall/*.npz` is 25.5 MB (under the 90 MB bar); `runs/` is 118 MB.
- **Readback of the RUNS criterion** (p*ₕ equal to #273's and #392's stored hk = 2 values): the `bisect D=5 ... p* = ...` line of each job
  gives the same p*ₕ, bracket and run count as `I273-win\logs\D5_B0.01_hk2.log` and `D5_B0.014_hk2.log` (B = 0.01, 0.014) and
  `I392-win\logs\D5_B0_hk2.log` (B = 0); the `  bisect run` lines of the three jobs (A, fate, T) are identical to those logs' (the `cap` and
  seconds columns not compared).
- **Memory** (report only; nothing was stopped): the sum of the run's working sets reached 0.64 GiB and free memory stayed at or above 21.22 GiB
  (197 samples, 02:45:26 to 03:18:41).
