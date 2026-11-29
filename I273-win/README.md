# I273-win: D = 5 stall pairs of family G at B = 0.01, 0.014, 0.03 (and B = 0.04 at a third h) for the |B|³ throat speed (#273)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing). Code: `notes/wormhole_evolution/throat_drift.py`
(#255), unchanged, on main 8d848fa, worktree `C:\Users\nathan\Source\negative-mass-i273`. Issue:
https://github.com/nmoinvaz/negative-mass/issues/273. This folder holds the runs only; the fit is a separate step (below).

## Method (coordinator, 2026-11-29, before the runs)

- `throat_drift.py bisect_stall --D=5 --B=<B> --hk=<k> --delta=1e-12`, per job. #255's bisection of #40's events goes to hi − lo ≤
  1e-12 (its CRIT), then the pair p*ₕ ∓ 1e-12 is kept whole (`stall/*.npz`).
- Jobs: B = 0.01, 0.014, 0.03 at hk = 1 (h = 0.00354, #255's middle h), and B = 0.04 at hk = 0 (h = 0.00707), the third h for
  #255's B = 0.04 point. `run_lane.ps1 -Lane 0, 1, 2` runs three lanes, one process each.
- Mac pilot, B = 0.01 at hk = 0: the bisection 36 runs, 242 s, hi − lo 5.96e-13, no stop; the pair 12 s and 20 s, the − side
  collapsing and the + side expanding. At hk = 1 expect about 4 times that per run, so 20 to 30 min per job.

## Criteria (declared now)

- RUNS: every bisection hi − lo ≤ 1e-12 with no stop or error; both sides of every pair stored.
- The issue's prediction band, declared before any of these runs is read. #255 measured ṙ∞ ∝ B^3.16 above B = 0.04. Read with
  #255's ṙ∞ fit (`throat_drift.py`), its window's upper end moved to t = 16, the exponent between B = 0.01 and 0.04:
  - "|B|³" if it lies in [2.7, 3.5];
  - "second order" if it lies in [1.7, 2.3];
  - otherwise "neither", reported.
  The fit code is written and planted before these runs are read; that is a separate task.
- B = 0.04 at h = 0.00707 against #255's h = 0.00354 and 0.00177: the observed order of ṙ∞ from the three h, reported.

## Amendment A1 (coordinator, before lanes 0 and 1 rerun)

`run_lane.ps1` had a bug, the coordinator's: in PowerShell `@(@("0.01", "1"))` flattens to the pair itself, so the one-job lanes 0
and 1 ran `--B=0 --hk=.` and failed at once (rc 1, nothing written to `runs/`; logs `D5_B0_hk..log` kept as the failed record). The
runner found it and proposed the fix, now applied: `,@(...)`. Lane 2 was unaffected and was not stopped. Lanes 0 and 1 relaunch with the
fixed script after their `lane<L>_done` files are moved aside. Nothing in the method or criteria changes.
