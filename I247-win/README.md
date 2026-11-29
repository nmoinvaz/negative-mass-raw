# I247-win: #41's settled mass of family S at D = 4 past #41's limit, K = 28 and dxp = 18 (#247 part 1)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing). Code: `notes/wormhole_evolution/settled_mass_s_long.py`
on `wip/i247-s-long` 3a5d083 (coordinator), worktree `C:\Users\nathan\Source\negative-mass-i247`. Issue:
https://github.com/nmoinvaz/negative-mass/issues/247. Part 2 of the issue (the event horizon) is not in this folder.

## Method (coordinator, 2026-11-29, before the runs)

- #41's `settled_mass.py` with `CRIT` K = 28 (e^{−f} to F1·2²⁸ = 4.0e8, as #246 at D = 5, 6) and dxp = 18 (#286's value); nothing
  else changes. p*ₕ is #41's (`I41-rpi5/runs/pstar_h<h>.json`), δ = 1e-8.
- `run.ps1`: `planted` (#41's exact Schwarzschild, K = 28, at h = 0.02, 0.01, 0.005, 0.0025), then `job` at the four h, then `analyze`.
- Mac pilot: the h = 0.02 job took 9 s (213 MB), status `limit`, 29 levels, e^{−f} to 4.0e8, x⁺ to 23.2. The planted case at h = 0.02
  took 1.7 s: max |M − 0.3| 1.26e-4, status `limit`. By h⁻² per halving, expect about 3 GB and minutes at h = 0.005, and about
  13 GB and 10 to 20 min at 0.0025.

## Criteria (declared now)

- LIM: every chain ends with status `limit`, with x⁺ − x⁺_f ≥ 15.
- PL (the issue's first line): the plateau mean over x⁺ − x⁺_f ∈ [5, 15] at K = 28 is within 1e-5 of #41's K = 20 plateau (over
  [5, end] of #41's run) at each of the four h.
- PT: the planted Schwarzschild at K = 28 reaches the limit, with max |M − 0.3| ≤ 1e-4 (#41's bar) at h = 0.0025. The errors at all
  four h are printed.
- Mutation `pl_shift` (K = 28 plateau + 2e-5): PL fails. `analyze` exits 1 when a check fails.

## Commands (laptop)

`git -C C:\Users\nathan\Source\negative-mass fetch -q origin`, then `git -C C:\Users\nathan\Source\negative-mass worktree add --detach
C:\Users\nathan\Source\negative-mass-i247 origin/wip/i247-s-long`. Start `run.ps1` and `keepawake.ps1 -QueuePid <its pid>` through WMI with
`conhost.exe --headless`, as for I299-win. `run_done` is `done` or `failed`; `analyze`'s rc is in `queue.log`. Then run
`analyze --mutate=pl_shift` once by hand into `logs\analyze_pl_shift.log`.

## Run history

Code: `settled_mass_s_long.py` of `wip/i247-s-long` 3a5d083 (detached worktree `C:\Users\nathan\Source\negative-mass-i247`), unchanged;
Python 3.14.10, numba 0.68.1, numpy 2.5.4. `run.ps1` and `keepawake.ps1` are the coordinator's; `memsample.ps1` is mine (every 30 s the
free memory and the run's python processes' working sets into `memlog.csv`; it only reports).

- **Launch** 2026-11-28 20:53:31 through WMI with `conhost.exe --headless` (`run.ps1`, conhost pid 11336; `keepawake.ps1`, conhost pid
  20296, `-QueuePid 11336`; `memsample.ps1`, conhost pid 23820), alone on the laptop at below-normal priority; 23.1 GiB free (31.8 GiB in all).
- **Steps** (`queue.log`; all `.err` files empty; `run_done` holds `done`; `keep-awake end` at 20:56:01):

  | step | started | ended | rc | peak working set (`maxrss_MB`) | status, F_end |
  |---|---|---|---|---|---|
  | `planted` | 20:53:31 | 20:54:03 | 0 | not recorded | limit at all four h, e_M at h = 0.0025 2.03e-06 |
  | `job_h0.02` | 20:54:03 | 20:54:06 | 0 | 179.8 MB | limit, 3.993e+08 |
  | `job_h0.01` | 20:54:06 | 20:54:13 | 0 | 261.9 MB | limit, 4.026e+08 |
  | `job_h0.005` | 20:54:13 | 20:54:34 | 0 | 671.6 MB | limit, 4.009e+08 |
  | `job_h0.0025` | 20:54:34 | 20:55:56 | 0 | 2303.0 MB | limit, 4.017e+08 |
  | `analyze` | 20:55:56 | 20:55:56 | 1 | | `[FAIL] PL and LIM`, `[pass] PT` |

  `analyze` rc 1 is a declared check failing, by `run.ps1`'s design; the queue ended `done` (2 min 25 s from launch to analyze's end).
  `logs/analyze.log` prints, at h = 0.02, 0.01, 0.005, 0.0025: x⁺ − x⁺_f at the end 12.74, 12.74, 12.74, 12.75 (LIM asks for ≥ 15), the
  K = 28 plateau minus #41's K = 20 plateau −5.84e-05, −5.82e-05, −5.69e-05, −5.69e-05 (PL asks for within 1e-5), and the failed list
  `PL h0.02, PL h0.01, PL h0.005, PL h0.0025` (the one check combines PL and LIM in `ok`). PT passes at all four h.
- **Memory** (`memlog.csv`, 5 samples, 20:53:31 to 20:55:32): the README expected about 3 GB at h = 0.005 and about 13 GB at h = 0.0025; the
  jobs peak at 0.67 GB and 2.3 GB. The run's working sets summed to 2.13 GiB at most (peak sum 2.25 GiB); free memory stayed at or above
  20.95 GiB; 23.1 GiB free afterwards.
- **Mutation** `pl_shift`, run once by hand from the worktree's `notes\wormhole_evolution` at 20:57:00 into `logs/analyze_pl_shift.log`
  (`.err` empty; exit status 1, written to `logs/analyze_pl_shift.rc`):
  `settled_mass_s_long.py analyze --raw=<this folder> --raw41=<I41-rpi5> --mutate=pl_shift`. It exits 1 with the same four PL entries. The
  shift moves the differences by +2e-5 to −3.84e-05, −3.82e-05, −3.69e-05, −3.69e-05, still outside 1e-5. Because the unmutated `analyze` already
  exits 1 here, the mutation's exit status does not by itself show that PL can fail; it fires on this data without a clean-run contrast.
