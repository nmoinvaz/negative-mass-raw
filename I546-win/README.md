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

### End (runner, surface-laptop-4)

All four `lane*_done` files read `done`. Lane 3 ended 02:11:32, lane 0 02:47:16, lane 2 02:49:30, lane 1 02:49:39; the keepawake
processes ended with their queues (`queue.log`). 12 of 12 steps rc 0, none stopped at 14 h, every `logs\*.err` empty. Launch to last
step: 3 h 01 min. The other project's job seen at launch was no longer running at 01:51.

Steps (`launch\hist546.py`, output in `launch\hist546_out.md`; wall from `queue_lane*.log`, peak memory from `memlog.csv`):

| lane | step | start | end | rc | wall s | peak GiB | memlog rows |
|---|---|---|---|---|---|---|---|
| 0 | runs_B_0.00107_0.0056_h0.0000390625 | 2026-12-03T23:48:39 | 2026-12-04T01:20:47 | 0 | 5528 | 0.21 | 1088 |
| 0 | runs_B_0.00182_0.0224_h0.0000390625 | 2026-12-04T01:20:47 | 2026-12-04T02:47:16 | 0 | 5189 | 0.19 | 1022 |
| 1 | runs_B_0.00107_0.0028_h0.0000390625 | 2026-12-03T23:48:40 | 2026-12-04T01:22:40 | 0 | 5640 | 0.19 | 1110 |
| 1 | runs_B_0.00182_0.0056_h0.0000390625 | 2026-12-04T01:22:40 | 2026-12-04T02:49:39 | 0 | 5219 | 0.18 | 1028 |
| 2 | runs_B_0.00107_0.0112_h0.0000390625 | 2026-12-03T23:48:41 | 2026-12-04T01:23:12 | 0 | 5671 | 0.19 | 1116 |
| 2 | runs_B_0.00182_0.0112_h0.0000390625 | 2026-12-04T01:23:12 | 2026-12-04T02:49:30 | 0 | 5178 | 0.18 | 1020 |
| 3 | runs_B_0.00107_0.0028_h0.000078125 | 2026-12-03T23:48:42 | 2026-12-04T00:14:42 | 0 | 1560 | 0.17 | 306 |
| 3 | runs_B_0.00107_0.0056_h0.000078125 | 2026-12-04T00:14:42 | 2026-12-04T00:38:28 | 0 | 1426 | 0.16 | 282 |
| 3 | runs_B_0.00107_0.0112_h0.000078125 | 2026-12-04T00:38:28 | 2026-12-04T01:01:35 | 0 | 1387 | 0.15 | 272 |
| 3 | runs_B_0.00182_0.0056_h0.000078125 | 2026-12-04T01:01:35 | 2026-12-04T01:24:28 | 0 | 1373 | 0.16 | 272 |
| 3 | runs_B_0.00182_0.0112_h0.000078125 | 2026-12-04T01:24:28 | 2026-12-04T01:48:03 | 0 | 1415 | 0.16 | 278 |
| 3 | runs_B_0.00182_0.0224_h0.000078125 | 2026-12-04T01:48:03 | 2026-12-04T02:11:32 | 0 | 1409 | 0.16 | 278 |

Last log line of each run (`logs\<step>.log`), in the order of the step table, with the step's peak:

