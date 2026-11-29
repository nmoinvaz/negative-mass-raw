# I393-win: the D = 5 small-B throat speed at a third h, h = 0.000884 (#393)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing). Code: `notes/wormhole_evolution/throat_drift_h3.py`
on `wip/i393-h3` 713cdf7 (coordinator; #255's `throat_drift.py` unchanged), worktree `C:\Users\nathan\Source\negative-mass-i393`. Issue:
https://github.com/nmoinvaz/negative-mass/issues/393.

## Method (coordinator, 2026-11-29, before the runs)

- `throat_drift_h3.py bisect_stall --D=5 --B=<B> --hk=3 --delta=1e-12`: #255's bisection and pair at h = 0.000884 (h(hk=2)/2,
  appended to threshold.CRIT['H']). The bracket is p*(hk=2) ∓ 4 |p*(hk=1) − p*(hk=2)| from `I273-win` and `I392-win`, as #300 did:
  - B = 0: (−3.97e-4, 4.69e-4);
  - B = 0.01: (−3.03e-4, 5.62e-4);
  - B = 0.014: (−2.14e-4, 6.51e-4).
  If an end lacks its fate, #255's bisection stops with "bracket does not straddle"; the lane then stops (rc ≠ 0), which is the
  stop condition.
- Lanes: `run_lane.ps1 -Lane L -Set A`, L = 0 (B = 0), 1 (B = 0.01), 2 (B = 0.014), one process each. Expect about 2 to 3 h per job
  (#273 and #392 scaled by 4 per halving).
- Smoke test on the Mac (B = 0.01, hk = 3, stopped after 5 bisection points by a 400 s timeout): the ends have their fates (collapse at
  the lower, expansion at the upper), about 60 s per point. No full pilot at this h. At the coarser h, B = 0.01's p*ₕ sits 9.3e-5 above B = 0's at both hk = 1 and 2, and B = 0's p*ₕ falls by
  4.0 per halving, so the brackets hold p*ₕ(hk = 3) by a wide margin.

## Criteria (declared now; the analysis is the coordinator's)

- RUNS: every bisection hi − lo ≤ 1e-12 with no stop; both pairs stored.
- #393's acceptance, read with `throat_drift_b0_sub.py`'s subtraction at the three h:
  - the observed order of the subtracted speed over t = 8 to 14 at B = 0.01 and 0.014;
  - the Richardson exponent between B = 0.01 and 0.014, with error below 0.1. The error is the difference between the Richardson
    values from the hk = 1, 2 and the hk = 2, 3 pairs of h.
