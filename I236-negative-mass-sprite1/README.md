# I236-negative-mass-sprite1: argument-principle counts of #223's growing modes in the complex W plane, the merger of the real pair of S, and finite-difference weak modes

Machine: sprite1 (a Fly sprite, 8 nominal cores, Linux 6.12, `~/venv` Python 3.14 with numpy, scipy, sympy, mpmath), nice 10, at
most 4 processes, `OMP_NUM_THREADS=1`. Issue: https://github.com/nmoinvaz/negative-mass/issues/236
Code `notes/black_universe/bounce_complex.py` in the worktree at ac89af8 (plus the new files; `bounce.py` unchanged). The design
(planted cases, controls with their mutations, grids, pass rules) is section 1 of `notes/black_universe/bounce_complex.md`; a copy
made before the first run of record is `~/out236/DESIGN.md` (saved 2026-12-23T18:09:59Z) and amendments are section 1.7.
This README was written before the runs and its list of files completed after.

## Files

- `runs/NAME.log`: the output of each run of record (first line the command, last line `exit N`); `runs/mut_*.log` the mutated control runs
  (each must exit 1); `runs/planted_fd_run1.log` the first planted run of Part B (P-B3 fails, exit 1);
  `runs/planted_ellis_run0_typeerror.log`, `runs/nodeform_ellis_run0_crash.log`: two runs that stopped on a bug and were repaired.
- `ap_<member>_<region>.json`: argument-principle counts (R1, R2), `spec_<member>_<region>.json`: spectral eigenvalues inside the rectangle,
  `merger.json`, `follow_pair.json`, `fd_<member>.json`: finite-difference energies on three grids.
- `dev/`: development runs that preceded the runs of record (not of record).
- `scripts/`: the job lists and the scheduler used (`run_job.sh`, `sched*.sh`), and the table generators.

## Completed list and caveats

- `ap_B1_q0.77_C1big` was started at 20:00 and killed unfinished at about 20:37 (no JSON, log has no exit line); the other three larger-contour spot checks finished.
- `runs/vhat_check.log` (V-hat of the finite-difference code against `Bg.Vhat`) was run after the finite-difference runs.
- `ap_B1_q0.77_C1.json` is from `ap_B1_q0.77_C1.log` (R1 and R2); `runs/ap_B1_q0.77_C1_R1only.log` is a fallback R1 run written to the same file while the R2 run was still going.
- The code file was extended while the queue ran (the new commands `planted_fd2`, `planted_ellis`, `follow`, `refine`, `vhat_check`, the options `--part`, `--quick`, and the spectral filter and report rules); the behavior of the commands already started was not changed.
