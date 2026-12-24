# I279-negative-mass-sprite1: datum G of #258 carried into the (p, sigma) chart of #232 and evolved to t = 20 (npz readouts, logs, development record)

Machine: Fly sprite `negative-mass-sprite1` (8 cores, 8 GB, slow), task agent of the coordinator, 2026-12-24. Issue: https://github.com/nmoinvaz/negative-mass/issues/279

Code: `notes/black_universe/late_growth.py` (imports `horizon_sector.py`, `linear.py`, `full_slice.py`, `horizon_basis.py`, `remainder.py` unchanged). Note: `notes/black_universe/late_growth.md`.

- `cache/`  the stored readouts of the runs of record: `<case>_<h>.npz` for the cases G, R, O1, mode, gauge at h = 0.01, 0.005, 0.0025, 0.00125
  (p, t, Y at the observers x = -0.5, 0, 0.5, 1, the horizon values Y_h, the ray constraint residuals, wall times).
- `runs/`   the logs of record: `repro.log`, `check.log`, `table.log`, `mut_<NAME>.log` (mutations at h = 0.005, 0.0025, 0.00125), with exit codes.
- `dev/`    the development runs that preceded the design (pilots, the baseline and the mutations with their effects, probe scripts); not results of record.
- `DESIGN.md` (copy in `~/out279`) is the opening section of the note, saved before the first run of record.

Python: `~/venv/bin/python`, `OMP_NUM_THREADS=1`, `nice -n 10`, at most 4 processes, `PYTHONDONTWRITEBYTECODE=1`.

`mac_review/`: the coordinator's rerun on the Mac from a fresh cache (`run_review.sh`: warm of the five items, `check`, `--mutate=t_unit`); its cache is not kept (the sprite's `cache/` is). See `notes/black_universe/late_growth.md`, Coordinator's review.
