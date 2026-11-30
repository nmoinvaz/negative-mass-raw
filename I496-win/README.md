# I496-win: #365's independent ghost solver on the boxes holding #350's ℓ = 1 zeros and #36's ℓ = 2 pair, D = 4 (#496)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/496. Code: main e9da5fe or later,
unchanged (`notes/wormhole_next/ghost_indep_search.py`, #365), worktree `C:\Users\nathan\Source\negative-mass-i496`. Background: choptuik-large-d's
`hp/data/lowD_states/lowDn_D4.0000_M64.npz` read only (sha256 5f4258062b27…, equal on the Mac and the laptop). Kit by the coordinator; the
coordinator does the analysis.

## What runs

| lane | find | then |
|---|---|---|
| 0 | ℓ = 1, Re −0.8 … 0.1, Im 0.9118 … 1.9 (`D4_l1_box1`) | `k7` on each zero inside (`k7_after_find.py`) |
| 1 | ℓ = 1, Re −3.0 … −1.9, Im −0.9118 … 0.9118 (`D4_l1_box2`) | the same |
| 2 | ℓ = 2, Re −2.0 … −1.2, Im −0.9118 … 0.9118 (`D4_l2_box3`) | the same |

On the Mac #365's ℓ = 2 find in a smaller box took 57 min (322 evaluations); these boxes are larger. Estimate 2 to 8 h per lane; cap 12 h per step.

## Criteria (declared by the coordinator before the runs, 2026-11-30; #496's acceptance)

- Z1 (box 1): a zero at −0.371265760050 + 1.414697757800 i to 1e-6 with K7 spread ≤ 1e-7, and no zero with a larger real part in the box.
- Z2 (box 2): a zero at −2.398026579562 + 0.445420020347 i to 1e-6 with K7 spread ≤ 1e-7.
- Z3 (box 3): count 0 at kf 63 (agrees with #350), or a zero with K7 spread ≤ 1e-7 (then #350 missed it; reported, not a failure).
- RUNS: every find ends (`ev = done`) with no unresolved cell; every step rc 0.
The targets are #350's table values, so none of this is blind. The runner reports numbers only.

## Run history

Runner negative-mass-win-i496-me. Code: worktree `negative-mass-i496`, detached at main a6b92f3 (`ghost_indep_search.py` unchanged since e9da5fe). Background sha256 5f4258062b27f2e55a8e37790dd9c1b7e20c1350826619b517d7784229522e1b (equals the Mac's).

Launch 2026-11-30 06:56:59 local time (WMI `Win32_Process.Create` of `conhost.exe --headless cmd.exe /c laneN.cmd`; each `.cmd` holds the quoted `run_lane.ps1 -Lane N` line). Pids:

| lane | conhost | lane powershell | keepawake |
|---|---|---|---|
| 0 | 26056 | 25200 | 19872 |
| 1 | 25052 | 19000 | 22028 |
| 2 | 7268 | 26128 | 25984 |

`memsample.ps1` pid 20136. First steps started 06:57:00 (find pids 14440, 8560, 16656 for lanes 0, 1, 2). First find lines: box 1 `1 poles inside`, box 2 `0 poles inside`, box 3 `0 poles inside`.

## Amendment A1 (2026-11-30 20:25 UTC, before any box-2 result)

Lane 1's box has its top and bottom edges on Im = ±0.9118 = ±ω/2. After 1076 evaluations (6.6 h of its 12 h cap remain) it
had finished no cell: it is refining the top edge near Re −2.63 in steps of 4e-4 μ, where the phase of ln det turns by about 6500 rad per
unit Re. Lane 3 runs the same search on Re −3.0 … −1.9, |Im| ≤ 0.85, which still holds #350's target (Im 0.445), then k7. Z2 is read
from whichever of lanes 1 and 3 finishes; if both do, both are reported. The criteria are unchanged.

Lane 3 (amendment A1), launched 2026-11-30 12:20:28 local time the same way (a `lane3.cmd`, WMI, `conhost.exe --headless`): conhost 7444, lane powershell 17560, keepawake 25780; find pid 21384, started 12:20:29. First find line: `find D 4 l 1 kf 63 rect [-3.0, -1.9, -0.85, 0.85]: 0 poles inside`. `memsample.ps1` (pid 20136, launched with the three lanes) waits only for `lane0_done`, `lane1_done` and `lane2_done`, so it stops when lane 1 ends, even if lane 3 still runs; I did not change it.

Lanes 0 and 2 ended earlier: lane 0 find 06:57:00 to 09:06:54 rc 0, k7 09:06:54 to 10:06:31 rc 0; lane 2 find 06:57:00 to 07:36:17 rc 0, k7 07:36:17 (no zero inside) rc 0.
