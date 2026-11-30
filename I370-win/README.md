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

### Attempt 3: results (all 13 steps rc 0)

- Lane 0 finished 2026-11-30T06:18:59 (`kappa_l6` rc=0), lane 1 finished 2026-11-30T06:34:03 (`mut_gmax_l4` rc=0); `lane0_done` and
  `lane1_done` both say `done`. All `logs/*.err` are empty.
- `memlog.csv`: 1203 samples from 03:10:00 to 06:33:54, largest gap between samples 11 s (no standby), smallest free memory 18.41 GiB at
  03:45:40, at most 8 python processes sampled, largest sum of peak working sets 0.53 GiB.
- `queue.log`: both keep-awake processes started 03:10:00 and ended with their lane (06:19:04 and 06:34:04).
- The tables below are `tables.md`, written by `tables370.py` (`python -I -X utf8 tables370.py > tables.md` in this folder).

Generated by `tables370.py` from `queue_lane*.log`, `memlog.csv` and `logs/*.log`; numbers and lines are copied, not interpreted.
Memory columns are the step's own process tree in `memlog.csv` (10 s samples): the largest sum of working sets, the largest sum of per-process peak working sets, and the smallest free memory over the step's samples.

#### Steps

| lane | step | start | end | rc | wall | max working set sum (GiB) | peak working set sum (GiB) | min free (GiB) |
|---|---|---|---|---|---|---|---|---|
| 0 | `scan_l2_g397` | 2026-11-30T03:09:56 | 2026-11-30T05:27:12 | 0 | 2 h 17 min 16 s | 0.24 | 0.26 | 18.41 |
| 0 | `scan_l6` | 2026-11-30T05:27:12 | 2026-11-30T05:49:42 | 0 | 0 h 22 min 30 s | 0.23 | 0.25 | 21.31 |
| 0 | `conv_l6` | 2026-11-30T05:49:42 | 2026-11-30T06:11:53 | 0 | 0 h 22 min 11 s | 0.08 | 0.10 | 21.42 |
| 0 | `kappa_l6` | 2026-11-30T06:11:53 | 2026-11-30T06:18:59 | 0 | 0 h 07 min 06 s | 0.12 | 0.14 | 21.48 |
| 1 | `scan_l3_g397` | 2026-11-30T03:09:56 | 2026-11-30T04:49:34 | 0 | 1 h 39 min 38 s | 0.24 | 0.26 | 18.41 |
| 1 | `scan_l4` | 2026-11-30T04:49:34 | 2026-11-30T05:18:35 | 0 | 0 h 29 min 01 s | 0.23 | 0.25 | 20.95 |
| 1 | `conv_l4` | 2026-11-30T05:18:35 | 2026-11-30T05:41:24 | 0 | 0 h 22 min 49 s | 0.08 | 0.10 | 21.30 |
| 1 | `kappa_l4` | 2026-11-30T05:41:24 | 2026-11-30T05:48:52 | 0 | 0 h 07 min 28 s | 0.12 | 0.13 | 21.39 |
| 1 | `scan_l5` | 2026-11-30T05:48:52 | 2026-11-30T06:11:20 | 0 | 0 h 22 min 28 s | 0.23 | 0.25 | 21.34 |
| 1 | `conv_l5` | 2026-11-30T06:11:20 | 2026-11-30T06:28:43 | 0 | 0 h 17 min 23 s | 0.08 | 0.10 | 21.48 |
| 1 | `kappa_l5` | 2026-11-30T06:28:43 | 2026-11-30T06:34:01 | 0 | 0 h 05 min 18 s | 0.12 | 0.14 | 21.60 |
| 1 | `mut_jump_l4` | 2026-11-30T06:34:01 | 2026-11-30T06:34:02 | 0 | 0 h 00 min 01 s | 0.00 | 0.00 |  |
| 1 | `mut_gmax_l4` | 2026-11-30T06:34:02 | 2026-11-30T06:34:03 | 0 | 0 h 00 min 01 s | 0.00 | 0.00 |  |

#### Scans: summary lines as printed

##### `scan_l2_g397` (lane 0, `scan_l2_g397.log`)

```
a1.30_l2_g397: r_m=51.686 M=-6.501540 gamma_PM=0.3076 scan reaches 975 x PM; sign changes 0; max |d ln|D|| = 0.10; min|D| = 3.526e-10 at gamma=300; signs -1..-1  (8235s)
```

##### `scan_l6` (lane 0, `scan_l6.log`)

