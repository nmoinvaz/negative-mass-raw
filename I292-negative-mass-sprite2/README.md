# I292-negative-mass-sprite2: raw output of ellis_qnm2.py, an independent series code for #272's near-cut zeros

Machine: sprite2 (Fly sprite, 8 cores, slow; at most 4 processes under nice -n 10, OMP_NUM_THREADS=1). Issue: https://github.com/nmoinvaz/negative-mass/issues/292

Contents:
- `DESIGN.md` (in the parent folder when handed over): the design written before the runs of record (planted cases, controls, settings, pass rules, declared mutation effects).
- `dev/`: development scripts and logs (prototype engine, mutation dry runs) that preceded the design.
- `runs/`: the run of record, `python3 ellis_qnm2.py run` (log and exit code), and its per-group logs.
- `runs/mut/`: one log per `--mutate=NAME` with its exit code.

Code: notes/wormhole_evolution/ellis_qnm2.py of the negative-mass checkout (worktree at 368db92 plus the new files).

`mac_review/`: the coordinator's rerun on the Mac (`ellis_qnm2.py run`, 31 of 31, and `--mutate=engine_q`); see `notes/wormhole_evolution/ellis_qnm2.md`, Coordinator's review. `DESIGN_saved.md`, `DESIGN.saved_at`, `runs_started_at` and `DESIGN.script_at_design.py` are the sprite's design record.
