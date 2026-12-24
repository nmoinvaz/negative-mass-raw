# I249-negative-mass-sprite2: runs of record for the radial recount with a horizon condition that admits every regular branch (#249)

Machine: sprite2 (Fly sprite, 8 cores, Linux 6.12, python from ~/venv). Issue: https://github.com/nmoinvaz/negative-mass/issues/249

Design: `DESIGN.md` (copy of the opening section of notes/black_universe/horizon_recount.md, saved before any run of record; its sha256 is in `DESIGN.sha256`).
Development runs before the design (not runs of record): `repro_*` in `dev/`.
Runs of record: `runs/`, one log per command, with the exit code on the last line.

Contents: `runs/*.log` (records; `runs/first/` the first versions of `derive`, `planted`, `yinf`, `bounce` (bounce_first.log: B1m failed at 1.68e-13) and `n2`; `runs/counts_first/` and `runs/first_counts_logs/` the first count set), `runs/counts/` the count JSON of record,
`runs/mutcounts/` mutated counts, `jobs*.txt`, `run_job.sh`, `driver.sh` (how the runs were launched), `p3_dev.py` (the Phase 3 prototype), `dev/` (development runs before the design and the amended design in DESIGN_amended.md).
Script sha256 of the runs of record: `script.sha256`.
