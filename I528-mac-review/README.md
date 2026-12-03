# I528-mac-review: the coordinator's recheck of #528's argument-principle counts

Machine: the coordinator's Mac (arm64). Issue: https://github.com/nmoinvaz/negative-mass/issues/528. Code: the runner's branch
`wip/i528-count` at 6000872, review worktree, unchanged. Data: `I6-mac/stars/snap` (read only). Runner's raw: `I528-rpi5` at 2012e320.
Script: `rc528.sh`; logs beside it.

## What is shared

Everything with the runner's runs but the machine (the counter `indep_polar501_count.py` and #501's solver). RC3 is a box the runner did
not count. Nothing here tests the counter against another counter; the runner's trace count (C4) is the second route.

## Criteria (declared by the coordinator before any run of rc528.sh, 2026-12-03)

- RC1: `--case t10 --N 541 --L 60 --box 5e-5,1.5e-4,0.018,0.020 --expect 1` (α₀ = 1.30) counts +1 on the Mac.
- RC2: with `I501_SNAP` at `star_a1.1000.npz`, `--case t10 --N 451 --L 50 --box 9.4e-5,1.94e-4,0.0518,0.0538 --expect 1` counts +1.
- RC3: α₀ = 1.30, `--N 451 --L 50 --box 1e-5,5e-4,0.010,0.030 --expect 1` (a box 20 times taller and 5 times wider than B_130,
  reaching Re s = 1e-5) counts +1: no second growing zero there.
- RC4 (mutation): RC1's box at `--N 451 --L 50` with `--mutate=qsign` does not count +1.

## Run record

(Filled in after the runs.)
