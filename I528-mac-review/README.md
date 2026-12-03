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

2026-12-03, the coordinator's Mac, `~/Source/negative-mass/.venv`, one BLAS thread per process, two processes, nice 10; review
worktree at 6000872. `bash rc528.sh ~/Source/negative-mass-i528-review`; logs `rc1.log` to `rc4_qsign.log` (with their csv).

| check | count | points, max step | result |
|---|---|---|---|
| RC1, α₀ 1.30, (60, 541), B_130 | +1.000000 | 72, 0.593 | pass (the Pi's C1: the same) |
| RC2, α₀ 1.10, (50, 451), B_110 | +1.000000 | 76, 0.563 | pass (the Pi's C2: the same) |
| RC3, α₀ 1.30, (50, 451), Re s 1e-5 to 5e-4, Im s 0.010 to 0.030 | +1.000000 | 85, 0.499 | pass |
| RC4, RC1's box at (50, 451) with `qsign` | 0 | 64, 0.001 | fires (exit 1) |
