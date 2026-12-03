# I531-mac-review: the coordinator's recheck of #531's equilibration option

Machine: the coordinator's Mac (arm64). Issue: https://github.com/nmoinvaz/negative-mass/issues/531. Code: branch `wip/i531-ell3` at
e48a635, review worktree, unchanged. Data: `I6-mac/stars/snap` (read only). Script: `rc531.sh`; logs beside it.

## Criteria (declared by the coordinator before any run of rc531.sh, 2026-12-03)

- RC1: the default path is unchanged across the branch and across machines: `--case t10 --N 541 --L 60` (α₀ = 1.30) gives exactly the
  s of `I501-mac-review/rc1.log` (9.926838544138e-05 + 1.906807296607e-02i, the main-c13745f code on this Mac), to every printed digit.
- RC2: the same cell with `--equil` gives s within 1e-10 of RC1's.
- RC3 (mutation): the same cell with `--equil --mutate=eqcol` does not give RC1's s within 1e-10 (or does not converge).
- RC4 (the negative result, reproduced): the mini star at ℓ = 3, `--case mini --ell 3 --N 631 --L 70 --equil --s0` at #6's
  −1.062289865e-07 + 0.133217383804i does not converge (as the Pi's P1 at that cell).

## Run record

(Filled in after the runs.)
