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
