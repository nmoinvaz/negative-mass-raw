# I351-negative-mass-sprite1: the pulses' stress as a source of #272's linear problem at D = 6 (slice data, logs, dev passes)

Machine: Fly sprite (`sprite`, 8 vCPU, slow), `~/venv/bin/python` (numpy 2.5.4, scipy 1.18.1), at most 4 processes, `nice -n 10`,
`OMP_NUM_THREADS=1`, `PYTHONDONTWRITEBYTECODE=1`. Issue: https://github.com/nmoinvaz/negative-mass/issues/351

Code (in `notes/wormhole_evolution/`, base 3a6fc45): new `pulse_response_d6.py`; read-only imports `pulse_response.py` (#289),
`ellis_spectrum.py` (#272), `dn.py`, `throat_locus.py`. Targets: `drift_b6.md` (#325).

| path | content |
|---|---|
| `DESIGN.md` | the design section of `pulse_response_d6.md`, saved before any run of record (`DESIGN.saved_at`) |
| `cache/` | slice data of `match --D=6` at h = 0.01 and 0.005 (`match_D6_h*.npz`, `corr_*`, `meta_*`) |
| `cache_D5/` | the same at D = 5 (the control against #289's cached data) |
| `logs/` | runs of record, each with its exit code |
| `logs/mut/` | the mutations on the runs of record |
| `logs/final_rerun/` | sym, planted, nonlin, control5, record again with the final driver file (same verdicts) |
| `scripts/` | `run_records.sh`, `run_mut.sh`, `assemble.py` (builds `pulse_response_d6_output.txt`) |
| `dev/` | the development pass: n = 4 symbolic probe, planted cases, D = 5 control and its mutations, the A_lin* probe |
