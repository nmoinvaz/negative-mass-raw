# I454-win: #231's collapse control at D = 4 and 6, the static run's t_dep per halving of h (#454)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/454. Code:
`notes/wormhole_evolution/ct_convergence.py` at main 9b847eb or later (`job --D= --X=`), worktree
`C:\Users\nathan\Source\negative-mass-i454`. Kit by the coordinator.

## What runs (one lane per D; h = H0/2^m, H0 = 0.01/√2)

| lane | D | X | steps |
|---|---|---|---|
| 0 | 4 | 20 | `job --kind=static --ms=0,1,2,3,4,5,6`, then `--kind=normal` and `--kind=ghost` at m = 0..4 |
| 1 | 6 | 12 | the same |

On the Mac a D = 6 static run at m = 1 took 0.5 s and D = 4 at m = 0 collapsed at t = 9.37; each halving costs about 4 times the last.
Cap: 4 h per step.

## Criteria (declared by the coordinator before the runs, 2026-11-29)

- RUNS: every step rc 0 and every static run with an interpolated event (tol 1e-2) inside the square.
- SLOPE (#454's acceptance): the static run's t_dep per halving of h, between the two finest h (m = 5, 6), within 1e-3 relative of
  ln 4 / W_exact at D = 4 (W = 1.18197) and D = 6 (W = 2.16486). The slopes of the coarser pairs are reported.
- The normal and ghost events are reported (their limits by #231's limit4), not gated.
The coordinator does the analysis; the runner reports the numbers only.

## Run history

(the runner fills this in)
