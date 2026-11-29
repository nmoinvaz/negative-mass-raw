# I410-win: where G's ET edge leaves p*ₕ, on #286's 0.001 grid of B (#410)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285`. Code: `notes/wormhole_evolution/settled_mass_prompt_edge.py` (#395)
and `settled_mass_b.py` (#266), both unchanged on main (worktree `C:\Users\nathan\Source\negative-mass-i410` at origin/main). Issue:
https://github.com/nmoinvaz/negative-mass/issues/410.

## Method (coordinator, 2026-11-29, before the runs)

- Cells (B, h): h = 0.005 at B = 0.156, 0.157, 0.158, 0.159 (between #395's 0.155 and 0.16); h = 0.01 at B = 0.161, 0.162 (between
  0.16 and #395's 0.1625).
- Each cell, as #395's refinement at B = 0.1625 (`I395-mac/run_refine.sh`):
  1. `settled_mass_b.py stallscan --h=<h> --B=<B> --out=<raw>\stallscan\B<B>_h<h>`: p*ₕ by #266's stall scan, hi − lo ≤ 1e-12;
  2. `settled_mass_prompt_edge.py edge --raw=<raw> --B=<B> --h=<h>`: the ladder below p*ₕ, the bracket and the bisection of the ET
     edge to 1e-10 (the driver reads p*ₕ from this folder's `stallscan\`);
  3. `gain --center=ps`, `gain --center=edge`, `second --center=edge`.
- Lanes (`run_lane.ps1 -Lane L`, one process each, below-normal priority): 0 = h 0.005, B 0.156, 0.157; 1 = h 0.005, B 0.158, 0.159;
  2 = h 0.01, B 0.161, 0.162. Peak memory per process about 4.8 GB at h = 0.005 and 1.7 GB at h = 0.01 (#382's X = 30 points), so about
  11 GB for the three. A failed step stops its lane (rc ≠ 0), which is the stop condition. No pilot: the commands and the code are #395's,
  run there at B = 0.1625 at both h.

## Criteria (declared now; the analysis is the coordinator's)

- RUNS: every stall scan hi − lo ≤ 1e-12 with no stop; every edge status ok with bracket width ≤ 2e-9 · p*ₕ; the gains and the second-run
  starts read.
- #410's acceptance, read with `settled_mass_prompt_edge.py table` and `report` over this folder together with #395's cells: at each h,
  the B interval of width 0.001 in which the edge first leaves p*ₕ by more than 2 × its bracket width (e < −2w), against #286's last stall
  B at that h (0.160 at h = 0.01, 0.156 at h = 0.005, `I286-win`). They coincide (the same interval, or the edge leaves within 0.001 of
  the stall end), or the offset is reported. The gains at p*ₕ classify each cell stall or prompt by #286's bands; a cell whose gain class
  and edge disagree (stall with the edge detached, or prompt with it at p*ₕ) is reported by name.

## Amendment A1 (coordinator, 2026-11-29, after attempt 1)

Attempt 1 stopped at each lane's first edge step: `ModuleNotFoundError: No module named 'resource'` (the reader's peak-memory call,
POSIX only). The three first stall scans finished (rc 0, hi − lo 5.8e-13) and are kept. Fix on main 68a321d:
`settled_mass_prompt_edge.py` installs #285's Windows stub (`settled_mass_b_x40.win_resource`, as `settled_mass_prompt_wide.py` does)
before a run. `run_lane.ps1` now skips a stall scan whose `stallscan_h<h>.json` exists. Nothing else changes; the criteria stand.

## Run history

Code: `settled_mass_b.py` and `settled_mass_prompt_edge.py` on main (worktree `C:\Users\nathan\Source\negative-mass-i410`, detached): attempt 1
at e7a9b55, attempt 2 at 68a321d (the Windows `resource` stub of amendment A1); Python 3.14.10, numba 0.68.1, numpy 2.5.4. `run_lane.ps1`
(attempt 2: raw 700b5443, which skips a finished stall scan) and `keepawake.ps1` are the coordinator's; `memsample.ps1` is mine (every 10 s
the free memory and each python process whose command line holds `settled_mass_`: pid, parent pid, working set and peak, into `memlog.csv`; it
only reports). Each lane is one process at a time at below-normal priority, alone on the laptop.

- **Attempt 1** launched 2026-11-29 02:07:13 through WMI with `conhost.exe --headless` (`run_lane.ps1 -Lane 0, 1, 2`, conhost pids 14092,
  15552, 8044, their powershells 25200, 21912, 23212; one keep-awake per lane, started 02:07:19; `memsample.ps1`), 21.8 GiB free. All three
  stall scans finished (rc 0) and the first edge step of each lane failed (rc 1) with `ModuleNotFoundError: No module named 'resource'`
  (`settled_mass_prompt_late.py` line 238, `maxrss_mb()`): lane 2 at 02:07:57, lane 1 at 02:09:20, lane 0 at 02:10:45. The lanes stopped by
  design (`lane<L>_done` held `failed`) and the keep-awakes ended 02:08:19, 02:09:49 and 02:10:50. Reported on #410 (comment 7254282153) and to
  the coordinator before the relaunch (raw 78e64747). The failed steps' logs `logs\edge_B0.156_h0.005.log`, `edge_B0.158_h0.005.log` and
  `edge_B0.161_h0.01.log` (each with its `.err`) are kept; nothing was deleted or overwritten.
- **Attempt 2** launched 02:13:46 after A1: `lane<L>_done` moved with `Move-Item` to `lane<L>_done.attempt1` (kept), the worktree checked out
  at 68a321d, then the same launch as attempt 1 (conhost pids 20260, 8572, 23688, their powershells 5476, 5008, 24912; keep-awakes started
  02:13:53; a new `memsample.ps1`, whose samples continue `memlog.csv` after a 3 min gap between the attempts), 22.2 GiB free. Each lane's
  first stall scan was logged `skipped`; its edge step ran again to `logs\edge_*.2.log`. Lane 2 finished 02:21:07, lane 0 at 02:35:04,
  lane 1 at 02:39:14 (the `lane<L>_done` files, each `done`); the keep-awakes ended 02:21:23, 02:35:23 and 02:39:23. 25 min 28 s from the
  relaunch to the last lane, 32 min 1 s from the first launch. All `queue_lane<L>.log` lines are present (a start and an rc line per step,
  and the three `skipped` lines) and `queue.log` holds all six keep-awake starts and ends. The `.err` files of attempt 2's steps are empty;
  the only non-empty `.err` are the three failed edge steps of attempt 1.

Steps, per cell in the order each lane ran them. Every step is rc 0 except attempt 1's three edge steps (rc 1); wall is the queue log's
start to rc time:

| cell (B, h) | lane | stall scan | edge | gain at p*ₕ | gain at edge | second at edge |
|---|---|---|---|---|---|---|
| 0.156, 0.005 | 0 | 191 s (attempt 1; skipped in 2) | attempt 1: rc 1, 21 s; attempt 2: 389 s (6.5 min) | 20 s | 21 s | 82 s |
| 0.157, 0.005 | 0 | 106 s | 557 s (9.3 min) | 13 s | 7 s | 83 s |
| 0.158, 0.005 | 1 | 104 s (attempt 1; skipped in 2) | attempt 1: rc 1, 23 s; attempt 2: 636 s (10.6 min) | 12 s | 7 s | 83 s |
| 0.159, 0.005 | 1 | 101 s | 601 s (10.0 min) | 10 s | 6 s | 72 s |
| 0.161, 0.01 | 2 | 36 s (attempt 1; skipped in 2) | attempt 1: rc 1, 8 s; attempt 2: 175 s (2.9 min) | 4 s | 4 s | 23 s |
| 0.162, 0.01 | 2 | 30 s | 174 s (2.9 min) | 5 s | 3 s | 23 s |

The p*ₕ of each cell, from its `logs\stallscan_*.log`:


| B | h | lane | p*ₕ | stall scan hi − lo | stopped |
|---|---|---|---|---|---|
| 0.156 | 0.005 | 0 | 3.8803986815e-02 | 5.8e-13 | None |
| 0.157 | 0.005 | 0 | 3.9362560609e-02 | 5.8e-13 | None |
| 0.158 | 0.005 | 1 | 3.9937934610e-02 | 5.8e-13 | None |
| 0.159 | 0.005 | 1 | 4.0503688711e-02 | 5.8e-13 | None |
| 0.161 | 0.01 | 2 | 4.1701033881e-02 | 5.8e-13 | None |
| 0.162 | 0.01 | 2 | 4.2250437429e-02 | 5.8e-13 | None |

The edge lines (the last line of each cell's attempt 2 `edge_*.log`, `edge_*.2.log` where attempt 1 failed):

```
edge B 0.156 h 0.005: bracket [0.038803986737203255, 0.038803986815328255] width 7.81e-11, ends RC | ET, e = -1.006662e-09 (ET end +0.000000e+00, non-ET end -2.013324e-09), ladder monotone True, 8 bisection steps
edge B 0.157 h 0.005: bracket [0.039357268322152944, 0.03935726838221544] width 6.01e-11, ends RC | ET, e = -1.344490e-04 (ET end -1.344482e-04, non-ET end -1.344498e-04), ladder monotone True, 17 bisection steps
edge B 0.158 h 0.005: bracket [0.039915229835137116, 0.03991522988846001] width 5.33e-11, ends RC | ET, e = -5.685008e-04 (ET end -5.685001e-04, non-ET end -5.685015e-04), ladder monotone True, 19 bisection steps
edge B 0.159 h 0.005: bracket [0.04047788030241929, 0.040477880356497555] width 5.41e-11, ends RC | ET, e = -6.371860e-04 (ET end -6.371853e-04, non-ET end -6.371866e-04), ladder monotone True, 19 bisection steps
edge B 0.161 h 0.01: bracket [0.04163250645046995, 0.04163250653000836] width 7.95e-11, ends RC | ET, e = -1.643302e-03 (ET end -1.643301e-03, non-ET end -1.643303e-03), ladder monotone True, 19 bisection steps
edge B 0.162 h 0.01: bracket [0.04220922697453664, 0.042209227030947066] width 5.64e-11, ends RC | ET, e = -9.753846e-04 (ET end -9.753839e-04, non-ET end -9.753853e-04), ladder monotone True, 19 bisection steps
```

The `status` of every `edge\B<B>_h<h>.json` is `ok`. The RUNS bar, bracket width ≤ 2e-9 · p*ₕ, read from those files (width / p*ₕ): B 0.156
2.0133e-09 (above the bar), B 0.157 1.5259e-09, B 0.158 1.3351e-09, B 0.159 1.3351e-09, B 0.161 1.9073e-09, B 0.162 1.3351e-09. B 0.156's
width, 7.8125e-11, is above 2e-9 · p*ₕ = 7.7608e-11; I changed nothing for it. The stall scans' hi − lo are all 5.8e-13 with no stop.

- **Memory** (report only; nothing was stopped): the largest peak working set of a worker (the max `PeakWorkingSet64` over samples every
  10 s; a step shorter than 10 s may go unsampled) was 5.55 GiB for an edge step at h = 0.005 (second at edge 5.53 GiB), 1.49 GiB at
  h = 0.01 (second 1.48 GiB), and at most 0.15 GiB for a stall scan or a gain. The README's expectation was about 4.8 GB at h = 0.005 and
  1.7 GB at h = 0.01. Attempt 1's failed edge steps sampled 5.53, 1.24 and 0.09 GiB before they ended. The sum of the run's working sets
  reached 10.96 GiB (02:15:45, two h = 0.005 edge steps and the h = 0.01 edge step together; the README's about 11 GB) and free memory was
  lowest at that sample, 11.25 GiB (22.2 GiB at most; 171 samples, 02:07:20 to 02:39:07). The whole folder is 13 MB (no npz over 20 MB).
