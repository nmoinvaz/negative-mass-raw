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

(Filled in after the runs.)
