# I345-dh610: the continuation of the conical ODE below its crossing of F² = η² + 1 (plants, controls, three real points)

Machine: dh610-fedora (Fedora 45, Linux 7.3.3, Intel i7-12700, 20 threads), shared with choptuik-large-d and other projects.
Every run is one process at `nice -n 19`, `OMP_NUM_THREADS=1`, load average 15 to 33 on the host.
Issue: https://github.com/nmoinvaz/negative-mass/issues/345
Worktree: `~/Source/negative-mass-i345`, branch `wip/i345-conical-below` (base main 3a6fc452). Python
`~/Source/negative-mass-venv314/bin/python` (3.14.10, mpmath 1.3.0, sympy 1.14.0, numpy 2.5.4, scipy 1.18.1), 60 digits.
The crossing states come from `kappa_cross` of `notes/warp/conical_eta0.py` and reproduce the F″ of #185 §5 (`s0/`).

This folder holds the per-run logs and outputs of `notes/warp/conical_below.py`. What the runs compute and the criteria they are
held to are fixed in the opening section of `notes/warp/conical_below.md` (design), committed and pushed before the first run of
record. The note's §3 gives the results and the command that collects `conical_below_output.txt` from these files.

All scripts run from `notes/warp` of a checkout at the commit named for the run.

- `plants.sh [FOLDER]`: the plants (P1, P2n and P2c at eps = 1e-2 and 1e-3, all five computations).
  - `plants/`: plants of record, commit 4c6595bb: P1 9 of 9 (89 s), P2 30 of 30 (3107 s).
  - `plants_final/`: rerun at the final code, commit 2d1a1357: P1 9 of 9 (69 s), P2 30 of 30 (2588 s). `P1.txt`, `P2.txt` are the
    stdout, one JSON per case and method beside them.
- `controls.sh [FOLDER]`: the seven mutation controls (`--controls`), a folder per mutation (`mut_*`), a log per control and `controls.txt`.
  - `controls/`: commit 73265406 (adds the `rank-A` mutation): all 7 fire, 928 s in all.
  - `controls_final/`: rerun at commit 2d1a1357: all 7 fire, 806 s in all.
  - The run of record used a copy of this script with the folder fixed to `controls`.
- `real.sh KEY METHODS [options]`: one real point (`real1` = (1.5, 3000), `real2` = (2, 3000), `real3` = (-2, -3000)); output
  `real/<KEY>_<METHODS>.txt`, one JSON per method (`real/<KEY>_<M>.json`: reason, grid records, `gmin`, `trace`, `end`), crossing
  state in `s0/`.
  - `real1_WLARS.txt`: point 1 with W, L, A, R, S at commit ff09a3fc (6721 s). `real2_WLARS.txt`, `real3_WLARS.txt`: points 2 and 3 at
    9ac99b0a (4311 s, 4287 s). The three differ from 2d1a1357 only in what is written to the JSON.
  - `real1_WAS.txt` (W, A, S, 1078 s) and `real2_AS.txt` (A, S): reruns at 2d1a1357 that write the trace and the end states of the
    S and WS runs. They overwrite `real1_A.json`, `real1_S.json`, `real1_WS.json`, `real1_W.json` and `real2_A.json`, `real2_S.json`,
    `real2_WS.json`.
  - `real{1,2,3}_W_s0.txt`: W only from the crossing states. `real1_W_stall_before_projection.txt`: W at point 1 before the Newton
    projection of the walk state (it stalled at d = 1.533e-4).
- `mut_real.sh NAME METHODS [options]`: a mutation at point 1: `real/mut_rank-A_real1.txt` (W, A: A equals W, 1352 s, exit 0) and
  `real/mut_lift-sign_real1.txt` (W, L: L fold at d = 3.47e-9, two checks fail, 130 s, exit 1).
- `graph/`: `gap_scan.py` (reads `real/real*_W.json` and the header of `real/real*_WLARS.txt`), `gap_scan.svg` (relative root gap
  against d, points 1 and 2; point 3 coincides with 2), `data_graphs.py` (the vendored drawing primitives, unchanged).
