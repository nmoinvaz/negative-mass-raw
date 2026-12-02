# I517-mac-review: a cross-machine recheck of #517's s1 track

Machine: this Mac (the coordinator's review of #517). Issue: https://github.com/nmoinvaz/negative-mass/issues/517. Code: branch
`wip/i517-restart` b2c6aa0 (the runner's) for the readers; `phase2/nonradial/compact_polar_dilute512_recheck.py` (main) for the roots,
driving #505's `attempt` on a copy of `I517-rpi5/stars517` (94db83b6).

## What it checks, and what it shares

The readers (`step1`, `report`, `boxcheck`, `dilute`, `sweep`, `diag_threshold.py`) are rerun on the Mac from the raw folder and compared
line for line with the output of record. The roots: #517 tracked s1 down to alpha_0 = 1.0175 on rpi5. This recheck solves for it on another
machine from starts the runner did not use, inside the secant's basin measured in #512's review (1e-4 to 3e-4 at 1.08). It shares the
determinant, the stars and the secant with the code under test: a reproduction, not an independent check (#501 is that).

## Criteria (declared by the coordinator before the runs, 2026-12-02)

- RD: each of the six readers' output equals its section of `compact_polar_restart517_output.txt`, and its exit code too.
- RC1, RC2: at alpha_0 = 1.0175 and 1.03, the secant started at the runner's s1 plus (1e-5 + 1e-5 i) and minus it converges to the
  runner's s1 within 1e-8.
- RC3: each root found has Re s > 1e-4.
- Mutation: `--mutate=ref_shift` (the reference shifted by 1e-6) fails RC1 and RC2.

## Results

Runs 2026-12-02 on the Mac (`logs/`). The readers were run once before this README was written, with the same result; the record is the
run after it (`logs/readers.txt`).

- RD passes: `step1`, `report` (rc 1, F4, F5 and NP-scan fail as the runner reports), `boxcheck`, `dilute`, `sweep` and `diag_threshold.py`
  equal the output of record line for line, exit codes included.
- RC1, RC2 and RC3 pass (`logs/recheck.log`): at alpha_0 = 1.0175 the root is +2.314449e-04 + 0.253683779i from both starts, within
  3.4e-15 of the runner's; at 1.03 +1.984201e-04 + 0.155706884i, within 9.2e-15; 7 or 8 evaluations each, Re s > 1e-4.
- The mutation `ref_shift` fails RC1 and RC2 at both stars (`logs/recheck_m_ref_shift.log`, rc 1).
