# I537-win: more rungs of #536's θ ladder (σR = 2 at 100 v_c, σR = 4 at 40 to 100 v_c) (#537)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/537. Code: main 268c87a or later,
`notes/warp/zero_modes_sectors.py points`, worktree `C:\Users\nathan\Source\negative-mass-i537`. Reads `I536-win` (read only). Kit by
the coordinator; the coordinator does the analysis.

## Why

#536's declared reading left σR = 2 at 100 v_c (last step 3.3e-3 at 64 intervals) and σR = 4 at 40, 70, 100 v_c (48 intervals) not
converged. #98's fit uses only converged speeds.

## What runs

One lane, one step at a time (each process up to about 21 GB): σR = 2, m = ½, −v at 100 v_c with 80 and then 96 θ intervals; σR = 4,
m = ½, −v at 40, 70, 100 v_c with 64 intervals. Estimate 1 to 3 h. Cap 14 h per step.

## Criteria (declared by the coordinator before the runs, 2026-12-03)

    python3 zero_modes_sectors.py report536 --raw=<raw root> --also=I537-win

- The checks of #536 (LZ, X, XMUT, ORD48) pass on the merged ladder as they did on #536's alone.
- CONV, the declared reading of #536 on the merged ladder: converged when the last step is at most 1 % of s and smaller than the step
  before. #98 uses only converged (σR, v), with the last step as the spread.

The runner reports numbers only.

## Run history

(The runner fills this in.)
