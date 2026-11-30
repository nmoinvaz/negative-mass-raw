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
