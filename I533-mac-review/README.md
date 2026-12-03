# I533-mac-review: the coordinator's cross-machine recheck of #533 (#501's solver on #529's own stars)

Machine: the coordinator's Mac (arm64). Issue: https://github.com/nmoinvaz/negative-mass/issues/533. Code: branch `wip/i533-ownbg` at
199f2ea, review worktree, unchanged; outputs go into this folder. Data: `I6-mac/stars/snap` (read only, for R only).
Script: `rc533.sh`.

## Criteria (declared by the coordinator before any run of rc533.sh, 2026-12-03)

- RC1: `indep_ownbg533.py build --alpha 1.30 --R <the snapshot's R>` rebuilds the own star on the Mac (exit 0), and
  `zero --bg <it> --N 541 --L 60 --s0 9.926839e-5+0.01906807j` gives s within 1e-11 of the Pi's
  9.926840804536e-05 + 1.906807430485e-02i (`I533-rpi5/logs/stage2/z130_L60_N541.log`), with Re s > 0.
- RC2 (mutation): the same with the star built `--mutate lameps` moves s by more than 1e-6 from RC1's.

## Run record

2026-12-03, the coordinator's Mac, `~/Source/negative-mass/.venv`, one BLAS thread per process, two at a time, nice 10; review worktree
at 199f2ea. `bash rc533.sh ~/Source/negative-mass-i533-review`; logs `build130.log`, `build130_lameps.log`, `rc1.log`, `rc2_lameps.log`;
stars and zeros in `data/`.

| check | result |
|---|---|
| build, α₀ 1.30 | X0, X2 to X6 pass; ω 0.4328271210900, m(R) −6.501539941258, as on the Pi; exit 0 |
| RC1, zero at (60, 541) | 9.926840804468e-05 + 1.906807430485e-02i, 6.8e-16 from the Pi's; Re s > 0: pass |
| build `lameps` | X6 fails (residual 1.1e-5 against 1e-7), exit 1, as on the Pi |
| RC2, zero on the `lameps` star | 9.943446125055e-05 + 1.907737964063e-02i, 9.3e-6 from RC1: fires |

The summary grep of rc533.sh printed the two build exits in file-name order, not in the order of its labels; the logs are the record.
