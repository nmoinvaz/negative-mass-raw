# I537-win: more rungs of #536's θ ladder (σR = 2 at 100 v_c, σR = 4 at 40 to 100 v_c) (#537)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/537. Code: main 268c87a or later,
`notes/warp/zero_modes_sectors.py points`, worktree `C:\Users\nathan\Source\negative-mass-i537`. Reads `I536-win` (read only). Kit by
the coordinator; the coordinator does the analysis.

## Why

#536's declared reading left σR = 2 at 100 v_c (last step 3.3e-3 at 64 intervals) and σR = 4 at 40, 70, 100 v_c (48 intervals) not
converged. #98's fit uses only converged speeds.

## What runs

One lane, one step at a time (each process up to about 21 GB): σR = 2, m = ½, −v at 100 v_c with 80 and then 96 θ intervals; σR = 4,
m = ½, −v at 40, 70, 100 v_c with 64 intervals. Estimate 1 to 3 h. Cap 14 h per step.

## Criteria (declared by the coordinator before the runs, 2026-12-03)

    python3 zero_modes_sectors.py report536 --raw=<raw root> --also=I537-win

- The checks of #536 (LZ, X, XMUT, ORD48) pass on the merged ladder as they did on #536's alone.
- CONV, the declared reading of #536 on the merged ladder: converged when the last step is at most 1 % of s and smaller than the step
  before. #98 uses only converged (σR, v), with the last step as the spread.

The runner reports numbers only.

## Run history

### Launch

- Launch 2026-12-03 01:00:34 (surface-laptop-4 local time), through WMI `Win32_Process.Create` of `conhost.exe --headless cmd.exe /c <file>`;
  helper `launch/launch537.ps1` (log `launch/launch537.log`).
- Lane 0: conhost 19164, cmd 24112, powershell 14948 (the queue pid `keepawake.ps1` waits on).
- `keepawake.ps1`: conhost 22196, powershell 26104. `memsample.ps1`: conhost 15096, powershell 5520.
- Worktree `C:\Users\nathan\Source\negative-mass-i537`, detached at main 268c87a. Kit commit 5cb70ca1.
- `I537_LIST=1 run_lane.ps1 -Lane 0` listed the 3 steps of the What runs section.

