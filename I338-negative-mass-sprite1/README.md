# I338-negative-mass-sprite1: #248's classes A0, A1R, A1L and G through the solver at c = −10, −3, −0.5, −0.1, −0.01 (anchor ρ_h + 1)

Machine: `negative-mass-sprite1` (Fly sprite, 8 cores shared, 8 GB, Linux 6.12), `nice -n 10`, `OMP_NUM_THREADS=1`, at most four processes.
Issue: https://github.com/nmoinvaz/negative-mass/issues/338. Worktree `~/w338` on main 3a6fc45; code `notes/black_universe/static_c1_classes.py`
(imports `static_c1_all.py` of #310, which imports `static_c1_members.py` of #301; both read only).
Python 3.14.4 (`~/venv`: numpy 2.5.4, scipy 1.18.1, numba 0.68.1, mpmath 1.3.0, sympy 1.14.0).

The criteria, grids and mutations are in the first section of `notes/black_universe/static_c1_classes.md`, copied to `~/out338/DESIGN.md` before any run of record.
Layout: `dev/` development runs (mutation effects, declared sets), `runs/` runs of record, `cache/` the node values the readings are made from.

## Contents

- `DESIGN_v1.md` (saved 2026-12-24 19:47 UTC, before any code), `DESIGN_v2.md` (with the declared fired sets, 20:10 UTC, before the runs of record).
- `dev/`: development run d1 (`d1_*`: unmutated run, 18 mutations, controls; `run_member.sh`, `run_muts.sh`; `cache_d1/` its node cache). The first `CN` run, which stopped on a reference error (see the note, Sec. 1a), was run in the foreground and is not kept; its numbers are in the note.
- `runs/`: runs of record by `run_record.sh` (started 20:10:55 UTC, finished 20:28 UTC): `control_*`, `chartplant_*`, `classes_*` (logs, `.err`, `.rc`), `base.log` (their concatenation), `mut_<name>_<member>` and `mut_<name>.log`.
- `cache/`: node values of the runs of record (124 files, 2.5 MB); `static_c1_classes.py check --cache=cache` reproduces the readings of the classes in seconds.
- `note_copy.md`: the note as of the runs of record (the repository copy is `notes/black_universe/static_c1_classes.md`).
