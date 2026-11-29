# I473-win: the tanh shift check's lscale mutation at sigmaR = 16 for m = 3/2 and 5/2 (#473)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/473. Code: `notes/warp/tanh_spectrum.py`
at main 884f570 or later (`--planted_ms`), worktree `C:\Users\nathan\Source\negative-mass-i473`. Kit by the coordinator (`run_lane.ps1`,
`keepawake.ps1`, `memsample.ps1` from #472's kit, one lane).

## What runs (one lane, one process at a time; size of #141's `shift_p340`: `--part=shift --sigmas=16 --p=16:340 --npan=320`)

| step | extra options |
|---|---|
| `shift_p340_m1.5_lscale` | `--planted_ms=1.5 --mutate=lscale` |
| `shift_p340_m2.5_lscale` | `--planted_ms=2.5 --mutate=lscale` |
| `shift_p340_m1.5` | `--planted_ms=1.5` (the unmutated sector) |

#141's `shift_p340` (three sectors) took 2 h 57 min and 12.94 GiB on dh610; the laptop ran #472's p = 200 in 21 min against dh610's
50 min. A mutated step exits 1 by design and the lane goes on; an unmutated step that exits non-zero stops the lane. Cap: 4 h per step.

## Criteria (declared by the coordinator before the runs, 2026-11-29)

- LSC: each mutated step prints `[FAIL] shift` with its sector's worst level error above 1e-9 (at σR = 8 the mutation gave 1.0e-2 and
  8.2e-3 for these m; #141).
- REP: the unmutated m = 3/2 step prints `[PASS] shift`, its `top |mu|` equals #141's (`I141-dh610/shift_p340.log`: 0.6000000000) to the
  10 printed digits, and its worst error is within a factor 10 of #141's 2.9e-15. The issue's "exactly" is read as the printed `top |mu|`:
  the worst error is roundoff and differs between machines (the Mac read 1.2e-14 against dh610's 7.1e-15 for #141's planted check).
  The coordinator reads both from the logs; the runner reports the numbers only.

## Run history

Launch 2026-11-29 07:21:21 (laptop clock), one lane through WMI (`conhost.exe --headless powershell.exe ... run_lane.ps1 -Lane 0`).
Worktree `negative-mass-i473` detached at main 884f570. Lane done 09:09:57 (`lane0_done` = `done`), 1 h 48 min 36 s.

| process | pid |
|---|---|
| conhost (WMI launch) | 22332 |
| lane powershell (`run_lane.ps1`) | 17920 |
| `keepawake.ps1` powershell | 16828 (start 07:21:26, end 09:09:58 in `queue.log`) |
| `memsample.ps1` powershell | 6628 (stopped itself on `lane0_done`) |

| step | python pid (launcher / worker) | start | end | rc | wall | peak working set | lowest free memory | `memlog.csv` samples |
|---|---|---|---|---|---|---|---|---|
| `shift_p340_m1.5_lscale` | 884 / 22064 | 07:21:21 | 07:57:11 | 1 | 2149 s (35 min 49 s) | 12.93 GiB | 8.85 GiB | 212 |
| `shift_p340_m2.5_lscale` | 23776 / 22176 | 07:57:11 | 08:33:45 | 1 | 2193 s (36 min 33 s) | 12.93 GiB | 8.90 GiB | 216 |
| `shift_p340_m1.5` | 2056 / 11060 | 08:33:45 | 09:09:57 | 0 | 2171 s (36 min 11 s) | 12.93 GiB | 3.44 GiB | 214 |

Wall is the `wall` line of each log (the queue log agrees to 1 s). Peak is the largest `peak_GiB` of the step's worker in `memlog.csv` (the logs print
`peak resident memory nan GiB` on Windows). Lowest free memory is the smallest `free_GiB` of the samples inside the step. The three `.err` files are empty.

The lines below are copied from the step logs (`logs/`), not interpreted.

`shift_p340_m1.5_lscale` (rc 1, by design):

```
  s = 1.2, a = 0.5 m = 1.5: top |mu| = 0.6103913137, worst error over levels n <= 4 1.0e-02, max |Re mu|/|mu| 3.1e-16
  [FAIL] shift: p = 340, 320 panels: worst error over the levels 1.0e-02, rho = 0.6103913137, max |Re mu|/|mu| 3.1e-16
```

`shift_p340_m2.5_lscale` (rc 1, by design):

```
  s = 1.2, a = 0.5 m = 2.5: top |mu| = 0.4367434568, worst error over levels n <= 4 8.2e-03, max |Re mu|/|mu| 3.2e-16
  [FAIL] shift: p = 340, 320 panels: worst error over the levels 8.2e-03, rho = 0.4367434568, max |Re mu|/|mu| 3.2e-16
```

`shift_p340_m1.5` (rc 0):

```
  s = 1.2, a = 0.5 m = 1.5: top |mu| = 0.6000000000, worst error over levels n <= 4 4.4e-15, max |Re mu|/|mu| 1.9e-15
  [PASS] shift: p = 340, 320 panels: worst error over the levels 4.4e-15, rho = 0.6000000000, max |Re mu|/|mu| 1.9e-15
```

Unexpected: during step 3 free memory fell to 3.44 GiB (8.85 and 8.90 GiB in steps 1 and 2) while a `rustc` that is not this run's held 4.86 GiB at 08:51. Nothing
was stopped; memory is report only. Claude Code reaped the runner's first background wait on `lane0_done` under memory pressure; the coordinator had it re-armed
after step 3 began. The lane (detached) was not affected.

Files: `queue_lane0.log` (pids and rc per step), `queue.log` (keep-awake start and end), `memlog.csv` (every 10 s), `logs/` (one log and one `.err` per step),
`lane0_done`.
