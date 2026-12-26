# I235-negative-mass-sprite2: the arclength step norm of the phantom family, the pilot to alpha_c = 3.7, the floor sweep, the planted case and the controls

Machine: negative-mass-sprite2 (a Fly sprite, 8 cores, Linux 6.12, slow; at most 4 processes, `nice -n 10`,
`RAYON_NUM_THREADS=1`, `OMP_NUM_THREADS=1`). Issue: https://github.com/nmoinvaz/negative-mass/issues/235

Code: worktree `~/w235` (negative-mass main at f402220), crate `phase2/radial/taylor_radial/`, design in
`phase2/radial/taylor_radial.md` section 13. The design was written, and copied to `~/out235/DESIGN.md`, before the pilot
and before every run of record. Binaries: `~/out235/bin/tr.main` (main as checked out, f402220), `tr.wired` (main plus
`arc` taking `layout`, `tailbc`, `tail`, `ext` as `step` does; defaults unchanged), later `tr.new` (the change).

## What is held here

- `run_01_pilot.*`: the premise run, default norm, `layout=1 tailbc=1`, to alpha_c 3.7 (exit 0, 3325 s, 1340 points).
  `run_02_dsmax10.*`: the supplementary run, `ds_max=10`, to 3.7 (exit 0, 1920 s, 730 points). Each has `.sh` (the command),
  `.jsonl` (stdout), `.err` (stderr, one line per chunk), `.rc`, `.start`, `.end`.
- `dev_01_*`, `dev_03_*`: floor sweeps to 2.0; `dev_04_*`: ln P (stopped by PID, rc 143); `dev_05_default_diag`: the default path
  with `arcdiag=1`; `dev_06_theta`: theta_0 under several floors (`arcdiag=2`); `dev_07_*`: the `ds_max` sweep. Development runs;
  their numbers are quoted in section 13.8 and come from `summary.txt`.
- `ctl_arcnorm_full.*`, `ctl_arcdsmax_old.*`: the controls. `d1_*`, `s1_*`: check D (default path) and the mutations
  `arcdefault_perturb` (`d1_perturb`) and `arcrows_skew` (`s1_skew`). `plant_*`: the planted cases and their mutations
  (`plant_mut.rc`).
- `queue_*.sh`, `launch_next.sh`, `dev_*.sh`: the launch scripts. `build_base.log`, `build_native.log`.
- `check235.py` (the checks, exit 1 on a failure), `run_checks.sh` (every check and mutation, to `checks.txt`),
  `summarize235.py`, `theta_table.py`, `make_summary.sh` (to `summary.txt`).
- `aborted_default_build/`: the first pilot and sweep on the default build, stopped by PID before any chunk (A2).

## Criteria

The criteria, the planted case, the controls with their declared fire sets and the pass rules are section 13 of
`taylor_radial.md`, written before the first run. Nothing is loosened after data. A control that fires on real data stops
the work until the cause is known.

## Amendments

- A1 (2026-12-25, after the first planted run): P2 failed (ratio 1.33), a second toy is added; text in `taylor_radial.md` 13.3a.
- A2 (2026-12-25, before the pilot rerun): the default build was too slow (ladder 9 min); all runs of record use the native build `tr.new.native`; `taylor_radial.md` 13.5a.
- A3 (2026-12-25, after the first sweep and the diagnostic, before the second): floors 1e-3, 1e-2, 1e-1 added to the sweep; `taylor_radial.md` 13.4a.
- A4 (2026-12-25, before the ln P star runs): ln P as the unknown is built (`arclogp=1`) and tested after the floor sweep; `taylor_radial.md` 13.4b.
- A5 (2026-12-25, before the theta_0 measurement): `arcdiag=2` recomputes theta_0 at the same point and ds under several floors; `taylor_radial.md` 13.4c.
- A6 (2026-12-25, before the ds_max runs): the default path sits at ds = ds_max = 5 from alpha_c 1.6; ds_max = 10, 20, 50 swept; `taylor_radial.md` 13.4d.
- A7 (2026-12-25, after the ds_max sweep): no ds_max qualifies under A6 (refused steps); ds_max = 10 to 3.7 is run as supplementary, outside the rule, with its control; `taylor_radial.md` 13.4e.

## Result (written after the runs; the numbers are in `summary.txt` and `checks.txt`)

The unchanged path takes 1340 points to alpha_c = 3.7 (pilot). Neither a floor in the corrector's norm nor ln P as the unknown
shortens it. The step cap `ds_max` = 5 binds from alpha_c of about 1.6; `ds_max` = 10 gives 730 points (supplementary, outside
the two options). Details and every deviation: `taylor_radial.md` section 13.
