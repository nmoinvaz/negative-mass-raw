# I453-win: the A dependence of the D = 5 normal pulse's truncation seed (#453)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285`. Code: `notes/wormhole_evolution/ct_convergence.py` (#231) on main
fabfb55 (adds `--A=` to `job`; nothing else changes), worktree `C:\Users\nathan\Source\negative-mass-i453`. Issue:
https://github.com/nmoinvaz/negative-mass/issues/453.

## Method (coordinator, 2026-11-29, before the runs)

- `ct_convergence.py job --kind=normal --ms=0,1,2,3,4 --A=<A> --out=runs\A<A>`: #231's streamed runs of the normal pulse at h = H0/2^m,
  X = 12, at A = 0.025, 0.1, 0.2 (#231 has A = 0.05 and the static run in `I231-dh610`). Lanes (`run_lane.ps1 -Lane L -Set A`): 0 = A 0.025,
  1 = A 0.1, 2 = A 0.2. A smoke test on the Mac (m = 0 at A = 0.2 and 0.025) took under a second each; m = 4 is 256 times the cells
  of m = 0, so a few minutes per lane. #231's m = 6 took 0.24 GB.

## Criteria (declared now; the analysis is the coordinator's)

- RUNS: every job rc 0 with an event at tol 1e-2 at each m.
- #453's acceptance: t_∞(A), the interpolated event time's limit from #231's `limit4` over m = 1 … 4, is linear in ln A over
  A = 0.025, 0.05, 0.1, 0.2 (residual of a least-squares line below 1e-3); and #231's SEED shift (the static run's seed added to the
  pulse's) predicts the coarse-h shift within 30 % at each A.
