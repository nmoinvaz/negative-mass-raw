# I392-win: the D = 5 static throat's drift at B = 0, the baseline for #273's small-B speeds (#392)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing). Code: `notes/wormhole_evolution/throat_drift_b0.py`
on `wip/i392-b0` 79f322e (coordinator; #255's `throat_drift.py` unchanged), worktree `C:\Users\nathan\Source\negative-mass-i392`. Issue:
https://github.com/nmoinvaz/negative-mass/issues/392.

## Method (coordinator, 2026-11-29, before the runs)

- `throat_drift_b0.py bisect_stall --D=5 --hk=<k> --delta=1e-12`: #255's bisection and pair at B = 0, with the bracket (0, 2e-3). At
  B = 0 the grid's threshold is truncation-sized, not 0.
- Jobs: hk = 1 (h = 0.00354, lane 0) and hk = 2 (h = 0.00177, lane 1), launched as `run_lane.ps1 -Lane L -Set A`.
- Mac pilot at hk = 0: p*ₕ(0) = 5.770e-4 (B = 0.01: 6.699e-4 at the same h), 35 runs, 144 s, hi − lo 9.3e-13; the pair 13 s and 18 s.

## Criteria (declared now; the analysis follows these runs and is the coordinator's)

- RUNS: both bisections hi − lo ≤ 1e-12 with no stop; both pairs stored.
- The issue's acceptance, read from #273's runs minus these, the pair's mean r(t) at the same h:
  - SUB: the subtracted mean speed over t = 8 to 14 at h = 0.00354 and 0.00177 within 2 % at each B (0.01, 0.014, 0.03);
  - EXP: the exponent of the subtracted speed between B = 0.01 and 0.014, with its error (half the difference between the h) below
    0.1, against 2 (linear) and 3;
  - PL: a planted linear drift 1e-5 t added to the B = 0 series is recovered, to 1e-9, by the subtraction from a copy of itself.
