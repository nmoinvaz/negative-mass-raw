# I399-win: the order in h of G's settled mass at #387's restart members, at h = 0.02 and 0.0025 (#399)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/399. Code: main b0e25b3 or later
(#267's `settled_mass_member.py`, #284's `settled_mass_restart.py`, #387's `settled_mass_restart_chain.py`, unchanged except the Windows
stubs and the `SETTLED_I267` root), worktree `C:\Users\nathan\Source\negative-mass-i399`. Kit by the coordinator.

## What runs (one lane per h, grid rays only)

| lane | h | steps |
|---|---|---|
| 0 | 0.02 | #284's restart from #267's stored member (`I267-mac`): `base --e=11 --t1=18 --c=0`, `tune --rays=grid`, `read --rays=grid --dp=1` into `runs\h0.02\c0`; #387's `member --arm=grid --t=26` and `--t=38` into `chain\h0.02\grid` |
| 1 | 0.0025 | first #267's `pstar` (to 1e-14) and `member --e=11` into `i267\runs\G_B0.1\h0.0025` (#267's layout, read through `SETTLED_I267`), then the same restart and the two members |

At h = 0.005 on the Mac: the bisection took 75 s (44 runs), the member 30 s, the restart steps 2 to 3 min, a chained member 2 min; h = 0.0025
costs about 8 times that. Cap: 2 h per step.

## Criteria (declared by the coordinator before the runs, 2026-11-29)

- RUNS: every step rc 0; p*_h at h = 0.0025 with hi − lo ≤ 1e-14; the tuned restart pair's fates (−1, +1) at both h; each chained member's
  departure read within 0.05 of its target (#387's reader).
- ORDER (#399's acceptance): with #387's settled masses at h = 0.01 and 0.005 (`I387-mac`) and these at 0.02 and 0.0025, the observed order
  log₂((M_{2h} − M_h)/(M_h − M_{h/2})) at t_dep = 26 and 38 from the finest three h in (1.5, 2.5); or the differences shown to be roundoff
  scatter (below 6.6e-6 at h = 0.005, #253's scatter). The order from the coarsest three is reported beside it.
- The coordinator does the analysis; the runner reports the numbers only.

## Run history

(the runner fills this in: launch time and pids, each step's start, end, rc, wall and peak memory, anything unexpected)
