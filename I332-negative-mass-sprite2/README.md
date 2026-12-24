# I332-negative-mass-sprite2: logs of the trajectory analysis of the frozen V3 prediction between ε readings (#332)

Machine: negative-mass-sprite2 (Fly sprite, Linux, 8 cores, at most 4 processes used, `nice -n 10`).
Issue: https://github.com/nmoinvaz/negative-mass/issues/332

Stored runs only, nothing is evolved. Script: `notes/wormhole_evolution/settled_mass_trajectory.py` (negative-mass checkout at 3a6fc45 plus the three new files).
The design (planted cases, controls, mutations, grids, pass rules) is the first section of `notes/wormhole_evolution/settled_mass_trajectory.md`
and was saved as `~/out332/DESIGN.md` before any run of record. Stored runs are read from a clone of negative-mass-raw (`--raw`), read-only.

Layout (filled as the runs finish):

- `dev/`: `--part=controls` runs (controls and planted cases only; no table of the quantity is computed) and the mutation effects computed there.
- `record/`: `--part=record` (controls, planted cases, the table, the acceptance verdicts), the output of record.
- `mut/`: the mutations run on the record.

Filled layout:

- `dev/controls_base.1.log` (first controls run: 3 checks failed, causes in the note), `controls_base.2.log` (after the three departures), `diag_prd.log`, `diag_frz.log`, `diag_frz2.log` (the diagnostics of the two known-firing controls, scripts in `scripts/`), `mut/` (the 18 mutation effects computed on `--part=controls`; `rd_dep_eps_x10_crashed.log` is the first, crashed form).
- `record/analyze_record.1.log`: the output of record (equal to `notes/wormhole_evolution/settled_mass_trajectory_output.txt`).
- `mut/`: the 18 mutations on the record, each exit 1 and MATCH.
- `scripts/`: `run_muts.sh`, `prd.py`, `frz.py`, `frz2.py`.
