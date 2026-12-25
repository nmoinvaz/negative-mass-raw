# I360-negative-mass-sprite1: mu_inf at M = 7 from the inner Stokes problem with a Schur-corrected test field

Machine: Fly sprite `sprite1` (8 cores, 8 GB, slow), task agent for the coordinator; at most 4 processes at `nice -n 10`,
`OMP_NUM_THREADS=1`, `NUMBA_NUM_THREADS=1`, `PYTHONDONTWRITEBYTECODE=1`, `~/venv/bin/python`. Issue:
https://github.com/nmoinvaz/negative-mass/issues/360.

Code: worktree `~/w360` (negative-mass main at 3a6fc45), new `notes/wormhole_next/mu_inf_stokes7.py` (imports the read-only
`mu_inf_stokes.py`), note `mu_inf_stokes7.md` (its first section is the design, saved to `~/out360/DESIGN.md` before any
run of record). choptuik-large-d (CLD) is imported read-only from `~/cld360` at 4a0f3829b (`solver/inner_stokes/`:
`inner_np.py`, `inner_nb.py`, `hier.py`, `hier_nb.py`). Nothing is committed or pushed from here.

Files: `NAME.log` (stdout and stderr), `NAME.rc` (exit code), `NAME.jsonl` (records). Reruns are numbered; nothing is
overwritten. Files named `pilot_*` are timing and conditioning pilots before the design was saved; `run_*` are runs of
record.
pilot_k3_M7_r0.18_rtol1e-13 stopped by me at 23:12 (4-process limit); no record
bg_chain (per-grid-point numba refinements at xi1 = r1) stopped by me after the first two: (0.2, 1e-12) ended at corrected |r_3| 6e-3 (CLD's known stall at xi1 = 0.2); the xi1 = 0.15 refinement is used at every grid point
run_result_M7_r0.22_rt1e-12 stopped by me at 23:45 (time budget: grid trimmed to three points, the 4-process limit); no record
expl_check_M7_r0.15_k4a/k4b first launch (00:15) failed at once (shell quoting, empty --k4lams): bad_launch_*; relaunched 00:40
expl_check_M7_r0.15_k4_lam0/1/2 stopped by me at 00:51 (3 h limit), unfinished, no record
