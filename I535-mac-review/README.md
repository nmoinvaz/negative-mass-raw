# I535-mac-review: the coordinator's cross-machine recheck of #535's true-tail zero at α₀ = 1.30

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/535. Code: branch `wip/i535-tail` at beebf8e,
review worktree, unchanged. Data: `I6-mac/stars/snap` (R only).

## Criteria (declared by the coordinator before any run, 2026-12-03)

- RC1: `indep_ownbg533.py build --alpha 1.30 --R <snapshot R> --tail true1`, then `zero --N 541 --L 60 --robin true1 --ext true1` on it,
  give s within 1e-11 of the Pi's 9.926840804475e-05 + 1.906807430485e-02i (`I535-rpi5/logs/stage2/z130_L60_N541_tt.log`), Re s > 0.
- RC2: that s is within 1e-12 of #533's default-tail zero on the Mac (`I533-mac-review/rc1.log`, 9.926840804468e-05 + 1.906807430485e-02i):
  the tail does not move the zero beyond rounding.
- RC3 (mutation): the comparison of RC1 against the Pi's value plus 1e-8 must fail.

## Run record

2026-12-03, the coordinator's Mac, `~/Source/negative-mass/.venv`, OMP_NUM_THREADS=2, nice 10; review worktree at beebf8e. Logs `build.log`,
`rc1.log`; star and zero in `data/`.

| check | result |
|---|---|
| build own130_t1 (true1 tail) | exit 0 |
| RC1 | 9.926840804520e-05 + 1.906807430485e-02i, 4.5e-16 from the Pi's, Re s > 0: pass |
| RC2 | 5.2e-16 from #533's default-tail zero on this Mac: pass |
| RC3 (Pi's value + 1e-8) | 1.0e-8: fails, as it must |
