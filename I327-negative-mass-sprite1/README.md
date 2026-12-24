# I327-negative-mass-sprite1: logs of `log_at_S_beta.py` (the V ln V term of #269's exact family at finite β)

Machine: sprite1 (Fly sprite, 8 cores, 4 processes at most, `nice -n 10`, `OMP_NUM_THREADS=1`).
Issue: https://github.com/nmoinvaz/negative-mass/issues/327

Holds the logs of the runs of record and of the mutations of `notes/black_universe/log_at_S_beta.py` (series and check
modes), one `.log` per job, and the design the criteria come from (`DESIGN.md`, written before any run of record).
Development runs (not of record) are in `dev/`. Layout: `runs/series_<name>.log`, `runs/check_N_b<beta>.log`
(N1–N3 at one β), `runs/check_M.log` (F1, P1–P3, T1), mutations as `runs/mut_<name>_N.log` and `runs/mut_<name>_M.log`.

`mac_review/`: the coordinator's rerun on the Mac (`run_review.sh`: series, check N at β = 0.3, check M, `--mutate=K101` on N). See `notes/black_universe/log_at_S_beta.md`, Coordinator's review.
