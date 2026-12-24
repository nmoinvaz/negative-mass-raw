# I256-negative-mass-sprite1: logs of the cargo commands for multishoot `JetSource::limit`

Machine: sprite1 (Fly sprite, x86_64, no aarch64). Issue: https://github.com/nmoinvaz/negative-mass/issues/256

Each `<name>.log` is one command: its working directory, command line and start time first, its output, and
`# exit=<code> seconds=<n>` last. `runlog.sh` writes them. The clone is `~/lib256/multishoot`, branch `feat/jet-limit` from
multishoot main 46fe659. The design is `~/out256/DESIGN.md` (a copy of the opening section of `NOTE.md`, saved before
the first run of record); the report is `~/out256/REPORT.md`.

Other files: `tables.py` makes `tables.md` (the reach tables of `NOTE.md`) from `main_reach.log` and `br_base_mutate.log`; `exp_headroom_only.log` is the experiment with plain
`headroom` (it stops by design), `mut_*.log` the two mutations of `Plane::advance` (they fail by design), `br_table_mutate.log` the first run on the branch (`ph_controls_dd` and `_qd` fail: see `NOTE.md`).
