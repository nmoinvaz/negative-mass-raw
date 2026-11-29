# I472-win: the tanh shift check at sigmaR = 8 with p and the panel count separated (#472)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/472. Code: `notes/warp/tanh_spectrum.py`
at main 5ae2b4a or later (#141's `--p` and `--npan` options), worktree `C:\Users\nathan\Source\negative-mass-i472`. Kit by the coordinator
(`run_lane.ps1`, `keepawake.ps1`; `memsample.ps1` is #444's with the script name changed).

## What runs

| lane | step | command (from the worktree root) |
|---|---|---|
| 0 | `shift_p60_n160` | `python notes\warp\tanh_spectrum.py --part=shift --sigmas=8 --p=8:60 --npan=160` |
| 1 | `shift_p200_n120` | `python notes\warp\tanh_spectrum.py --part=shift --sigmas=8 --p=8:200 --npan=120` |

One process per lane, below-normal priority, one BLAS thread. #141's `shift_p200` (p = 200, 160 panels) took 50 min and 4.57 GiB on dh610.
Stop: a step still running after 4 h is ended (its own PID) and the lane file reads `stopped`.

## Criteria (declared by the coordinator before the runs, 2026-11-29)

The references: #96's `shift` at p = 60 read a worst level error of 1.6e-11; #141's at p = 200 with 160 panels read 2.7e-14
(`I141-dh610/shift_p200.log`). Lane 0 differs from #141's run only in p, lane 1 only in the panel count.

- RUNS: both steps rc 0 with a `[PASS] shift` or `[FAIL] shift` line and a worst error over the levels printed for m = 1/2, 3/2, 5/2.
- CARRY: the factor of each lane is its worst error over the three m divided by 2.7e-14. A factor above 10 names that lane's changed
  parameter (p for lane 0, panels for lane 1) as carrying the drop; both above 10: both; neither: neither. The coordinator reads this from
  the logs; the runner reports the numbers only.

## Run history

- **Launch** 2026-11-29 06:26:25 through WMI with `conhost.exe --headless` (`run_lane.ps1 -Lane 0` and `-Lane 1`; conhost pids 25732 and 11424, their powershells 25896 and 24168, the step pythons 20680 and 12564 with workers 9848 and 14088). One `keepawake.ps1` per lane's powershell (conhost 9520 and 20952, powershells 2648 and 24320, started 06:26:38) and `memsample.ps1` (conhost 15920, powershell 23376, started 06:26:38); below-normal priority, one BLAS thread; 21.5 GiB free at the launch. Worktree `negative-mass-i472` detached at main 7fe4e00 (5ae2b4a is an ancestor; `--p` and `--npan` are in the script's usage).

- **Ends**: lane 0 finished 06:28:37 (`lane0_done` reads `done`; keep-awake end 06:28:39), 2 min 12 s after the launch; lane 1 finished
  06:47:02 (`lane1_done` reads `done`; keep-awake end 06:47:09), 20 min 37 s after the launch. Both steps returned rc 0, both `.err`
  files are empty, and `queue.log` holds the four keep-awake lines. `memsample.ps1` stopped by itself on the two done files (121
  samples, 06:26:39 to 06:46:57; lowest free memory 17.36 GiB). None of my processes remain. The README expected 1 to 3 h; the stop was 4 h.

### Steps

| Step | lane | rc | start | end | wall (queue log) | wall (script's own line) | peak working set (GiB, `memlog.csv`) |
|---|---|---|---|---|---|---|---|
| `shift_p60_n160` | 0 | 0 | 06:26:25 | 06:28:37 | 2 min 12 s | 130 s | 0.52 |
| `shift_p200_n120` | 1 | 0 | 06:26:25 | 06:47:02 | 20 min 37 s | 1235 s | 4.58 |

Each step is a launcher python (0.00 GiB) and one worker python (pid 9848 for lane 0, 14088 for lane 1); the peak is the worker's `PeakWorkingSet64`.
The sampler reads it every 10 s, so the last sample before each worker exited holds the peak (0.52 and 4.58 GiB).

### Results (copied from `logs\shift_p60_n160.log` and `logs\shift_p200_n120.log`)

| run | verdict line | worst error over the levels n <= 4 at m = 1/2 | m = 3/2 | m = 5/2 | worst over the levels (the line's number) | max abs(Re mu)/abs(mu) |
|---|---|---|---|---|---|---|
| lane 0: p = 60, 160 panels | `[PASS] shift` | 1.6e-11 | 4.2e-15 | 3.9e-15 | 1.6e-11 | 7.7e-12 |
| lane 1: p = 200, 120 panels | `[PASS] shift` | 3.2e-14 | 4.4e-15 | 3.3e-15 | 3.2e-14 | 3.1e-15 |

```
  [PASS] shift: p = 60, 160 panels: worst error over the levels 1.6e-11, rho = 1.0000000000, max |Re mu|/|mu| 7.7e-12
  [PASS] shift: p = 200, 120 panels: worst error over the levels 3.2e-14, rho = 1.0000000000, max |Re mu|/|mu| 3.1e-15
```

The worst over the three m is 1.6e-11 for lane 0 and 3.2e-14 for lane 1. The top abs(mu) printed is 1.0000000000, 0.6000000000 and 0.4285714286
for m = 1/2, 3/2, 5/2 in both runs. Both logs end `all checks passed`. Not interpreted here; the coordinator reads the CARRY criterion.

### Unexpected

- Both logs print `peak resident memory nan GiB` (the script's own memory report; this laptop has no `resource` module). The peaks above are from `memlog.csv`.
- Cost against the references: the issue and #141 give 50 min and 4.57 GiB for p = 200 with 160 panels on dh610. Here p = 200 with 120 panels took 20 min 37 s
  and peaked at 4.58 GiB; p = 60 with 160 panels took 2 min 12 s and peaked at 0.52 GiB.
- `INDEX.md` was not regenerated (the task said to add the folder and push only).
