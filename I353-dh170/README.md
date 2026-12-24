# I353-dh170: replay of convergence.py with tagged variants and one printed D per variant (l = 2, 4, 5, 6)

Machine: dh170-fedora (Linux, shared with choptuik-large-d and other projects), session `negative-mass-dh170-i353-me2`.

Issue: https://github.com/nmoinvaz/negative-mass/issues/353

Status: in progress. The design is the last section of `phase2/nonradial/RESULTS.md` on `wip/i353-convergence-tags`.

## Code and environment

Code: worktree `~/Source/negative-mass-i353`, branch `wip/i353-convergence-tags`, started at origin/main 3a6fc452,
`phase2/nonradial/convergence.py`. Python 3.14.10, numpy 2.5.4, scipy 1.18.1, sympy 1.14.0, mpmath 1.3.0
(`~/Source/negative-mass-venv314`). `OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, `nice -n 19`, at most 2 processes.

## Files

- `old/`: `convergence.py` and the four outputs as they are on origin/main 3a6fc452 (`git show`), the baseline of the
  comparison.
- `check_i353.py`: reads the stored partial files by itself (it shares nothing with `convergence.py` but the spread's
  definition and the number formats). `predict` prints the old and new spread per row from the stored D; `check`
  compares the new outputs with `old/`, the prediction and the partial files; `--mutate=sign|spread|block` breaks one
  input of the check.
- `predict_spread_output.txt`: output of `check_i353.py predict`, the prediction written before the run.
- `records_status_output.txt`: output of `check_i353.py records`, the results and tasks left of each stored record before
  the run.
- `rm_probe.py`, `rm_probe_output.txt`: the r_m of the five variants (the star build and `PolarProblem`, no
  evaluation), which fixed `RM_TOL = 0.01` before the run.