```
runB B_0.00107_0.0056 h 3.90625e-05: 2 M1 0.0010700000, rmin 0.0013342776 (rel +2.470e-01) at x+ 3.00488, x_c 2.5298587992682586, depth 6; 5524 s    (peak 0.21 GiB)
runB B_0.00182_0.0224 h 3.90625e-05: 2 M1 0.0018200000, rmin 0.0021927137 (rel +2.048e-01) at x+ 3.01984, x_c 2.5306364029750696, depth 6; 5188 s    (peak 0.19 GiB)
runB B_0.00107_0.0028 h 3.90625e-05: 2 M1 0.0010700000, rmin 0.0012472080 (rel +1.656e-01) at x+ 3.00246, x_c 2.5297856158891223, depth 6; 5637 s    (peak 0.19 GiB)
runB B_0.00182_0.0056 h 3.90625e-05: 2 M1 0.0018200000, rmin 0.0020830064 (rel +1.445e-01) at x+ 3.00488, x_c 2.5298533082625365, depth 6; 5218 s    (peak 0.18 GiB)
runB B_0.00107_0.0112 h 3.90625e-05: 2 M1 0.0010700000, rmin 0.0013065989 (rel +2.211e-01) at x+ 3.00984, x_c 2.5300663817359608, depth 6; 5669 s    (peak 0.19 GiB)
runB B_0.00182_0.0112 h 3.90625e-05: 2 M1 0.0018200000, rmin 0.0020272593 (rel +1.139e-01) at x+ 3.00988, x_c 2.530057040842949, depth 6; 5177 s    (peak 0.18 GiB)
runB B_0.00107_0.0028 h 7.8125e-05: 2 M1 0.0010700000, rmin 0.0013898343 (rel +2.989e-01) at x+ 3.00250, x_c 2.5297879207902585, depth 6; 1558 s    (peak 0.17 GiB)
runB B_0.00107_0.0056 h 7.8125e-05: 2 M1 0.0010700000, rmin 0.0015111488 (rel +4.123e-01) at x+ 3.00492, x_c 2.5298607901739887, depth 6; 1425 s    (peak 0.16 GiB)
runB B_0.00107_0.0112 h 7.8125e-05: 2 M1 0.0010700000, rmin 0.0012133704 (rel +1.340e-01) at x+ 3.01023, x_c 2.5300670217885637, depth 6; 1386 s    (peak 0.15 GiB)
runB B_0.00182_0.0056 h 7.8125e-05: 2 M1 0.0018200000, rmin 0.0024353921 (rel +3.381e-01) at x+ 3.00469, x_c 2.5298551333951766, depth 6; 1372 s    (peak 0.16 GiB)
runB B_0.00182_0.0112 h 7.8125e-05: 2 M1 0.0018200000, rmin 0.0019634858 (rel +7.884e-02) at x+ 3.01016, x_c 2.530057657931465, depth 6; 1414 s    (peak 0.16 GiB)
runB B_0.00182_0.0224 h 7.8125e-05: 2 M1 0.0018200000, rmin 0.0026843685 (rel +4.749e-01) at x+ 3.01914, x_c 2.5306374362693176, depth 6; 1408 s    (peak 0.16 GiB)
```

memlog.csv: 1069 samples, 2026-12-03T23:48:42 to 2026-12-04T02:49:34, minimum free memory 17.95 GiB, largest sampler gap 11 s.

Standby: the sampler's largest gap is 11 s, none over 60 s (`launch\gaps546.py`, `launch\gaps546_out.txt`), so the laptop did not
sleep; the wall times are awake times. Minimum free memory 17.95 GiB. On AC power throughout.

r_min and bias per case and h, from the last log lines and checked against `runs\*.json` (`launch\tab546.py`, output in
`launch\tab546_out.md`; bias = r_min / (2 M1) - 1; no reading, the analysis is `checkB`):

| 2 M1 | wd | h | r_min | bias | x+ at r_min | h | r_min | bias | x+ at r_min | fine - coarse (pp) |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.00107 | 0.0028 | 0.000078125 | 0.0013898343 | +29.89 % | 3.00250 | 0.0000390625 | 0.0012472080 | +16.56 % | 3.00246 | -13.33 |
| 0.00107 | 0.0056 | 0.000078125 | 0.0015111488 | +41.23 % | 3.00492 | 0.0000390625 | 0.0013342776 | +24.70 % | 3.00488 | -16.53 |
| 0.00107 | 0.0112 | 0.000078125 | 0.0012133704 | +13.40 % | 3.01023 | 0.0000390625 | 0.0013065989 | +22.11 % | 3.00984 | +8.71 |
| 0.00182 | 0.0056 | 0.000078125 | 0.0024353921 | +33.81 % | 3.00469 | 0.0000390625 | 0.0020830064 | +14.45 % | 3.00488 | -19.36 |
| 0.00182 | 0.0112 | 0.000078125 | 0.0019634858 | +7.88 % | 3.01016 | 0.0000390625 | 0.0020272593 | +11.39 % | 3.00988 | +3.50 |
| 0.00182 | 0.0224 | 0.000078125 | 0.0026843685 | +47.49 % | 3.01914 | 0.0000390625 | 0.0021927137 | +20.48 % | 3.01984 | -27.01 |

Log lines and JSON agree on target, r_min and bias for all 12 runs.
