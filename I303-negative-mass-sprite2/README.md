# I303-negative-mass-sprite2: runs of record, caches and development runs for #303, c1 from one point of a slice that misses S

Machine: a Fly sprite (`hostname` of the session), runner for the negative-mass coordinator, worktree `~/w303` (main at 5423e35), at most 3 processes, `nice -n 10`, `OMP_NUM_THREADS=1`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/303. Script: `notes/black_universe/c1_off_s.py` (imports `horizon_sector.py`, `linear.py`, `static_c1.py` read-only).
Python `~/venv/bin/python` (numpy 2.5.4, sympy 1.14.0).

- `DESIGN.md`: the design (planted cases, controls, mutations with declared fired sets, grids, pass rules), copied from the opening section of the note before the runs of record.
- `dev/`: development runs that precede the design (`d1.py` symbolic derivation, `d2.py`, `d3.py`, march and check logs, mutation logs).
- `cache/`: readings of #232's solver at the lattice (npz per class and h), written by `c1_off_s.py march`. `runs/`: logs of the runs of record (`derive`, `check`, `table`, `mut_*`, `mutd_*`, `.rc`).

`mac_review/`: the coordinator's rerun on the Mac (`run_review.sh`: derive, the marches from scratch, check, and `--mutate=n_noN`; its march cache is not kept, being equal in use to `cache/`). See `notes/black_universe/c1_off_s.md`, Coordinator's review.
