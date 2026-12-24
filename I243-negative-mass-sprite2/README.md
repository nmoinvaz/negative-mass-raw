# I243-negative-mass-sprite2: polar l = 1, 2 modes of the M-AdS wormholes (c > 0), gravitational Dirichlet condition at the AdS end

Machine: Fly sprite `negative-mass-sprite2` (8 cores, nice 10, at most 4 processes, OMP_NUM_THREADS=1). Issue: https://github.com/nmoinvaz/negative-mass/issues/243
Code: `notes/black_universe/polar_mads.py` (imports #218's `polar.py`, `polar_derive.py` and #212's `stability.py` unchanged); note `polar_mads.md`.
No commit was made by the task agent; the coordinator commits the diff.

- `DESIGN_0_saved_23-52.md`: the design as saved at 23:52 on 2026-12-23, before any run of record. `DESIGN_amendment.md` (in the report folder) was saved after development timing, before the runs of record.
- `run_counts.sh`, `run_controls.sh`: the commands of record (3 workers for the counts). `logs/` has stdout, stderr (one line per determinant) and exit codes; `results/` has the JSON per run.
- `dev/`: development scripts and logs (timing of the integrations, orientation jumps, the derivation before the record run); not results.
- `code/`: the final `polar_mads.py` and `polar_mads.md` (copies of the files in the diff). The runs of record used earlier revisions of `polar_mads.py`; after each record run only code of other commands was edited,
  except `D_cplx` (left frame on the real axis, added after the first `limit` runs; their logs are kept as `logs/limit_l*_rotated_both_ends.txt`) and the S6 count rule (the first outputs are in `results/spectral_v1_both_resolutions_filter`).
- `assemble_output.py` builds `polar_mads_output.txt` from `logs/` and `results/`; `run_*.sh` are the launchers (counts, controls, spectral, refine, extra members).
