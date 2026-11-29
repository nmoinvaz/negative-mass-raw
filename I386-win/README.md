# I386-win: #381's prompt-branch reader on squares X = 60 and 100 (#386)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing). Code: `notes/wormhole_evolution/settled_mass_prompt_wide.py`
on `wip/i386-prompt-wide` 1290dba (coordinator; it carries #381's `settled_mass_prompt_late.py` unchanged, not yet reviewed), worktree
`C:\Users\nathan\Source\negative-mass-i386`. Issue: https://github.com/nmoinvaz/negative-mass/issues/386.

## Method (coordinator, 2026-11-29, before the runs of record)

- `runs`: for B = 0.175, 0.2, sides m, p (p*ₕ ∓ 1e-8, #266's p*ₕ at h = 0.02 from `I287-win`) and X = 30, 60, 100 at h = 0.02,
  #381's `run_cmd`. Then the planted Schwarzschild (`planted_cmd schw`) at X = 100. One process.
- `analyze`: reads the stored runs only.
- Mac pilot, the hardest case (B = 0.2, m, X = 100): 40 s, about 1 GB. Class ET with one stretch (3.68, 4.76); the curve ends at the top
  edge at x⁺ = 11.36 with r₋ = +0.707; no dead cell. This is the one record-like result seen before this README.

## Criteria (declared now)

- RUN: every member run finishes with no dead cell.
- OV: on the common square (x⁺, x⁻ ≤ 29), the X = 60 and 100 crossings sit at the same positions as X = 30's, with r₋ equal to 1e-12.
- PL: the planted Schwarzschild at X = 100 is LT.
- Reported: the class per run, the stretches, where and how the r₊ = 0 curve ends, and r₋ there.
- Mutation `ov_shift` (X = 60's r₋ on the common square + 1e-9): OV fails. Run once by hand after the record.

## Run history

Code: `settled_mass_prompt_wide.py` of `wip/i386-prompt-wide` 1290dba (detached worktree `C:\Users\nathan\Source\negative-mass-i386`),
unchanged, with #381's `settled_mass_prompt_late.py` as it is there; Python 3.14.10, numba 0.68.1, numpy 2.5.4. `run.ps1` and
`keepawake.ps1` are the coordinator's; `memsample.ps1` is mine (every 30 s the free memory and the run's python processes' working sets into
`memlog.csv`; it only reports).

- **Launch** 2026-11-28 21:12:30 through WMI with `conhost.exe --headless` (`run.ps1`, conhost pid 22924; `keepawake.ps1`, conhost pid
  10864, `-QueuePid 22924`; `memsample.ps1`, conhost pid 19304), alone on the laptop at below-normal priority; 23.1 GiB free (31.8 GiB in all).
- **Steps** (`queue.log`; both `.err` files empty; `run_done` holds `done`; `keep-awake end` at 21:14:01):

  | step | started | ended | rc |
  |---|---|---|---|
  | `runs` (12 member runs, then the planted case) | 21:12:31 | 21:13:58 (87 s) | 0 |
  | `analyze` | 21:13:58 | 21:13:59 (1 s) | 0 |

  1 min 28 s from launch to the end of `analyze`. `logs/analyze.log` ends `failed []` with 9 `[pass]` lines (8 OV, 1 PL) and every member run's
  dead count 0.
- **Memory**: `runs` is one process, so each `run.json` carries its peak so far (`maxrss_MB`, the process's peak working set through the Windows
  stub): 494.8 MB after the first run (X = 30), 1533.1 MB after the first X = 60 run, and 3992.2 to 3992.9 MB from the first X = 100 run on, the
  same for all later runs and the planted case. So the step's peak is 3993 MB (the README's pilot expected about 1 GB). `memlog.csv` (3
  samples, 21:12:31 to 21:13:31): working sets up to 3.68 GiB, free memory at least 19.63 GiB; 23.1 GiB free afterwards.
- **Mutation** `ov_shift`, run once by hand from the worktree's `notes\wormhole_evolution` at 21:14:10 into `logs/analyze_ov_shift.log`
  (`.err` empty; exit status 1, written to `logs/analyze_ov_shift.rc`): `settled_mass_prompt_wide.py analyze --raw=<this folder>
  --mutate=ov_shift`. OV fails at X = 60 in all four (B, side) cases (max |r₋ difference| 1.0e-09, same positions), passes at X = 100 (0.0e+00),
  and PL passes; `failed ['OV B0.175mX60', 'OV B0.175pX60', 'OV B0.2mX60', 'OV B0.2pX60']`. The clean `analyze` exits 0, so this check fires.
