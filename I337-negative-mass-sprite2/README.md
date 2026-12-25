# I337-negative-mass-sprite2: logs, exit codes and dumps of the chart anchor and table guard (#337)

Machine: sprite2 (Fly sprite, 8 cores, `~/venv/bin/python`, `nice -n 10`, `OMP_NUM_THREADS=1`, `PYTHONDONTWRITEBYTECODE=1`, at most 4 processes).
Issue: https://github.com/nmoinvaz/negative-mass/issues/337

Code: `notes/black_universe/chart_anchor.py` (new), with the change to `horizon_sector.py` and `linear.py`, on the worktree `~/w337` (main 3a6fc45).
The design (planted cases, controls, mutations, grids and pass rules) is the first section of `chart_anchor.md`; its copy `DESIGN.md` in this folder was written before any run of record.
The reference code is main 3a6fc45 (`git archive`), run from `~/out337/ref`; no result here depends on a file that is not in this folder or in the repository.

Folders and files are added as the runs finish; the list is in REPORT.md.

## Contents (resume run, 2026-12-24 20:48 to 22:40 UTC)

- `DESIGN.md`: the design, saved 20:10 before any run of record. `chart_anchor.md`, `chart_anchor_output.txt`, `change.diff` (the change to `horizon_sector.py` and `linear.py`): copies of the files in the worktree.
- `rec/`: runs of record: `r_check*.log` (54 checks), `ref_dump_2.*`, `new_dump_2.*`, `extra_2.json`, `compare_2.log` (B-series), `r_mut_<name>.log` (mutations), `r_instr_control.log`, `r_O1_main.log`, `r_instr_report.txt`, `r_reruns*.txt`, `r_caches.txt`, `chart_anchor.py.txt`. `*_1.*` are an earlier dump with 55 user constructions.
- `base/`: the users' runs on instrumented main (`<label>.log`, `.err`, `.rc`, `.sec`, `.instr.jsonl`); `new/`: the same on the change. Caches of these runs are not kept (they are not raw output of a result; their byte equality is in `rec/r_caches.txt`).
- `dev/`: development runs: `d1`, `d2` (before the S1 and time-limit changes), `d3` (all mutations), `d4` (`anchor_off` with the time limit). The declared sets in `chart_anchor.py` come from `d3` and `d4`.
- The first run (cut off at 20:46 by a restart) left its new-code reruns, a partial `c1off_all` and `linear_check` on main; they were set aside and redone.
