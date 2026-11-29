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

## Amendment A1 (coordinator, 2026-11-29, after the K = 28 run of record and before any K = 34 run)

The K = 28 record (above, 718ee15e) failed PL and LIM as declared, both for reasons of the check's design, not the physics:
- **LIM:** K = 28 reaches its e^{−f} limit at x⁺ − x⁺_f = 12.74 to 12.75. My bar (≥ 15) assumed the limit lay past 15, wrongly.
- **PL:** it compared the mean over [5, 12.75] with #41's over [5, 9.45]. M still falls between v = 5 and 8, so the longer window's mean
  is lower by 5.7e-5 to 5.8e-5. On #41's own window the two agree to 4e-8 (h = 0.005) and 5e-8 (h = 0.0025). That reading is post hoc.
- PL and LIM were one flag, so the record's mutation could not show PL failing alone (the runner's note). A1 gives every check its
  own line.

A1 (`settled_mass_s_long.py` 136aa4e, `analyze_a1`): K = 34 (e^{−f} to 2.6e10). The Mac pilot at h = 0.02 reached x⁺ − x⁺_f = 15.24, status
`limit`, 176 MB, and the K = 34 series equals the Mac's K = 28 series bit for bit on K = 28's columns. The planted case at K = 34,
h = 0.02, reached the limit with e_M 1.44e-4. Runs into `runs_K34\h<h>` and `planted_K34.json` (`run_a1.ps1`). Checks:
- LIM34: each K = 34 chain at its limit with x⁺ − x⁺_f ≥ 15.
- PREF: the K = 34 series equals this folder's K = 28 series (same machine) on K = 28's columns to 1e-12.
- PLc: the mean over [5, 9.45] within 1e-5 of #41's. Post hoc for K = 28; declared here for K = 34.
- FLAT: max |M(v) − M(8)| over v ∈ [8, 15] ≤ 1e-5 at h = 0.005 and 0.0025, printed at all four h. The window's start and the two h
  were chosen after the K = 28 readings: M settles by v ≈ 8, and at h = 0.02 the horizon reading scatters by ±5e-5. The new test is
  the part from v = 12.75 to 15.
- PT34: the planted Schwarzschild at K = 34 reaches the limit, with e_M ≤ 1e-4 at h = 0.0025.
- Mutation `pl_shift` (M + 2e-5 for v > 10): FLAT fails, and LIM34, PREF and PLc do not.

Side note: the Mac's and the laptop's K = 28 series at h = 0.02 differ by up to 9.1e-5, from v = 0 on (8.8e-8 at v = 1). The
cross-machine roundoff of the chain at the coarse h is not small. The note will report it, and h = 0.0025's cross-machine
difference will be read in review.

## A1 run history

Code: `settled_mass_s_long.py` of `wip/i247-s-long` 136aa4e (the same detached worktree, `C:\Users\nathan\Source\negative-mass-i247`, checked out
at 136aa4e), unchanged; Python 3.14.10, numba 0.68.1, numpy 2.5.4. `run_a1.ps1` is the coordinator's.

- **Launch** 2026-11-28 21:01:16 through WMI with `conhost.exe --headless` (`run_a1.ps1`, conhost pid 6376; `keepawake.ps1`, conhost pid
  20344, `-QueuePid 6376`), alone on the laptop at below-normal priority; 23.1 GiB free. No memory sampler this time (the peaks come from each
  job's `maxrss_MB`).
- **Steps** (`queue.log`; all `.err` files empty; `run_a1_done` holds `done`; `keep-awake end` at 21:04:17):

  | step | started | ended | rc | peak working set (`maxrss_MB`) | status, F_end |
  |---|---|---|---|---|---|
  | `a1_planted` | 21:01:17 | 21:01:57 | 0 | not recorded | limit at all four h, e_M at h = 0.0025 2.27e-06 |
  | `a1_job_h0.02` | 21:01:57 | 21:02:00 | 0 | 159.8 MB | limit, 2.541e+10 |
  | `a1_job_h0.01` | 21:02:00 | 21:02:07 | 0 | 262.0 MB | limit, 2.561e+10 |
  | `a1_job_h0.005` | 21:02:07 | 21:02:29 | 0 | 670.8 MB | limit, 2.571e+10 |
  | `a1_job_h0.0025` | 21:02:29 | 21:03:54 | 0 | 2303.7 MB | limit, 2.576e+10 |
  | `a1_analyze` | 21:03:54 | 21:03:55 | 0 | | all five checks `[pass]`, `failed []` |

  2 min 38 s from launch to the end of `analyze_a1`. Free memory afterwards 23.1 GiB. `logs/a1_analyze.log` prints, at h = 0.02, 0.01, 0.005, 0.0025:
  v end 15.24, 15.24, 15.25, 15.25 (LIM34 asks for ≥ 15); PREF max diff 0.0e+00 at all four; PLc (K = 34 minus #41) −4.60e-06,
  −1.11e-06, +4.46e-08, −5.26e-08; FLAT max |M(v) − M(8)| over [8, 15] 1.39e-04, 3.16e-05, 7.86e-06, 3.84e-06 (the bar applies at h = 0.005
  and 0.0025); PT34 e_M 1.44e-04, 3.46e-05, 8.90e-06, 2.27e-06.
- **Mutation** `pl_shift`, run once by hand from the worktree's `notes\wormhole_evolution` at 21:04:15 into `logs/a1_analyze_pl_shift.log`
  (`.err` empty; exit status 1, written to `logs/a1_analyze_pl_shift.rc`): `settled_mass_s_long.py analyze_a1 --raw=<this folder>
  --raw41=<I41-rpi5> --mutate=pl_shift`. FLAT fails (`h 0.02 ok, h 0.01 ok, h 0.005 no, h 0.0025 no`; the values 1.59e-04, 5.16e-05, 2.50e-05,
  1.95e-05), and LIM34, PREF, PLc and PT34 pass; `failed ['FLAT']`. Against the clean `analyze_a1` (exit 0), this check fires.
