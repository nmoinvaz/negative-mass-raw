# I271-negative-mass-sprite2: ensembles of scipy's polar D at (l, γ) = (5, 6000) and (6, 12000) on the exact-J system, against the crate

Machine: sprite2 (a Fly sprite, 8 logical CPUs, Intel Xeon 2.4 GHz, Linux 6.12, Python 3.14.4, numpy 2.5.4, scipy 1.18.1 in `~/venv`); the crate built with `cargo build --release` in the worktree
`~/w271` (negative-mass main at 4fb06c1 plus the uncommitted `taylor_drift.py` mode `floor-*`, the note section and the output section).
Issue: https://github.com/nmoinvaz/negative-mass/issues/271. Ran under `nice -n 10`, `OMP_NUM_THREADS=1`, at most 4 processes.

The design with the predictions (`DESIGN.md`, saved 2026-12-24 04:23 UTC, before the first run at γ = 6000 or 12000; amendments A1 and A2 follow in the same file with their times) is the opening part of the
note's section in `phase2/nonradial/taylor_drift.md`. The inputs are in `I114-win`, `I187-mac`, `I196-mac` (read, not changed).

## Files

- `crate_star_steps.jsonl` (the crate's star, copied from `I196-mac`), `crate_jtable_l5.jsonl` (the table of `I196-mac`, `crate_jtable_l5_from_I196.jsonl` is the same file; a regeneration here is byte-identical, md5 09f1e94e8212b3b404a9937b13841186),
  `crate_jtable_l6.jsonl` (generated here by `taylor_drift.py j-table --l=6`, 32 s).
- `jsonl/cplanes_l{l}_g{γ}_{name}.json`: the crate's D and its double-double orthonormal planes at r_m, one per ensemble (`floor-cplanes`).
- `jsonl/floor_l{l}_g{γ}_{name}_e{e}.jsonl`: one realization (`floor-run`): D, the sines, ε_Y, ε_Z, wall. `stopped/` holds the realizations that did not finish (limit or by hand) and their logs.
- `jsonl/floor_l5_g1000_base_e*.jsonl`: the reproduction at (5, 1000) before the design.
- `run_*.log`, `dev_*.log`: the logs of the runs; `dev_03_mutation_effects.log` and `dev_06_repro_effects.log` hold the mutation effects computed before the design.
- `final_none.log`, `final_mut_*.log`: the checks on the data of record and each mutation (every log ends with its `exit=`). `sched.py`, `sched2.py`, `sched.log`: the 4-slot schedulers of amendments A1 and A2.
- `run_cplanes.sh`, `start_pilot.sh`, `run_jobs.sh`, `jobs_pilot.txt`: the launchers of the planes and the pilots. `final_checks.sh`: the commands of the final checks.

## What is in it (counts)

Realizations of record: (5, 6000) base 8, phi 8, tol 1 (e = 0, 1080 s); (6, 12000) base 8, phi 8, tol 0 (e = 0 stopped at 2700 s, e = 1 stopped at 5400 s, e = 1, 2, 3 of the first queue stopped by hand at 1580 s: `stopped/`).
33 of the 48 declared; `floor-check` (`final_none.log`): 16 pass, COMPLETE fails; the 14 mutations (`final_mut_*.log`) each exit 1.
`taylor_drift_as_run.py` is the script as it was when `final_none.log` was written (the same as the worktree's). `final_none_before_infoedit.log` and `final_none_before_gaps_print.log` are earlier runs of the same checks (before an information line and a printout were added).

Left out by the coordinator (byte-identical to `crate_jtable_l5.jsonl` here and to `I196-mac/crate_jtable_l5.jsonl`, sha256 fe789b23e16ff037b3c427d01c913b5e3fdb9b39ed4522f59de9d7a0b8dfc119): `crate_jtable_l5_from_I196.jsonl`, `dev_jsonl/jtable_l5_regen.jsonl`. `DESIGN_0423_original.md` is the design as saved at 04:23 UTC.

`mac_review/`: the coordinator's rerun of `floor-check` (16 pass, COMPLETE fails) and of `gamma_exp1` on the Mac; see `phase2/nonradial/taylor_drift.md`, Coordinator's review (#271).
