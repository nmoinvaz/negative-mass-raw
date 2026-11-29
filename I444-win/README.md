# I444-win: G at D = 6 at h = 0.00125, B = 0.15 (p*ₕ to 1e-12) and B = 0.2 (a second h) (#444, #445)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285`. Code: `notes/wormhole_evolution/drift_b6_long.py` (#326) on main,
unchanged, worktree `C:\Users\nathan\Source\negative-mass-i444`. Issues: https://github.com/nmoinvaz/negative-mass/issues/445 (lane 0)
and /444 (lane 1).

## Method (coordinator, 2026-11-29, before the runs)

- Lane 0 (#445): `bisect --B=0.15 --hk=2 --resume=<#326's HC points.jsonl> --tol=1e-12 --capm=2.0,1.8`: #326's HC bisection (bracket
  1.94e-9 after 29 runs) continued by about 11 halvings to 1e-12, its stored points returned as `memo`, with #326's cap model for
  B = 0.15; then `pair --B=0.15 --hk=2 --delta=1e-10 --tcap=60`.
- Lane 1 (#444): `bisect --B=0.2 --hk=2 --tol=5e-10` (default cap model 2.5, 6), then `pair --delta=3e-9 --tcap=60` at hk = 2 (this
  bisection) and at hk = 1 (#326's bisection of record at h = 0.0025, `I326-dh610/runs/bisect`).
- Cost: on dh610 a run at h = 0.00125 took about 200 to 500 s (#326: 29 runs in 5867 s); the laptop is 2 to 3 times slower, so 3 to 5 h
  per lane, and lane 1's full bisection longer. Memory per run is not recorded in #326: measure it in the first run and report it on the
  issue after the first hour (report only; nothing is stopped over memory). The coordinator waives #326's 2 h stop: the stop is 10 h per
  lane.

## Criteria (declared now; the analysis is the coordinator's)

- #445: hi − lo ≤ 1e-12 with no stop; the pair's fates (−1, +1) with both events inside X = 60 (JOB6L); ṙ(8, 10, 12) within 1e-4 of the
  h = 0.0025 pair's (#326's HC); max |odd| ≤ 3e-4 over t ≤ 12.
- #444: hi − lo ≤ 5e-10 with no stop; the pairs' ṙ(8, 10, 12) at the two h within 1e-4; max |odd| ≤ 3e-4 over t ≤ 12 at both h; the
  center-offset effect reported (the pair at p*ₕ + w/2 against p*ₕ, w the final bracket, if the run budget allows).
