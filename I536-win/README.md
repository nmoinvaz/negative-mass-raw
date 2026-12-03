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

### End

- Lane 0 ended 2026-12-03 00:42:24, lane 1 00:30:04, lane 2 00:28:49 (last step's `rc=` line in `queue_lane<L>.log`); `lane0_done` to `lane2_done` each hold `done`.
- 9 of 9 steps rc 0, none stopped at 14 h, every `logs\*.err` empty. All three `keepawake.ps1` ended with their lane (`queue.log`); `memsample.ps1` ended on the three `_done` files. Nothing of the run is left running.
- The README's estimate was 2 to 5 h (lane 0 the long one); the whole run took 30 min.

### Steps

Copied by `launch/hist536.py` from `queue_lane<L>.log`, `memlog.csv` (10 s samples; peak = the largest PeakWorkingSet64 seen for the step's python child) and `logs\<step>.log`; saved as `launch/hist536_out.md`.

| lane | step | start | end | rc | wall s | peak GiB | samples |
|---|---|---|---|---|---|---|---|
| 0 | p_s2_m0.5_e-1_nth64 | 2026-12-03T00:12:54 | 2026-12-03T00:28:56 | 0 | 962 | 9.43 | 190 |
| 0 | p_s4_m0.5_e-1_nth48 | 2026-12-03T00:28:56 | 2026-12-03T00:42:24 | 0 | 808 | 11.90 | 158 |
| 1 | p_s2_m0.5_e-1_nth24 | 2026-12-03T00:12:55 | 2026-12-03T00:15:38 | 0 | 163 | 1.65 | 32 |
| 1 | p_s2_m0.5_e-1_nth32 | 2026-12-03T00:15:38 | 2026-12-03T00:21:07 | 0 | 329 | 2.69 | 66 |
| 1 | p_s2_m0.5_e-1_nth48 | 2026-12-03T00:21:07 | 2026-12-03T00:29:21 | 0 | 494 | 5.55 | 96 |
| 1 | p_s2_m0.5_e-1_nth24_offset | 2026-12-03T00:29:21 | 2026-12-03T00:30:04 | 0 | 43 | 1.65 | 10 |
| 2 | p_s4_m0.5_e-1_nth24 | 2026-12-03T00:12:55 | 2026-12-03T00:16:53 | 0 | 238 | 3.42 | 48 |
| 2 | p_s4_m0.5_e-1_nth32 | 2026-12-03T00:16:53 | 2026-12-03T00:24:30 | 0 | 457 | 5.68 | 90 |
| 2 | p_s2_m1.5_e-1_nth48 | 2026-12-03T00:24:30 | 2026-12-03T00:28:49 | 0 | 259 | 5.35 | 50 |

Last log line of each run (`logs\<step>.log`), in the order of the step table:

```
points sigma 2 m 0.5 sign -1 nth 64 h 0.1: n 12144, 4 speeds; 960 s    [peak 9.43 GiB]
points sigma 4 m 0.5 sign -1 nth 48 h 0.05: n 13700, 4 speeds; 807 s    [peak 11.90 GiB]
points sigma 2 m 0.5 sign -1 nth 24 h 0.1: n 4784, 4 speeds; 162 s    [peak 1.65 GiB]
points sigma 2 m 0.5 sign -1 nth 32 h 0.1: n 6256, 4 speeds; 328 s    [peak 2.69 GiB]
points sigma 2 m 0.5 sign -1 nth 48 h 0.1: n 9200, 4 speeds; 493 s    [peak 5.55 GiB]
points sigma 2 m 0.5 sign -1 nth 24 h 0.1: n 4784, 1 speeds; 42 s    [peak 1.65 GiB]
points sigma 4 m 0.5 sign -1 nth 24 h 0.05: n 7124, 4 speeds; 237 s    [peak 3.42 GiB]
points sigma 4 m 0.5 sign -1 nth 32 h 0.05: n 9316, 4 speeds; 456 s    [peak 5.68 GiB]
points sigma 2 m 1.5 sign -1 nth 48 h 0.1: n 9016, 2 speeds; 258 s    [peak 5.35 GiB]
```

memlog.csv: 174 samples, 2026-12-03T00:12:56 to 2026-12-03T00:42:14, minimum free memory 9.61 GiB, largest sampler gap 11 s.

### Values

Copied by `launch/tab536.py` from `points\*.json` (no differences, no verdicts; `report536` is the coordinator's); saved as `launch/tab536_out.md`.

| sigma R | m | sign | nth | n | mutation | v/vc | s (Lanczos) | s (dense) |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.5 | -1 | 24 | 4784 | - | 20 | 0.157816798524 | 0.157816798524 |
| 2 | 0.5 | -1 | 24 | 4784 | - | 40 | 0.120112573982 | 0.120112573980 |
| 2 | 0.5 | -1 | 24 | 4784 | - | 70 | 0.097660381515 | 0.097660381520 |
| 2 | 0.5 | -1 | 24 | 4784 | - | 100 | 0.124143180099 | 0.124143180099 |
| 2 | 0.5 | -1 | 24 | 4784 | offset | 40 | 0.120112583981 | 0.120112573980 |
| 2 | 0.5 | -1 | 32 | 6256 | - | 20 | 0.157313575378 | 0.157313575378 |
| 2 | 0.5 | -1 | 32 | 6256 | - | 40 | 0.112414253230 | 0.112414253230 |
| 2 | 0.5 | -1 | 32 | 6256 | - | 70 | 0.095381571435 | 0.095381571433 |
| 2 | 0.5 | -1 | 32 | 6256 | - | 100 | 0.087381419448 | 0.087381419448 |
| 2 | 0.5 | -1 | 48 | 9200 | - | 20 | 0.157257160438 | - |
| 2 | 0.5 | -1 | 48 | 9200 | - | 40 | 0.111029105116 | - |
| 2 | 0.5 | -1 | 48 | 9200 | - | 70 | 0.084225345504 | - |
| 2 | 0.5 | -1 | 48 | 9200 | - | 100 | 0.073302839293 | - |
| 2 | 0.5 | -1 | 64 | 12144 | - | 20 | 0.157254191317 | - |
| 2 | 0.5 | -1 | 64 | 12144 | - | 40 | 0.110974955671 | - |
| 2 | 0.5 | -1 | 64 | 12144 | - | 70 | 0.083563150223 | - |
| 2 | 0.5 | -1 | 64 | 12144 | - | 100 | 0.069959354220 | - |
| 2 | 1.5 | -1 | 48 | 9016 | - | 40 | 0.274994604882 | - |
| 2 | 1.5 | -1 | 48 | 9016 | - | 100 | 0.180575035925 | - |
| 4 | 0.5 | -1 | 24 | 7124 | - | 20 | 0.187774016668 | - |
| 4 | 0.5 | -1 | 24 | 7124 | - | 40 | 0.145838090355 | - |
| 4 | 0.5 | -1 | 24 | 7124 | - | 70 | 0.126345573541 | - |
| 4 | 0.5 | -1 | 24 | 7124 | - | 100 | 0.200136040734 | - |
| 4 | 0.5 | -1 | 32 | 9316 | - | 20 | 0.187174541893 | - |
| 4 | 0.5 | -1 | 32 | 9316 | - | 40 | 0.139063236173 | - |
| 4 | 0.5 | -1 | 32 | 9316 | - | 70 | 0.117352723117 | - |
| 4 | 0.5 | -1 | 32 | 9316 | - | 100 | 0.102158663947 | - |
| 4 | 0.5 | -1 | 48 | 13700 | - | 20 | 0.187110672772 | - |
| 4 | 0.5 | -1 | 48 | 13700 | - | 40 | 0.137168356514 | - |
| 4 | 0.5 | -1 | 48 | 13700 | - | 70 | 0.106728965075 | - |
| 4 | 0.5 | -1 | 48 | 13700 | - | 100 | 0.094506184406 | - |

Files: p_s2_m0.5_e-1_nth24.json, p_s2_m0.5_e-1_nth24_offset.json, p_s2_m0.5_e-1_nth32.json, p_s2_m0.5_e-1_nth48.json, p_s2_m0.5_e-1_nth64.json, p_s2_m1.5_e-1_nth48.json, p_s4_m0.5_e-1_nth24.json, p_s4_m0.5_e-1_nth32.json, p_s4_m0.5_e-1_nth48.json
