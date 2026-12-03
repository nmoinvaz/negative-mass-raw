# I538-mac-review: the coordinator's cross-machine recheck of #538's root at α₀ = 1.012575

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/538. Code: branch `wip/i538-crossing` at c4b5b5c,
review worktree, unchanged. Data: a scratch copy of `I538-rpi5` at 924798de. Shares all code with the run; tests reproduction.

## Criteria (declared by the coordinator before any run, 2026-12-03)

- RC1: `compact_polar_cross538.py real` (the runner's command, scratch copy) returns s within 1e-9 of the Pi's
  +5.470688369e-5 + 0.3219308099i (`runs/real538.json`), with Re s > 0.
- RC2 (mutation): the comparison against the stored root plus 1e-8 must fail.

## Run record

(Filled in after the run.)