```
a1.30_l6: r_m=51.686 M=-6.501540 gamma_PM=21.53 scan reaches 13.9 x PM; sign changes 0; max |d ln|D|| = 0.38; min|D| = 4.264e-09 at gamma=300; signs -1..-1  (1349s)
```

##### `scan_l3_g397` (lane 1, `scan_l3_g397.log`)

```
a1.30_l3_g397: r_m=51.686 M=-6.501540 gamma_PM=1.538 scan reaches 195 x PM; sign changes 0; max |d ln|D|| = 0.10; min|D| = 1.005e-09 at gamma=300; signs -1..-1  (5977s)
```

##### `scan_l4` (lane 1, `scan_l4.log`)

```
a1.30_l4: r_m=51.686 M=-6.501540 gamma_PM=4.614 scan reaches 65 x PM; sign changes 0; max |d ln|D|| = 0.38; min|D| = 1.874e-09 at gamma=300; signs -1..-1  (1740s)
```

##### `scan_l5` (lane 1, `scan_l5.log`)

```
a1.30_l5: r_m=51.686 M=-6.501540 gamma_PM=10.77 scan reaches 27.9 x PM; sign changes 0; max |d ln|D|| = 0.38; min|D| = 2.960e-09 at gamma=300; signs -1..-1  (1348s)
```

##### `mut_jump_l4` (lane 1, `mut_jump_l4.log`)

```
a1.30_l4: r_m=51.686 M=-6.501540 gamma_PM=4.614 scan reaches 65 x PM; sign changes 0; max |d ln|D|| = 7.03; min|D| = 1.874e-09 at gamma=300; signs -1..-1  (0s)
```

##### `mut_gmax_l4` (lane 1, `mut_gmax_l4.log`)

```
a1.30_l4: r_m=51.686 M=-6.501540 gamma_PM=4.614 scan reaches 0.5 x PM; sign changes 0; max |d ln|D|| = 0.38; min|D| = 1.874e-09 at gamma=300; signs -1..-1  (0s)
```

#### conv and kappa: first and last lines as printed

##### `conv_l6` (lane 0, `conv_l6.log`)

```
a1.30 l=6: r_m base: 51.686, rtol 1e-12: 51.686, phi_cut 1e-12: 59.849, R x1.25: 51.687, r0 = 3e-3: 51.683
...
   base           gamma=  0.001: -0.13000908342762887  [3s]
   rtol 1e-12     gamma=  0.001: -0.13000908342762926  [4s]
   phi_cut 1e-12  gamma=  0.001: -0.11094362045768018  [3s]
   R x1.25        gamma=  0.001: -0.13000622662760505  [3s]
   r0 = 3e-3      gamma=  0.001: -0.1300173937607533  [3s]
   q              gamma=  0.001: [0.15611077917342825, -0.12906320835215762]  [3s]
```

##### `kappa_l6` (lane 0, `kappa_l6.log`)

```
a1.30 l=6: |M|=6.501540 r_m=51.686 R=7.950 kappa_c(R)=-1.014432e+00 -g(R)=-1.014432e+00 -(l+1)/R=-8.805273e-01 V_Z-g^2-g_x=0
...
  gamma=5.812e+01 (s|M|=3.779e+02) q_int=+3.778935e+02 q_ext=-3.778935e+02 kappa_eff=+3.778939e+02 kappa_ext=-3.778939e+02 kappa_c=-1.0144e+00 diff=+3.7891e+02 s^2/(q_int-g)=+3.7891e+02 kappa_eff-kappa_ext=+7.5579e+02
  gamma=9.337e+01 (s|M|=6.071e+02) q_int=+6.070693e+02 q_ext=-6.070693e+02 kappa_eff=+6.070696e+02 kappa_ext=-6.070696e+02 kappa_c=-1.0144e+00 diff=+6.0808e+02 s^2/(q_int-g)=+6.0808e+02 kappa_eff-kappa_ext=+1.2141e+03
  gamma=1.500e+02 (s|M|=9.752e+02) q_int=+9.752314e+02 q_ext=-9.752314e+02 kappa_eff=+9.752316e+02 kappa_ext=-9.752316e+02 kappa_c=-1.0144e+00 diff=+9.7625e+02 s^2/(q_int-g)=+9.7625e+02 kappa_eff-kappa_ext=+1.9505e+03
```

##### `conv_l4` (lane 1, `conv_l4.log`)

