# I311-negative-mass-sprite2: the perturbed event horizon's area at c = −1.5 (logs, readings, development runs of `eh_area.py`)

Machine: a Fly sprite (`negative-mass-sprite2`, 8 cores, 16 GB), at most 4 processes, `nice -n 10`, `OMP_NUM_THREADS=1`,
`PYTHONDONTWRITEBYTECODE=1`, `~/venv/bin/python`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/311

Contents: `dev/` development runs (before the design was saved), `runs/` the runs of record (logs of `derive`, `check`, `table`, one log per
mutation), `DESIGN.md` a copy of the design section of `notes/black_universe/eh_area.md`, saved before the first run of record.
The criteria, grids and declared fire sets are in `DESIGN.md`. The coordinator moves this folder.

`mac_review/`: the coordinator's rerun on the Mac (`run_review.sh`: derive, the marches from scratch, check, `--mutate=n_nodisp`; its march cache is not kept). See `notes/black_universe/eh_area.md`, Coordinator's review.
