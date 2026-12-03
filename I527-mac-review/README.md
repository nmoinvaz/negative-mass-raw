# I527-mac-review: the coordinator's cross-machine recheck of #527's root at α₀ = 1.01265

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/527. Code: branch `wip/i527-crossing` at de885bd,
review worktree, unchanged. Data: a scratch copy of `I527-rpi5` at 6f576569 (the code writes beside its inputs). Script: `rc527.sh`.

## What is shared

Everything but the machine (#6's determinant, #520's projected ray D, #527's polish). This tests reproduction on arm64, not the method.

## Criteria (declared by the coordinator before any run, 2026-12-03)

- RC1: `compact_polar_cross527.py polish --moment=runs/moment527.json --box=locR:BA` on the Mac (scratch copy, the runner's command)
  returns s within 1e-9 of the Pi's +1.356896e-4 + 0.32108883i as stored in `runs/polish527.json`, with Re s > 0.
- RC2 (mutation): the same comparison against the stored root plus 1e-8 must fail.

## Run record

2026-12-03, the coordinator's Mac, `~/Source/negative-mass/.venv`, OMP_NUM_THREADS=2, nice 10; review worktree at de885bd; scratch copy of
I527-rpi5 at 6f576569. `bash rc527.sh <worktree> <scratch>`; log `polish_mac.log`, root `polish_mac.json`.

| check | result |
|---|---|
| polish on the Mac | 4 of 4 polish checks pass, F7 spread 1.12e-10 as on the Pi, exit 0 |
| RC1 | +1.356895879201e-04 + 0.321088825719i, 1.1e-15 from the Pi's, Re s > 0: pass |
| RC2 (stored + 1e-8) | fails, as it must |
