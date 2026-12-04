# I546-win: planted tiny holes with narrow dust through code 1's march and zoom (#546 part 2)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/546. Code: branch
`wip/i546-horizon` at 7a55ec8, `notes/wormhole_evolution/bh_vaidya_horizon.py runB` (the coordinator's; it imports
`bh_vaidya_planted.py` and code 1 `bh_phantom_endstate.py`, unchanged), worktree `C:\Users\nathan\Source\negative-mass-i546`. Kit by the
coordinator; the coordinator does the analysis. Criteria (B0 to B2) and the controls already run are in `I546-mac/README.md`.

## Why

#522's planted test showed code 1 reads a shrinking horizon high: an early error in where the march places the horizon is amplified
while rays sit near the shrinking hole (#546 part 1). The amplification depends on how long the shrink lasts relative to the final hole.
These cases match the size and duration of #523's two smallest floors, with the dust width doubled and halved, to decide whether #523's
ruling-out of strict proportionality stands (bias below +30 % at 2 M1 = 0.00107).

## What runs

| lane | steps (2 M1, dust half-width wd, h) |
|---|---|
| 0 | (0.00107, 0.0056, 0.0000390625), then (0.00182, 0.0224, 0.0000390625) |
| 1 | (0.00107, 0.0028, 0.0000390625), then (0.00182, 0.0056, 0.0000390625) |
| 2 | (0.00107, 0.0112, 0.0000390625), then (0.00182, 0.0112, 0.0000390625) |
| 3 | all six cases at h = 0.000078125, the 0.00107 cases first |

Each step is one process (numba, one thread), rcut 0.0003. #522's steps at h = 0.0000390625 took 4800 to 5200 s awake on this laptop, so
lanes 0 to 2 should take about 3 h awake and lane 3 about 2 h. Memory is small (#522: 0.19 GiB peak). Cap 14 h per step.

`keepawake.ps1` now also requests the display (ES_DISPLAY_REQUIRED); in #522 the system-only request did not stop Modern Standby. The
request ends when the lane's queue ends; no power setting or plan is changed.

## Commands

From this folder's parent, after `git pull --no-rebase`:

    git -C C:\Users\nathan\Source\negative-mass fetch -q origin
    git -C C:\Users\nathan\Source\negative-mass worktree add --detach C:\Users\nathan\Source\negative-mass-i546 7a55ec8
    $env:I546_LIST = "1"; foreach ($l in 0..3) { powershell -NoProfile -File I546-win\run_lane.ps1 -Lane $l }; $env:I546_LIST = ""
    powershell -NoProfile -ExecutionPolicy Bypass -File I546-win\launch\launch546.ps1

The coordinator's check (not the runner's): `python3 bh_vaidya_horizon.py checkB --raw=<this folder>` and `--mutate=shift`.

## Run history

(The runner's: launch time, pids, the step table with rc, wall and peak memory, standby gaps, and each run's last log line. Numbers
only.)

### Launch (runner, surface-laptop-4)

- Raw clone `C:\Users\nathan\Source\negative-mass-raw` pulled at d93c1ab7. Code worktree `C:\Users\nathan\Source\negative-mass-i546`,
  detached at 7a55ec8. The step listing printed 2, 2, 2 and 6 steps.
- Launch 2026-12-03 23:48:39 (`launch\launch546.ps1`, record in `launch\launch546.log`), on AC power, free memory 19.4 GiB.

| lane | queue powershell pid | keepawake pid | first step python pid |
|---|---|---|---|
| 0 | 19168 | 8908 | 19048 |
| 1 | 9844 | 10608 | 24064 |
| 2 | 10868 | 24732 | 10848 |
| 3 | 21712 | 18688 | 23760 |

memsample powershell pid 24192. Another project's job was already running (`highm_check.py scaled`, pids 15372 and 16500, about 2
cores); it is not touched. The four lanes run at below-normal priority.