```
a1.30 l=4: r_m base: 51.686, rtol 1e-12: 51.686, phi_cut 1e-12: 59.849, R x1.25: 51.687, r0 = 3e-3: 51.683
...
   base           gamma=  0.001: -0.08958147633265047  [3s]
   rtol 1e-12     gamma=  0.001: -0.08958147633265043  [4s]
   phi_cut 1e-12  gamma=  0.001: -0.07658478060665141  [3s]
   R x1.25        gamma=  0.001: -0.0895795445536728  [3s]
   r0 = 3e-3      gamma=  0.001: -0.08958709577620227  [3s]
   q              gamma=  0.001: [0.11540139830188285, -0.08671463956445516]  [3s]
```

##### `kappa_l4` (lane 1, `kappa_l4.log`)

```
a1.30 l=4: |M|=6.501540 r_m=51.686 R=7.950 kappa_c(R)=-7.419734e-01 -g(R)=-7.419734e-01 -(l+1)/R=-6.289481e-01 V_Z-g^2-g_x=0
...
  gamma=5.812e+01 (s|M|=3.779e+02) q_int=+3.778929e+02 q_ext=-3.778929e+02 kappa_eff=+3.778932e+02 kappa_ext=-3.778932e+02 kappa_c=-7.4197e-01 diff=+3.7864e+02 s^2/(q_int-g)=+3.7864e+02 kappa_eff-kappa_ext=+7.5579e+02
  gamma=9.337e+01 (s|M|=6.071e+02) q_int=+6.070690e+02 q_ext=-6.070690e+02 kappa_eff=+6.070692e+02 kappa_ext=-6.070692e+02 kappa_c=-7.4197e-01 diff=+6.0781e+02 s^2/(q_int-g)=+6.0781e+02 kappa_eff-kappa_ext=+1.2141e+03
  gamma=1.500e+02 (s|M|=9.752e+02) q_int=+9.752312e+02 q_ext=-9.752312e+02 kappa_eff=+9.752313e+02 kappa_ext=-9.752313e+02 kappa_c=-7.4197e-01 diff=+9.7597e+02 s^2/(q_int-g)=+9.7597e+02 kappa_eff-kappa_ext=+1.9505e+03
```

##### `conv_l5` (lane 1, `conv_l5.log`)

```
a1.30 l=5: r_m base: 51.686, rtol 1e-12: 51.686, phi_cut 1e-12: 59.849, R x1.25: 51.687, r0 = 3e-3: 51.683
...
   base           gamma=  0.001: -0.10987199617947449  [2s]
   rtol 1e-12     gamma=  0.001: -0.10987199617947459  [3s]
   phi_cut 1e-12  gamma=  0.001: -0.09379336047798417  [2s]
   R x1.25        gamma=  0.001: -0.10986959117838055  [2s]
   r0 = 3e-3      gamma=  0.001: -0.10987899223497054  [2s]
   q              gamma=  0.001: [0.13518230532846776, -0.1077762870531354]  [2s]
```

##### `kappa_l5` (lane 1, `kappa_l5.log`)

```
a1.30 l=5: |M|=6.501540 r_m=51.686 R=7.950 kappa_c(R)=-8.769987e-01 -g(R)=-8.769987e-01 -(l+1)/R=-7.547377e-01 V_Z-g^2-g_x=0
...
  gamma=5.812e+01 (s|M|=3.779e+02) q_int=+3.778931e+02 q_ext=-3.778931e+02 kappa_eff=+3.778936e+02 kappa_ext=-3.778936e+02 kappa_c=-8.7700e-01 diff=+3.7877e+02 s^2/(q_int-g)=+3.7877e+02 kappa_eff-kappa_ext=+7.5579e+02
  gamma=9.337e+01 (s|M|=6.071e+02) q_int=+6.070691e+02 q_ext=-6.070691e+02 kappa_eff=+6.070694e+02 kappa_ext=-6.070694e+02 kappa_c=-8.7700e-01 diff=+6.0795e+02 s^2/(q_int-g)=+6.0795e+02 kappa_eff-kappa_ext=+1.2141e+03
  gamma=1.500e+02 (s|M|=9.752e+02) q_int=+9.752313e+02 q_ext=-9.752313e+02 kappa_eff=+9.752315e+02 kappa_ext=-9.752315e+02 kappa_c=-8.7700e-01 diff=+9.7611e+02 s^2/(q_int-g)=+9.7611e+02 kappa_eff-kappa_ext=+1.9505e+03
```

