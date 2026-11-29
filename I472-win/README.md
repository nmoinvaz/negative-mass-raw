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

(the runner fills this in: launch time and pids, each step's start, end, rc, wall and peak memory, anything unexpected)
