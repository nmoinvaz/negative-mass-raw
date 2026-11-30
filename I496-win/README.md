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

Stop of lanes 1 and 3 (coordinator's message, 2026-11-30): at 14:03:20 I ended the find steps of lanes 1 and 3 by PID, the real python first (lane 1: 20052, lane 3: 22736); their venv launchers (8560, 21384) exited on their own, and nothing else was touched. Reason given by the coordinator: in both boxes the determinant sits at the float64 floor. Along the top edges ln|det| is about -200 to -250 and jumps by 2 to 4 between points 1e-4 apart, with the phase jumping by radians, so the argument-principle contour cannot converge. This is #365's own real-axis floor below Re -1.9. The lane script wrote `stopped` into `lane1_done` and `lane3_done`; I then wrote `stopped by the coordinator: determinant at the float64 floor` into both. The partial `zeros/D4_l1_box2*.jsonl` and `*_evals.jsonl` are kept. The k7 steps of lanes 1 and 3 never ran. Keep-awake of lane 1 ended 14:03:45 and of lane 3 14:03:36; lanes 0 and 2 ended 10:06:40 and 07:36:37.

Sampler: `memsample.ps1` waits for `lane0_done`, `lane1_done` and `lane2_done`. It logged to 14:03:20, when both stopped steps ended, so lane 3 was sampled to its end and no gap arose. The coordinator said to leave it as it is.

Tables below are the output of `tables496.py` (this folder; run `python tables496.py .` here), copied from `tables.md`. Memory is the process tree's peak working set, in GiB, from `memlog.csv`; the k7 step's number is by elimination, as the note says. Wall is end minus start of the queue log's lines.

### Steps

| lane | step | start | end | rc | wall | peak working set GiB (max ws GiB) |
|---|---|---|---|---|---|---|
| 0 | find_D4_l1_box1 | 2026-11-30 06:57:00 | 2026-11-30 09:06:54 | 0 | 2:09:54 | 0.42 (0.36) |
| 0 | k7_D4_l1_box1 | 2026-11-30 09:06:54 | 2026-11-30 10:06:31 | 0 | 0:59:37 | 0.43 (0.35) by elimination |
| 1 | find_D4_l1_box2 | 2026-11-30 06:57:00 | 2026-11-30 14:03:20 | -1 | 7:06:20 | 0.35 (0.30) |
| 2 | find_D4_l2_box3 | 2026-11-30 06:57:00 | 2026-11-30 07:36:17 | 0 | 0:39:17 | 0.37 (0.30) |
| 2 | k7_D4_l2_box3 | 2026-11-30 07:36:17 | 2026-11-30 07:36:17 | 0 | 0:00:00 | none sampled |
| 3 | find_D4_l1_box2b | 2026-11-30 12:20:29 | 2026-11-30 14:03:20 | -1 | 1:42:51 | 0.33 (0.30) |

Steps that never started: k7 of lanes 1 and 3 (their finds were stopped). The rc -1 of lanes 1 and 3 is the exit code their step returned after its processes were ended at 14:03:20; there is no `stopped at 12 h` line. "by elimination": the k7 step's own process is not sampled, so its peak is the largest over sampled processes in its window that belong to no other step's tree.

memlog.csv: 2516 rows, 06:57:06 to 14:03:20, minimum free memory 14.19 GiB (whole machine).

### lane*_done

- lane0_done: `done`
- lane1_done: `stopped by the coordinator: determinant at the float64 floor`
- lane2_done: `done`
- lane3_done: `stopped by the coordinator: determinant at the float64 floor`

### Finds

#### D4_l1_box1

log:

```
find D 4 l 1 kf 63 rect [-0.8, 0.1, 0.9118, 1.9]: 1 poles inside
  zero -0.371265760050 +1.414697757800i  (res 3.3e-09, it 3, in-cell True)
zeros: [(np.float64(-0.37126576), np.float64(1.4146977578))] unresolved [] evals 253 max tail 8.5e-18
```

events in `zeros/D4_l1_box1.jsonl`: {'poles': 1, 'cell': 18, 'zero': 1, 'done': 1}

- {"ev": "zero", "re": -0.37126576004998235, "im": 1.4146977578002118, "res": 3.2772399076118294e-09, "it": 3, "inside": true, "t": "2026-11-30 09:06:54"}
- {"ev": "done", "n_zero": 1, "bad": [], "neval": 253, "maxtail": 8.545963494378244e-18, "t": "2026-11-30 09:06:54"}

evaluations in `zeros/D4_l1_box1_evals.jsonl`: 253; ld[0] from 190.79 to 403.55; max tail 8.55e-18; last: mu [-0.321875, 1.4059], ld [301.4078612635013, 1330.296966500753]

#### D4_l1_box2

log:

```
find D 4 l 1 kf 63 rect [-3.0, -1.9, -0.9118, 0.9118]: 0 poles inside
```

events in `zeros/D4_l1_box2.jsonl`: {'poles': 1}


evaluations in `zeros/D4_l1_box2_evals.jsonl`: 1400; ld[0] from -265.02 to -67.01; max tail 6.77e-18; last: mu [-2.4529541015625003, 0.9118], ld [-186.4322940132331, 1386.6757155707269]

#### D4_l1_box2b

log:

```
find D 4 l 1 kf 63 rect [-3.0, -1.9, -0.85, 0.85]: 0 poles inside
```

events in `zeros/D4_l1_box2b.jsonl`: {'poles': 1}


evaluations in `zeros/D4_l1_box2b_evals.jsonl`: 344; ld[0] from -267.15 to -67.21; max tail 6.73e-18; last: mu [-2.8532348632812496, 0.85], ld [-245.0317732497465, 1400.7326215088071]

#### D4_l2_box3

log:

```
find D 4 l 2 kf 63 rect [-2.0, -1.2, -0.9118, 0.9118]: 0 poles inside
zeros: [] unresolved [] evals 96 max tail 6.7e-18
```

events in `zeros/D4_l2_box3.jsonl`: {'poles': 1, 'cell': 1, 'done': 1}

- {"ev": "done", "n_zero": 0, "bad": [], "neval": 96, "maxtail": 6.7207677203096764e-18, "t": "2026-11-30 07:36:17"}

evaluations in `zeros/D4_l2_box3_evals.jsonl`: 96; ld[0] from 557.92 to 746.34; max tail 6.72e-18; last: mu [-2.0, 0.02849375], ld [558.0874788181256, 1313.6604174259169]

### k7

#### k7_D4_l1_box1.log

```
1 zero(s) inside: [(-0.37126576004998235, 1.4146977578002118)]
run: <venv>/Scripts\python.exe ghost_indep_search.py k7 --D=4 --ell=1 --zero -0.37126576004998235 1.4146977578002118 --raw=<raw>
  base         -0.371265760050 +1.414697757800i  tail 7.7e-18  used  (287 s)
  xm0.4        -0.371265760050 +1.414697757800i  tail 7.7e-18  used  (323 s)
  xm0.6        -0.371265760050 +1.414697757800i  tail 7.7e-18  used  (519 s)
  u0=0.3,K80   -0.371265760050 +1.414697757800i  tail 4.0e-07  NOT USED  (284 s)
  K60          -0.371265760050 +1.414697757800i  tail 1.4e-32  used  (452 s)
  x0=1e-7      -0.371265760050 +1.414697757800i  tail 7.7e-18  used  (443 s)
  rtol1e-11    -0.371265760050 +1.414697757800i  tail 7.7e-18  used  (288 s)
  rtol1e-13    -0.371265760050 +1.414697757800i  tail 7.7e-18  used  (454 s)
  kf51         -0.371265759628 +1.414697754285i  tail 2.6e-21  used  (241 s)
  kf57         -0.371265760002 +1.414697757336i  tail 1.7e-19  used  (283 s)
K7 spread over 9 variations: 3.541e-09  (bar 1e-7: resolved)
```

#### k7_D4_l2_box3.log

```
0 zero(s) inside: []
```

