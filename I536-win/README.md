# I536-win: the θ ladder of the Witten operator's s_min at fixed speeds, 20 to 100 v_c (#536)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/536. Code: main f886859 or later,
`notes/warp/zero_modes_sectors.py points` (the coordinator's), worktree `C:\Users\nathan\Source\negative-mass-i536`. Reads `I526-win` (read
only). Kit by the coordinator; the coordinator does the analysis.

## Why

#526 found the default discretization (24 θ intervals) unconverged beyond about 10 v_c: 32 intervals lower s_min (σR = 2, m = ½, −v) by
6.4 % at 40 v_c and 30 % at 100, while r_out 1600 moves it by at most 4.3e-4. The coordinator's Mac ladder (`I526-mac-review`) at 40 v_c:
0.120113 (24), 0.112414 (32), 0.111029 (48), with h halved moving it by 2.6e-6. Before #98 fits the decay, the θ error must be known at
each speed it uses.

## What runs

`points` computes s_min at fixed speeds for one discretization (Lanczos, k = 3; the dense solver too where n ≤ 7000), no certificate.

| lane | steps |
|---|---|
| 0 | σR = 2, m = ½, −v, 64 θ intervals at v/v_c = 20, 40, 70, 100; then σR = 4, 48 intervals, the same speeds (the two largest, one at a time) |
| 1 | σR = 2, m = ½, −v, 24, 32, 48 intervals; then the mutated point (24 intervals, 40 v_c, `--mutate=offset`) |
| 2 | σR = 4, m = ½, −v, 24 and 32 intervals; then σR = 2, m = 3/2, −v, 48 intervals at 40 and 100 v_c |

Sizes n from 4784 (σR = 2, 24) to about 12 400 (σR = 2, 64) and 14 000 (σR = 4, 48). Estimates (from #526's rates, one thread): lane 0
2 to 5 h, lanes 1 and 2 under 2 h. Memory: up to about 10 GB for lane 0's steps; the sampler only reports. Cap 14 h per step.

## Criteria (declared by the coordinator before the runs, 2026-12-03)

From the raw repository's root:

    python3 zero_modes_sectors.py report536 --raw=<raw root>

- LZ: Lanczos equals the dense solver within 1e-9 wherever both ran.
- X: the 24- and 32-interval points at 40, 70 and 100 v_c equal #526's scan samples there within 1e-9 (σR = 2: `runs100`, `res_nth`;
  σR = 4: `runs100`), 9 points.
- XMUT: the mutated point differs from #526's by more than 1e-9 (it must).
- CONV, a declared reading, not a pass or fail: at each (σR, v), the finest value with its last step |s(finest) − s(previous)| and the
  step before; "converged" when the last step is at most 1 % of s and smaller than the step before. #98's fit uses only the (σR, v)
  marked converged, with the last step as the spread (not an enclosure).
- ORD48: at 48 intervals, σR = 2, −v, m = 3/2 exceeds m = ½ by 0.05 at 40 and 100 v_c.

The runner reports numbers only.

## Run history

### Launch

- Launch 2026-12-03 00:12:54 (laptop local time), through WMI `Win32_Process.Create` of `conhost.exe --headless cmd.exe /c <file>`; helper `launch/launch536.ps1`, record `launch/launch536.log`.
- Code: worktree `negative-mass-i536`, detached at main 9464806. Kit: this folder at bb9017fe. Runner: negative-mass-win-i536-me2 (claude-me2).
- Step lists checked with `I536_LIST=1` before the launch: lane 0 two steps, lane 1 four, lane 2 three, as in the table above.

| process | conhost | cmd | powershell |
|---|---|---|---|
| lane 0 | 22208 | 22068 | 25308 |
| lane 1 | 14896 | 25412 | 23240 |
| lane 2 | 12084 | 14480 | 24672 |
| keepawake 0 (queue pid 25308) | 2092 | | 25736 |
| keepawake 1 (queue pid 23240) | 24732 | | 668 |
| keepawake 2 (queue pid 24672) | 17012 | | 11420 |
| memsample | 9484 | | 6424 |
