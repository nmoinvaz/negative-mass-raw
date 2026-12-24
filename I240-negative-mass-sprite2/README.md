# I240-negative-mass-sprite2: runs of #217's lifetime slope with a decayed pulse and the analytic mode, c = -1.5 (#240)

Machine: Fly sprite `negative-mass-sprite2` (8 cores shown, at most 4 processes used, `nice -n 10`, `OMP_NUM_THREADS=1`), worktree `~/w240`
at 229b849 (`nmoinvaz/negative-mass` main). Issue: https://github.com/nmoinvaz/negative-mass/issues/240

Scope: c = -1.5 only. At c = -1 #232 showed the lifetime law is the horizon sector (growth at kappa) and #212's master
equation has no growing mode there, so no analytic mode exists to build; #250 covers c = -1.

The design (planted cases, controls, mutations, grids, pass rules) is the opening section of
`notes/black_universe/evolve_families.md`; a copy is `DESIGN.md` (saved before any run of record).

Folders: `repro/` (the unchanged `evolve.py`: one stored job rerun, `check`, one mutation), `runs/` (jobs of record),
`logs/` (checks, mutations, derivation, analysis).

## Contents and amendments

- `DESIGN.md`: the design, saved before the first run of record (the opening section of `notes/black_universe/evolve_families.md`; the copy in `~/out240/DESIGN.md` has the same text).
- `repro/`: `evolve.py` unchanged: the stored c = -1.5 h = 0.01 job rerun (bit-identical), `check` (9 of 10, E0 fails at 2.5e-33), `check --mutate=vterm_sign`.
- `dev/`: development scripts and logs (pilots, gauge algebra, first checks) that preceded the design.
- `runs/`: jobs of record (`AN_h*` analytic, `P1_h*`, `P2_h*`, `P3_h*` pulses; `summary.json`, `points.jsonl`, `.log` with rc and wall time, `.err`). `failed/`: the two jobs that failed (A1, A2). `xi/`: the X = 16 mode job.
- `logs/`: `check.log`, `check_mut_*.log`, `analysis.log`, `mut_analysis_*.log`, `xi.log`, `p1_fits.log`. `scripts/`: the lane scripts and the code (`evolve_families.py.final`, md5 143f704673d5521737c587d9b7a0400d; the first lanes ran the design-time code, whose only differences are the added options below).

Amendments (reasons in the note): A1 P1 h = 0.02 with `--bracket=1e-4` (declared bracket did not straddle); A2 P1 h = 0.0025 with `--X=26` (X = 16 found no departure at A = 5.127e-07); A3 `--bracket`, `--X` and a family filter in `load()`
(the first analysis took the XI job and the failed jobs as family jobs; moved out, rerun); extras: P2 and P3 at h = 0.0025 (X = 26). No criterion, window or threshold changed.
