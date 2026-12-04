# I522-win: a planted horizon that shrinks to a known least radius, read through code 1's march and zoom (#522)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/522. Code: main fe62c6b or later,
`notes/wormhole_evolution/bh_vaidya_planted.py` (the coordinator's; it imports code 1, `bh_phantom_endstate.py`, unchanged), worktree
`C:\Users\nathan\Source\negative-mass-i522`. Kit by the coordinator; the coordinator does the analysis.

## Why

The least horizon radius r_min of the small holes a phantom pulse leaves (#513 to #524) is read from code 1 with its own 1 to 4 %
scatter over h as the error bar (#516). Code 1's planted check is static Schwarzschild, whose horizon does not shrink. Here ingoing
negative-energy null dust shrinks a hole of radius 0.6 to 2 M1 = 0.3 (`mid`) and 0.06 (`small`, the regime of #514's holes). The dust enters
only the constraint on the initial ray, so code 1 runs unchanged, and the planted least radius is exactly 2 M1 (method in the script).

Development marches on the Mac (h 0.005 to 0.0003125, after the criteria were written, not runs of record) read mid within 2e-4 to 2e-3
of 2 M1 and small 3 to 5 % high, not converging with h, with the least radius at x+ = 3.38 to 3.40, before the dust ends at 3.5. This kit
carries both cases to the real runs' finest h, 0.0000390625.

## What runs

| lane | steps |
|---|---|
| 0 | `small` at h = 0.000625, 0.0003125, 0.00015625, 0.000078125 |
| 1 | `small` at h = 0.0000390625 |
| 2 | `mid` at h = 0.000625 to 0.0000390625 (five) |
| 3 | diagnostics, `small` at h = 0.0003125: XP = 14; rcut = 0.005 |

Each run is one process (numba, one thread). On the Mac h = 0.0003125 takes about 20 s, so h = 0.0000390625 should take under an hour
on the laptop. Memory is small. Cap 14 h per step.

## Criteria (declared by the coordinator before the runs; in the script's docstring at 5703798)

    python3 bh_vaidya_planted.py check --raw=<this folder>
    python3 bh_vaidya_planted.py check --raw=<this folder> --mutate=shift      (must fail V1)
    python3 bh_vaidya_planted.py ref --case=small --mutate=sign                  (must fail RF1)

- RF1: the initial ray's Misner-Sharp mass is λ₀/2 to 1e-12 before the dust and constant to 1e-11 after it.
- V1: at the finest h, |r_min − 2 M1| ≤ 1 % of 2 M1 in both cases.
- V2 (reported): whether the error shrinks with h, and its order over the last halving.
- V3: `shift` (the check against 2 (M1 + 0.012)) fails V1.
- Reported, not gated: the diagnostics (`diag/`) and where each least radius sits (`xpmin_seq`).

The runner reports numbers only.

## Run history

### Launch

Launched 2026-12-03 09:50:46 (laptop clock) by `launch/launch522.ps1` (WMI `Win32_Process.Create` of
`conhost.exe --headless cmd.exe /c <file>`, so a session restart cannot end the lanes). Code: worktree
`negative-mass-i522`, detached at main fe62c6b. Python: the venv314 `python.exe` named in `run_lane.ps1`. Free memory
at launch 22.98 GiB, nothing else of mine running.

| lane | queue powershell pid | keepawake powershell pid | first step | its launcher pid : python pid |
|---|---|---|---|---|
| 0 | 2944 | 17500 | `small` h = 0.000625 | 21712 : 13812 |
| 1 | 1236 | 24632 | `small` h = 0.0000390625 | 20548 : 24580 |
| 2 | 3528 | 19780 | `mid` h = 0.000625 | 14276 : 14760 |
| 3 | 19104 | 25844 | `small` h = 0.0003125, XP = 14 | 17544 : 19140 |

`memsample.ps1` powershell pid 3576. `launch/launch522.log` holds the conhost, cmd and powershell pids.
`I522_LIST=1` with `run_lane.ps1 -Lane 0` to `-Lane 3` listed the steps in the table above before launch (4, 1, 5, 2).

### Steps

﻿| lane | step | start | end | rc | wall s | peak GiB | memlog rows |
|---|---|---|---|---|---|---|---|
| 0 | runs_v_small_h0.000625 | 2026-12-03T09:50:46 | 2026-12-03T09:51:21 | 0 | 35 | 0.13 | 8 |
| 0 | runs_v_small_h0.0003125 | 2026-12-03T09:51:21 | 2026-12-03T09:52:59 | 0 | 98 | 0.13 | 18 |
| 0 | runs_v_small_h0.00015625 | 2026-12-03T09:52:59 | 2026-12-03T09:58:31 | 0 | 332 | 0.14 | 66 |
| 0 | runs_v_small_h0.000078125 | 2026-12-03T09:58:31 | 2026-12-03T10:19:37 | 0 | 1266 | 0.15 | 250 |
| 1 | runs_v_small_h0.0000390625 | 2026-12-03T09:50:46 | 2026-12-03T22:40:18 | 0 | 46172 | 0.19 | 1014 |
| 2 | runs_v_mid_h0.000625 | 2026-12-03T09:50:47 | 2026-12-03T09:51:19 | 0 | 32 | 0.15 | 8 |
| 2 | runs_v_mid_h0.0003125 | 2026-12-03T09:51:19 | 2026-12-03T09:52:53 | 0 | 94 | 0.13 | 18 |
| 2 | runs_v_mid_h0.00015625 | 2026-12-03T09:52:53 | 2026-12-03T09:58:12 | 0 | 319 | 0.14 | 62 |
| 2 | runs_v_mid_h0.000078125 | 2026-12-03T09:58:12 | 2026-12-03T10:18:30 | 0 | 1218 | 0.15 | 240 |
| 2 | runs_v_mid_h0.0000390625 | 2026-12-03T10:18:30 | 2026-12-03T23:02:07 | 0 | 45817 | 0.19 | 944 |
| 3 | diag_v_small_h0.0003125_XP14 | 2026-12-03T09:50:47 | 2026-12-03T09:52:59 | 0 | 132 | 0.13 | 26 |
| 3 | diag_v_small_h0.0003125_rcut0.005 | 2026-12-03T09:52:59 | 2026-12-03T09:54:37 | 0 | 98 | 0.13 | 20 |

Last log line of each run (`logs\<step>.log`), in the order of the step table, with the step's peak:

```
run small h 0.000625: 2 M1 0.0600000000, rmin 0.0630169663 (rel +5.028e-02) at x+ 3.3856, x_c 2.609612205419689, depth 6; 33 s    (peak 0.13 GiB)
run small h 0.0003125: 2 M1 0.0600000000, rmin 0.0618045366 (rel +3.008e-02) at x+ 3.3816, x_c 2.609615942826494, depth 6; 97 s    (peak 0.13 GiB)
run small h 0.00015625: 2 M1 0.0600000000, rmin 0.0614630224 (rel +2.438e-02) at x+ 3.3973, x_c 2.6096163256885485, depth 6; 331 s    (peak 0.14 GiB)
run small h 7.8125e-05: 2 M1 0.0600000000, rmin 0.0651195038 (rel +8.533e-02) at x+ 3.3312, x_c 2.609614249530714, depth 6; 1265 s    (peak 0.15 GiB)
run small h 3.90625e-05: 2 M1 0.0600000000, rmin 0.0623008026 (rel +3.835e-02) at x+ 3.3638, x_c 2.609616688726237, depth 6; 46170 s    (peak 0.19 GiB)
run mid h 0.000625: 2 M1 0.3000000000, rmin 0.3000585992 (rel +1.953e-04) at x+ 3.4263, x_c 2.4728685250692073, depth 6; 31 s    (peak 0.15 GiB)
run mid h 0.0003125: 2 M1 0.3000000000, rmin 0.3000719168 (rel +2.397e-04) at x+ 3.4228, x_c 2.472866796785965, depth 6; 93 s    (peak 0.13 GiB)
run mid h 0.00015625: 2 M1 0.3000000000, rmin 0.3000232893 (rel +7.763e-05) at x+ 3.4389, x_c 2.472872488708235, depth 6; 317 s    (peak 0.14 GiB)
run mid h 7.8125e-05: 2 M1 0.3000000000, rmin 0.3000061131 (rel +2.038e-05) at x+ 3.4537, x_c 2.472874363695737, depth 6; 1217 s    (peak 0.15 GiB)
run mid h 3.90625e-05: 2 M1 0.3000000000, rmin 0.3000041119 (rel +1.371e-05) at x+ 3.4574, x_c 2.4728745709557556, depth 6; 45815 s    (peak 0.19 GiB)
run small h 0.0003125: 2 M1 0.0600000000, rmin 0.0618045366 (rel +3.008e-02) at x+ 3.3816, x_c 2.609615942826494, depth 6; 131 s    (peak 0.13 GiB)
run small h 0.0003125: 2 M1 0.0600000000, rmin 0.0618045366 (rel +3.008e-02) at x+ 3.3816, x_c 2.609615942826494, depth 6; 96 s    (peak 0.13 GiB)
```

memlog.csv: 636 samples, 2026-12-03T09:50:48 to 2026-12-03T23:02:04, minimum free memory 0.00 GiB, largest sampler gap 41005 s.

### End

All four lanes wrote `done` (lane 0 10:19:38, lane 1 22:40:18, lane 2 23:02:07, lane 3 09:54:37). 12 of 12 steps rc 0, none stopped at the
14 h cap, every `logs\*.err` empty. Keep-awake and sampler ended on their own (`queue.log`: 09:54:47, 10:19:47, 22:40:35, 23:02:36).
Peak memory over all steps 0.19 GiB. `launch/tab522_out.md` holds r_min per h and case, copied from each run's last log line and checked
against its JSON by `launch/tab522.py` (no mismatch; with `rmin` raised by 1e-4 in a scratch copy of one JSON it printed `MISMATCH`).

### Standby (reported, not interpreted)

The System log has Modern Standby entered at 10:44:53 and 22:08:04 and exited at 22:08:04 and 22:12:07. The lanes' keep-awake
(`SetThreadExecutionState`) was running for lanes 1 and 2 throughout (`queue.log`) and did not prevent it. `memlog.csv` has one gap over 60 s,
10:44:43 to 22:08:08, 41005 s (`launch/gaps522_out.txt`). The two steps then running, lane 1 `small` and lane 2 `mid` at h = 0.0000390625,
carry it in their wall of 46172 s and 45817 s; less the 41005 s gap that is 5167 s and 4812 s (arithmetic on the wall, not a CPU time). The
runs' own `; N s` tails (46170 and 45815) are wall time too. Every other step ended by 10:19:37, before the standby.

The summary line's minimum free memory of 0.00 GiB is the first sampler row after the wake (22:08:08; 22.43 GiB at 10:44:43 and 21.12 GiB at
22:08:19). Without that row the minimum is 17.74 GiB.

README text above says h = 0.0000390625 "should take under an hour"; the awake time of those two steps was 4812 to 5167 s.

### Diagnostics (reported, not interpreted)

Both diagnostic runs (`small`, h = 0.0003125, `--XP=14` and `--rcut=0.005`) print the default run's r_min 0.0618045366 at x+ 3.3816 to every
digit. `launch/diagcmp522_out.txt`: the JSON fields that differ from the default run are only `XP` (10 to 14) and `secs` (96.85 to 130.63) for
the first, and only `rcut` (0.02 to 0.005) and `secs` (96.85 to 96.44) for the second. `rmin_seq` and `xpmin_seq` are equal in all three.

### Files in `launch/`

`launch522.ps1`, `launch522.log` and the `lane`, `ka` and `memsample` `.cmd` files start the run; `hist522.py` makes the step table
(`hist522_out.md`), `tab522.py` the r_min tables (`tab522_out.md`), `gaps522.py` the sampler gaps (`gaps522_out.txt`) and `diagcmp522.py`
the diagnostic comparison (`diagcmp522_out.txt`); all run as `python -I -X utf8 <script> <this folder>` (`gaps522.py` takes `memlog.csv`).
The report commands under Criteria were not run.
