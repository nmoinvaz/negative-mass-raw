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

### End

- Lane 0 ended 2026-12-03 01:58:29 (`lane0_done` holds `done`): 3 of 3 steps rc 0, none stopped at 14 h, every `logs\*.err` empty.
- `keepawake.ps1` ended 01:58:35 (queue pid gone); `memsample.ps1` stopped on `lane0_done`; no process of this run remains.

### Steps

Copied by `launch/hist537.py` (output `launch/hist537_out.md`). Peak GiB is the largest PeakWorkingSet64 the sampler (every 10 s)
saw for the step's python process; wall s is the queue log's start to end. samples counts memlog entries (the launcher and its python child, one each per 10 s), not scan samples.

| lane | step | start | end | rc | wall s | peak GiB | samples |
|---|---|---|---|---|---|---|---|
| 0 | p_s2_m0.5_e-1_nth80 | 2026-12-03T01:00:34 | 2026-12-03T01:14:34 | 0 | 840 | 14.35 | 166 |
| 0 | p_s2_m0.5_e-1_nth96 | 2026-12-03T01:14:34 | 2026-12-03T01:34:14 | 0 | 1180 | 20.30 | 234 |
| 0 | p_s4_m0.5_e-1_nth64 | 2026-12-03T01:34:14 | 2026-12-03T01:58:29 | 0 | 1455 | 20.41 | 286 |

Last log line of each run (`logs\<step>.log`), in the order of the step table:

```
points sigma 2 m 0.5 sign -1 nth 80 h 0.1: n 15088, 1 speeds; 839 s    [peak 14.35 GiB]
points sigma 2 m 0.5 sign -1 nth 96 h 0.1: n 18032, 1 speeds; 1179 s    [peak 20.30 GiB]
points sigma 4 m 0.5 sign -1 nth 64 h 0.05: n 18084, 3 speeds; 1453 s    [peak 20.41 GiB]
```

memlog.csv: 343 samples, 2026-12-03T01:00:34 to 2026-12-03T01:58:23, minimum free memory 4.85 GiB, largest sampler gap 11 s.

### Values

Copied by `launch/tab537.py` (output `launch/tab537_out.md`) from `points/*.json`, as stored; no differences or verdicts.

| sigma R | m | sign | nth | n | mutation | v/vc | s (Lanczos) | s (dense) |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.5 | -1 | 80 | 15088 | - | 100 | 0.069644400100 | - |
| 2 | 0.5 | -1 | 96 | 18032 | - | 100 | 0.069590792812 | - |
| 4 | 0.5 | -1 | 64 | 18084 | - | 40 | 0.137097066911 | - |
| 4 | 0.5 | -1 | 64 | 18084 | - | 70 | 0.105715018889 | - |
| 4 | 0.5 | -1 | 64 | 18084 | - | 100 | 0.089633923975 | - |

Files: p_s2_m0.5_e-1_nth80.json, p_s2_m0.5_e-1_nth96.json, p_s4_m0.5_e-1_nth64.json
