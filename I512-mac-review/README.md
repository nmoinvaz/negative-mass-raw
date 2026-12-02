# I512-mac-review: a cross-machine recheck of #512's s1 track

Machine: this Mac (the coordinator's review of #512). Issue: https://github.com/nmoinvaz/negative-mass/issues/512. Code: branch
`wip/i512-dilute` 22e132b (the runner's), driven by `phase2/nonradial/compact_polar_dilute512_recheck.py` (the coordinator's, on main after
the merge). Stars: a copy of `I512-rpi5/stars512` (12f53cad).

## What it checks, and what it shares

#512 tracked the growing l = 2 zero s1 of #6's polar determinant D from alpha_0 = 1.10 to 1.0575 on rpi5. This recheck runs the same D on
another machine from starts the runner never used. It shares the determinant (`polar_solver` through `compact_polar.py`), the stars and
the secant with the code under test, so it is a reproduction, not an independent check; #501 (an independent code) is that.

## Criteria (declared by the coordinator before the runs, 2026-12-02)

- RC1: at alpha_0 = 1.0575 and 1.08, the secant (`attempt` of `compact_polar_onset505.py`, no variants) started at the runner's s1 plus
  (+2e-6 + 1e-3 i) converges to the runner's s1 within 1e-8.
- RC2: the same from s1 plus (-2e-6 - 1e-3 i).
- RC3: each root found has Re s > 1e-4 (growing, as the runner's class).
- Mutation: `--mutate=ref_shift` compares against the runner's s1 plus 1e-6 and makes RC1 and RC2 fail.

## Results

(Filled in after the runs.)
