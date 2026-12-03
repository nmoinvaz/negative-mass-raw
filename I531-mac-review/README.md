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

2026-12-03, the coordinator's Mac, `~/Source/negative-mass/.venv`, one BLAS thread per process, two at a time, nice 10; review worktree
at e48a635. `bash rc531.sh ~/Source/negative-mass-i531-review`; logs `rc1.log` to `rc4.log`.

| check | result |
|---|---|
| RC1, default path, α₀ 1.30, (60, 541) | 9.926838544138e-05 + 1.906807296607e-02i: equal to `I501-mac-review/rc1.log` in every digit: pass |
| RC2, `--equil` | 9.926838544158e-05 + 1.906807296608e-02i, 2e-16 from RC1: pass |
| RC3, `--equil --mutate=eqcol` | 9.926814362744e-05 + 1.906809586804e-02i, 2.3e-8 from RC1: fires |
| RC4, mini ℓ = 3, (70, 631), `--equil` from #6's s_3a | 30 iterations, last step 1.2e-7 against tol 1e-9, iterate −8.411e-5 + 0.1321746i (1.05e-3 from #6's): not converged, as on the Pi: pass |
