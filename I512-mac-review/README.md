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

Runs 2026-12-02 on the Mac, branch 22e132b, stars copied from I512-rpi5 12f53cad (`logs/`).

- **RC1 and RC2 fail at both stars.** From s1 ± (2e-6 + 1e-3 i) the secant never returns to s1: it ends at the window edge
  (-0.28 - 0.16i, -0.38 + 0.64i) or at -8.80e-3 + 0.1183i (1.0575, |D| 3.0e-3) and -8.61e-3 + 0.1165i (1.08, |D| 3.7e-5), where the
  runner's failed secants also ended. RC3 fails with them. `ref_shift` fails as it must (`recheck_m_ref_shift.log`), which is no test
  here since the unmutated check already fails.
- Cause, from a diagnostic run after the failure, not a declared check (`diag_basin_1.08.log`): at alpha_0 = 1.08, starts 1e-6, 1e-5
  and 1e-4 from s1 in four directions all converge to s1 = +1.523353e-04 + 0.064313786i, within 3e-14 of the runner's root; at 3e-4, two
  of four escape. The secant's basin around s1 has a radius between 1e-4 and 3e-4, and the declared starts lay outside it. The root
  reproduces across machines to 3e-14; RC1 and RC2 as declared do not pass.
- The four readers rerun on the Mac (`report.txt`, `boxcheck.txt`, `lossbox.txt`, `dilute.txt`): `report`, `boxcheck` and `dilute` equal
  the output of record line for line. `lossbox` reads 6 of 6 checks with the two `ln` boxes; the output of record's section shows 4 of 4
  and three counts, so it was written before the `ln` logs existed. The note's table already reports the `ln` counts.
