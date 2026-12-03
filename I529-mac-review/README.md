# I529-mac-review: the coordinator's cross-machine recheck of #529's independent static-star solver

Machine: the coordinator's Mac (arm64). Issue: https://github.com/nmoinvaz/negative-mass/issues/529. Code: branch `wip/i529-background` at
e9d9287, review worktree, unchanged; `--log-dir` and `--out-dir` point into this folder. Data: `I6-mac/stars/snap` (read only).
Script: `rc529.sh`.

## Criteria (declared by the coordinator before any run of rc529.sh, 2026-12-03)

- RC1: `indep_star529_run.py --run=real --alpha=1.30` exits 0 on the Mac, and its R3 values equal the Pi's (ω 0.4328271210967,
  M −6.501539941048, printed in #529's closing comment) within 1e-12 in ω and 1e-11 in M.
- RC2: `--run=compare --alpha=1.30` reproduces the Pi's C2 gap (snapshot minus own M = −4.95e-8) within 1e-11, and exits 1 on C2 as on
  the Pi.
- RC3 (mutation): `--run=real --alpha=1.30 --mutate=qeps` exits 1.

## Run record

(Filled in after the runs.)
