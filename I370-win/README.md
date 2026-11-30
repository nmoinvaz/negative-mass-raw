# I370-win: the compact phantom star at alpha_0 = 1.30: polar scans at l = 4, 5, 6 and at l = 2, 3 with the step quartered (#370, #369)

Machine: surface-laptop-4 (Windows, 4 cores). Issues: https://github.com/nmoinvaz/negative-mass/issues/370 and /369. Code: main bf3ec1a or
later (#6's `phase2/nonradial/compact_polar.py`; bf3ec1a adds grids for l = 4, 5, 6, nothing else), worktree
`C:\Users\nathan\Source\negative-mass-i370`. Stars: #6's snapshots (`I6-mac/stars/snap`, read only), the T10 background (BVP tolerance 1e-10)
as in #6. Kit by the coordinator; the coordinator does the analysis.

## What runs

| lane | steps |
|---|---|
| 0 | `scan a1.30 2 --grid=g397.csv --tag=g397`; then l = 6: `scan`, `conv`, `kappa` |
| 1 | `scan a1.30 3 --grid=g397.csv --tag=g397`; then l = 4 and l = 5: `scan`, `conv`, `kappa`; then the mutations `scan a1.30 4 --mutate=jump` and `--mutate=gmax` on the stored l = 4 scan (no new points) |

`g397.csv`: 397 points log-spaced on [1e-3, 300] (numpy `logspace`), which holds #6's 100-point grid (every 4th point) and the 199-point grid
(every 2nd) bit for bit. Each lane runs two worker processes (`NPROC=2`). On the Mac one point took 2 s at gamma = 1 and 65 s at gamma = 137
(l = 6); #6's 100-point scans took 24 to 34 min at l = 2, 3 on the Mac. Estimate about 5 h per lane on the laptop; cap 8 h per step.

## Criteria (declared by the coordinator before the runs, 2026-11-30)

#370, at l = 4, 5 and 6 (#6's criteria):
- S1: 100 points; the scan reaches at least 1.25 times the point-mass rate gamma_PM (`REACH`); max |d ln|D|| between neighbours <= 1.0 (`JUMP`).
  The sign changes of D and whether each is root-like (a growing mode) are the answer, reported.
- CONV: the same-r_m spread of D over #6's variants <= 1e-3 at each l (`CONV_SPREAD`).
- KAPPA: kappa_eff - kappa_c table at each l, reported (as #6).
- Mutations: `--mutate=jump` makes JUMP fail and `--mutate=gmax` makes REACH fail (on the stored l = 4 scan).
#369, at l = 2 and 3 (computed by the coordinator from the stored scan with compact_polar.py's own `analyze`):
- LEV: equal sign counts at the 199- and 397-point levels (the 100-point level reported too).
- REP: the 100-point subsample against #6's stored scan (`I6-mac/data/scan_a1.30_l<l>.csv`): |D relative difference| <= 1e-6 (`CTRL_D`) at every
  point (another machine; reported if not met).
- PLP: a planted pair of roots, separated in ln gamma by 2.5 steps of the 397-point grid, multiplied into the stored D at three places:
  two sign changes found at the 397-point level at each place; the 100-point level reported.
The runner reports numbers only.

## Run history

Machine note: Windows reports 8 logical processors; the four workers (two lanes of `NPROC=2`) are the only load of ours. No other
python process ran at launch; free memory 22.0 GiB.

### Attempt 1 (failed at launch, no data)

- Code: worktree `negative-mass-i370` at main bf3ec1a. Launch 2026-11-30T03:05:32 through WMI (`conhost.exe --headless powershell.exe -File
  run_lane.ps1 -Lane L`): lane 0 conhost pid 19960, lane 1 conhost pid 5776, `memsample.ps1` pid 22532. `keepawake.ps1` did not start
  (the lanes' powershell processes had already exited when the launcher looked for them).
- Lane 0 `scan_l2_g397` and lane 1 `scan_l3_g397` ended rc 1 at 03:05:34, within a second: `compact_polar.py:42` imports `phantom_follow`,
  whose line 21 `import resource` raises `ModuleNotFoundError` on Windows. Each lane wrote `lane<L>_done` ("failed at ..."), and the sampler
  exited. Kit and code untouched.
- Coordinator's decision: option (a), main d47243b (`phantom_follow` imports `resource` only where it exists; `rss_mb()` returns nan on
  Windows).
- Files of the attempt kept in `logs/attempt1/` (step logs and `.err`, `queue_lane0.log`, `queue_lane1.log`, `lane0_done`, `lane1_done`,
  `memlog.csv`, `launch370.out`).

### Attempt 2 (failed at launch, no data)

- Code: worktree `negative-mass-i370` at main d47243b. Launch 2026-11-30T03:07:39 as in attempt 1: lane 0 conhost pid 16704, lane 1 conhost
  pid 2740, `memsample.ps1` pid 25976. `keepawake.ps1` did not start again (the lanes' powershell processes had exited before the launcher
  looked).
- `import resource` now passes. Lane 0 `scan_l2_g397` and lane 1 `scan_l3_g397` ended rc 1 at 03:07:41 at `compact_polar.py:362`,
  `np.loadtxt(a.grid, ...)`: `ValueError: could not convert string 'np.float64(0.001)' to float64 at row 0, column 1`. The kit's `g397.csv` holds
  every gamma as the text `np.float64(<repr>)` (397 of 397 lines), not as a number.
- Read-only check (`check_g397.py` in this folder, my file, not the kit): with the wrapper stripped in memory the 397 values equal
  `np.logspace(-3, np.log10(300), 397)` bit for bit; every 4th value equals `np.logspace(-3, np.log10(300), 100)` and #6's stored grid
  (`I6-mac/data/scan_a1.30_l2.csv`), and every 2nd equals `np.logspace(-3, np.log10(300), 199)`. Only the text format is wrong. Kit and code
  untouched.
- Files of the attempt kept in `logs/attempt2/` (same list as attempt 1, `launch370b.out`).

### Attempt 3 (the run)

- Code: worktree `negative-mass-i370` at main d47243b. Kit: `I370-win` at b10179c9 (`g397.csv` rewritten as plain floats by the coordinator;
  the run_lane.ps1, keepawake.ps1 and memsample.ps1 are the 7e0d4d5a ones). Attempt 2's `lane*_done` and `memlog.csv` were moved to
  `logs/attempt2/` before the launch.
- Launch 2026-11-30T03:09:55 through WMI (`conhost.exe --headless powershell.exe -File run_lane.ps1 -Lane L`):

| lane | conhost pid | lane powershell pid | keepawake pid |
|---|---|---|---|
| 0 | 24960 | 19504 | 26412 |
| 1 | 20612 | 4936 | 21100 |

  `memsample.ps1` pid 13416. First steps started 03:09:56: `scan_l2_g397` (lane 0, python launcher pid 13172) and `scan_l3_g397` (lane 1,
  python launcher pid 25168).
