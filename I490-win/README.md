# I490-win: #454's m = 6 static runs under two more roundoff realizations (#490, part 2)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/490. Code:
`notes/wormhole_evolution/ct_convergence.py` at main da4daf2 or later (`job --noise=U --seed=S`: #253's relative noise U × 2⁻⁵² on the
data, seed S × 1000 + m), worktree `C:\Users\nathan\Source\negative-mass-i490`. Kit by the coordinator. Part 1 of #490 (the tolerance
ladder) was done by the coordinator: the departure is tolerance-independent.

## What runs

| lane | D | steps |
|---|---|---|
| 0 | 4 (X = 20) | static m = 6 at `--noise=1 --seed=1`, then `--seed=2` (#454's m = 6 took about 2 h here) |
| 1 | 6 (X = 12) | static m = 6 at seeds 1, 2, then m = 5 at seeds 1, 2 |

Cap 6 h per step. On the Mac at D = 6, m = 3 the noise moved t_dep by 3.4e-7 and 2.8e-7 (seeds 1, 2), the truncation seed dominating there.

## Criteria (declared by the coordinator before the runs, 2026-11-29)

- RUNS: every step rc 0 with an event at tol 1e-2.
- ROUNDOFF (#490 part 2): with #454's unperturbed t_dep(m = 6) as the third realization, the spread of t_dep(m = 6) over the three is
  compared with the departure of the m 5 → 6 slope from ln 4/W in t: 0.1367 at D = 4, 0.0034 at D = 6. The departure is called
  roundoff if the spread exceeds it; otherwise it is not roundoff of this kind. At D = 6 the m = 5 spread is reported beside it.
The coordinator does the analysis; the runner reports the numbers only.

## Run history

Launch 2026-11-29 13:53:04 (local time of the laptop), by `conhost.exe --headless powershell.exe -File run_lane.ps1 -Lane L` through
WMI `Win32_Process.Create`. Worktree `negative-mass-i490` detached at main da4daf2, venv Python 3.14, one thread per process, below-normal
priority.

| item | pid |
|---|---|
| lane 0 conhost / powershell | 8484 / 9516 |
| lane 1 conhost / powershell | 13316 / 19588 |
| keepawake lane 0 / lane 1 | 6924 / 18676 |
| memsample | 22656 |

Steps started at 13:53:04 (launcher pid, then worker): `static_D4_m6_seed1` 15188, `static_D6_m6_seed1` 21472. At 13:53:09 each worker held
0.16 to 0.19 GiB; free memory 21.3 GiB.

Finished 2026-11-29 19:40:01. All six steps rc 0, each with an event at tol 1e-2. Lane 1 ended 15:17:29, lane 0 at 19:40:01. Markers
`lane0_done` and `lane1_done` both read `done`. Nothing of mine runs. The step table is `steps_table.md`, made by `steps_table.py` from
`queue_lane<L>.log` and `memlog.csv` (peak = largest peak working set over the samples of the step's python processes; wall = end minus
start from the queue log). Free memory never fell below 15.55 GiB.

| lane | step | start | end | rc | wall | peak GiB |
|---|---|---|---|---|---|---|
| 0 | static_D4_m6_seed1 | 13:53:04 | 16:04:48 | 0 | 131 min 44 s | 0.22 |
| 0 | static_D4_m6_seed2 | 16:04:48 | 19:40:01 | 0 | 215 min 13 s | 0.20 |
| 1 | static_D6_m6_seed1 | 13:53:04 | 14:27:55 | 0 | 34 min 51 s | 0.20 |
| 1 | static_D6_m6_seed2 | 14:27:55 | 15:01:45 | 0 | 33 min 50 s | 0.18 |
| 1 | static_D6_m5_seed1 | 15:01:45 | 15:09:34 | 0 | 7 min 49 s | 0.15 |
| 1 | static_D6_m5_seed2 | 15:09:34 | 15:17:29 | 0 | 7 min 55 s | 0.15 |

Interpolated event time at tol 1e-2 (`interpolated t =` of each step's log, copied). Seed 0 rows are #454's unperturbed runs, copied from
`I454-win/steps_table.md`; the others are this run's `--noise=1 --seed=S`.

| D | m | seed | h | wall (s) | interpolated t at tol 1e-2 |
|---|---|---|---|---|---|
| 4 | 6 | 0 (#454) | 0.0001104854 | 7158.8 | 16.538847 |
| 4 | 6 | 1 | 0.0001104854 | 7903.1 | 16.397461 |
| 4 | 6 | 2 | 0.0001104854 | 12911.9 | 16.379887 |
| 6 | 6 | 0 (#454) | 0.0001104854 | 2044.2 | 7.004071 |
| 6 | 6 | 1 | 0.0001104854 | 2090.3 | 7.006616 |
| 6 | 6 | 2 | 0.0001104854 | 2028.9 | 7.006686 |
| 6 | 5 | 0 (#454) | 0.0002209709 | 473.4 | 6.367124 |
| 6 | 5 | 1 | 0.0002209709 | 467.9 | 6.367172 |
| 6 | 5 | 2 | 0.0002209709 | 474.8 | 6.367199 |

Notes:

- The D = 4 seed 2 step took 12911.9 s against 7903.1 s for seed 1 (1.63 times), with lane 1 finished at 15:17 and nothing of mine
  beside it. The cause is not known. #454's unperturbed run took 7158.8 s.
- The kit's comments and the line `stopped at 4 h` say 4 h; the cap in `run_lane.ps1` is 21600000 ms (6 h), as the README says. No step
  came near either.
- The numbers are reported only; the spread and the comparison with 0.1367 and 0.0034 are the coordinator's.
