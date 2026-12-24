# I289-negative-mass-sprite1: the linear throat response to #255's pulses (D = 5, B = 0.02, 0.04; D = 4, B = 0.02)

Machine: a Fly sprite (8 cores, 8 GB), at most 4 processes, `nice -n 10`, `OMP_NUM_THREADS=1`, python 3.x with numpy 2.5.4, scipy 1.18.1, sympy 1.14.0, numba 0.68.1.
Issue: https://github.com/nmoinvaz/negative-mass/issues/289
Worktree `~/w289` on main a0aa8dd; driver `notes/wormhole_evolution/pulse_response.py` (uncommitted: the coordinator commits).

- `DESIGN.md`: the design (planted cases, controls, mutations with their development effects, grids, pass rules, the prediction), saved before the runs of record.
- `cache/`: `match_D<D>_h<h>.npz` (the slice data that reproduce the ray data: Y0, Y1 of the ghost part `A`, the normal part `N`, and chi even/odd `ce`, `co`), `corr_*.npz` (the ray corrections), `meta_*.json` (residual histories), `record_series.json`.
  Made by `python3 pulse_response.py match --D=<D> --h=<h> --cache=cache [--corr0=corr_D<D>_h0.01.npz]` (h = 0.005 starts from h = 0.01's corrections).
- `logs/dev_*`: the development pass (read; see the note's design section). `logs/devmut/`: the development mutation runs. `logs/record/`: the runs of record and their mutations (each log ends with `exit <code>`).

`mac_review/`: the coordinator's rerun on the Mac from scratch (`run_review.sh`: `match` at D = 5 and 4, `record`, `--mutate=flip_source`); its cache is not kept (the sprite's `cache/` is). See `notes/wormhole_evolution/pulse_response.md`, Coordinator's review.
